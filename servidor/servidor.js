// O servidor de salas: cria salas, liga cada jogador à dele e toca o relógio das partidas. Fica atrás do Caddy, que cuida do https.
//   node servidor/servidor.js        PORT (8787), HOST (127.0.0.1), PROXY=1 atrás do Caddy, VIGIA=pasta da versão no ar
const http = require('node:http'), fs = require('node:fs'), { webcrypto } = require('node:crypto'), { WebSocketServer } = require('ws'), { Mesa, jogoValido, MARCA } = require('./salas.js');
const PORTA = Number(process.env.PORT) || 8787, HOST = process.env.HOST || '127.0.0.1', PROXY = process.env.PROXY === '1', VIGIA = process.env.VIGIA || '';
const LETRAS = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', CODIGO = /^[A-HJKMNP-Z2-9]{6}$/, PASSO_MS = 1000 / 30, PARADA = 30 * 60e3, SOZINHA = 60e3;   // sala parada; sala criada em que ninguém entrou
const SALAS_POR_MINUTO = 8, MAX_SALAS = 200, MAX_LIGADOS = 800, POR_IP = 40, MUDO = 60e3, ATRASADO = 1 << 20;   // sem sinal de vida; quanto pode ficar parado na fila de quem está com a rede ruim
const salas = new Map(), pedidos = new Map(), porIp = new Map();
const sortear = () => { let s = ''; while (s.length < 6) for (const b of webcrypto.getRandomValues(new Uint8Array(16))) if (b < 248 && s.length < 6) s += LETRAS[b % 31]; return s; };
const ipDe = req => { const x = PROXY && req.headers['x-forwarded-for']; return typeof x === 'string' && x ? x.split(',').pop().trim() : req.socket.remoteAddress || ''; };   // o último é o que o Caddy viu
function demais(ip) { const t = Date.now(); if (pedidos.size > 5000) pedidos.clear(); const l = (pedidos.get(ip) || []).filter(x => t - x < 60e3); l.push(t); pedidos.set(ip, l); return l.length > SALAS_POR_MINUTO; }

class Host {
  constructor(codigo, jogo) { this.codigo = codigo; this.mesa = new Mesa(jogo, codigo); this.ligados = new Set(); this.relogio = null; this.fim = setTimeout(() => this.fechar(), SOZINHA); }
  fechar(q) { clearTimeout(this.selecao); clearTimeout(this.fim); clearInterval(this.relogio); this.relogio = null; for (const ws of this.ligados) { if (q) ws.con.enviar(JSON.stringify({ t: 'erro', q })); ws.con.fechar(); } this.ligados.clear(); salas.delete(this.codigo); }
  conectar(ws) {
    this.ligados.add(ws); let g = null; const espera = setTimeout(() => { if (!g) ws.con.fechar(); }, 10e3);
    ws.on('message', (d, binario) => {
      ws.ouviu = Date.now(); if (binario) return; const t = d.toString('utf8'); if (t === 'p') return;
      if (g) { this.mesa.receber(g, t); this.mexeu(); return; }
      let m; try { m = JSON.parse(t.slice(0, 500)); } catch { return; } if (!m || m.t !== 'entrar') return;
      if (m.marca !== MARCA) { ws.con.enviar(JSON.stringify({ t: 'erro', q: 'versao' })); ws.con.fechar(); return; }
      g = this.mesa.entrar(ws.con, m); this.mexeu();
    });
    const saiu = () => { clearTimeout(espera); if (!this.ligados.delete(ws)) return; this.mesa.sair(g, ws.con); this.mexeu(); }; ws.on('close', saiu); ws.on('error', saiu);
  }
  // o relógio só anda durante a partida; sala vazia ou esquecida fecha
  mexeu() {
    clearTimeout(this.selecao);
    const prazo = this.mesa.sala.selecao;
    if (prazo) this.selecao = setTimeout(() => {
      try { this.mesa.sala.concluirSelecao(); this.mexeu(); }
      catch (e) { console.error(e); this.fechar('defeito'); }
    }, Math.max(0, prazo - Date.now()));
    clearTimeout(this.fim); if (this.mesa.J) { this.ligar(); return; }
    if (!this.mesa.gente.length) { this.fim = setTimeout(() => this.fechar(), SOZINHA); return; } this.fim = setTimeout(() => this.fechar('parada'), PARADA);
  }
  ligar() {
    if (this.relogio) return; let antes = Date.now(), acum = 0;
    this.relogio = setInterval(() => {
      const t = Date.now(); acum += Math.min(250, t - antes); antes = t;
      try { while (acum >= PASSO_MS && this.mesa.J) { this.mesa.passo(); acum -= PASSO_MS; } } catch (e) { console.error('sala', this.codigo, e); this.fechar('defeito'); return; }   // um defeito numa sala não derruba as outras
      if (!this.mesa.J) { clearInterval(this.relogio); this.relogio = null; this.mexeu(); }
    }, PASSO_MS);
  }
}

const json = (res, corpo, status = 200) => { const b = Buffer.from(JSON.stringify(corpo)); res.writeHead(status, { 'content-type': 'application/json; charset=utf-8', 'content-length': b.length, 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' }); res.end(b); };
const partes = u => { try { return new URL(u || '/', 'http://x'); } catch { return null; } };
const web = http.createServer((req, res) => {
  const u = partes(req.url); if (!u) return json(res, { erro: 'pedido' }, 400);
  if (u.pathname === '/api/saude') return json(res, { ok: true, marca: MARCA, partidas: [...salas.values()].filter(s => s.mesa.J).length });
  if (req.headers.origin) return json(res, { erro: 'origem' }, 403);   // o jogo não manda origem; página de outro site, sim
  if (u.pathname !== '/api/sala' || req.method !== 'POST') return json(res, { erro: 'nada-aqui' }, 404);
  if (demais(ipDe(req))) return json(res, { erro: 'muitas' }, 429); if (salas.size >= MAX_SALAS) return json(res, { erro: 'lotado' }, 503);
  let c = sortear(); while (salas.has(c)) c = sortear(); salas.set(c, new Host(c, jogoValido(u.searchParams.get('jogo')))); json(res, { codigo: c });
});
web.headersTimeout = 10e3; web.requestTimeout = 15e3;
const wss = new WebSocketServer({ noServer: true, maxPayload: 4096, perMessageDeflate: false });
web.on('upgrade', (req, sock, cabeca) => {
  const nao = s => { sock.end(`HTTP/1.1 ${s}\r\nConnection: close\r\n\r\n`); }, u = partes(req.url), m = u && u.pathname.match(/^\/api\/sala\/([^/]+)$/), ip = ipDe(req); sock.on('error', () => { });
  if (req.headers.origin) return nao('403 Forbidden'); if (!m || !CODIGO.test(m[1])) return nao('404 Not Found'); if (wss.clients.size >= MAX_LIGADOS || (porIp.get(ip) || 0) >= POR_IP) return nao('503 Service Unavailable');
  wss.handleUpgrade(req, sock, cabeca, ws => {
    porIp.set(ip, (porIp.get(ip) || 0) + 1); ws.on('close', () => { const n = porIp.get(ip) - 1; n > 0 ? porIp.set(ip, n) : porIp.delete(ip); }); ws.on('error', () => { });
    ws.ouviu = Date.now(); ws.con = { enviar: d => { if (ws.readyState !== ws.OPEN) return; if (ws.bufferedAmount > ATRASADO) return ws.terminate(); if (typeof d === 'string' && d.startsWith('{"t":"erro"')) ws.motivo = JSON.parse(d).q; ws.send(d); }, fechar: () => { ws.close(ws.motivo ? 4000 : 1000, ws.motivo || ''); } };   // o motivo vai também no fecho: o Godot descarta o que chega junto dele
    const s = salas.get(m[1]); if (!s) { ws.con.enviar(JSON.stringify({ t: 'erro', q: 'nao-existe' })); ws.con.fechar(); return; } s.conectar(ws);
  });
});
setInterval(() => { const t = Date.now(); for (const ws of wss.clients) if (t - ws.ouviu > MUDO) ws.terminate(); }, 15e3).unref();

const encerrar = () => { for (const s of [...salas.values()]) s.fechar('servidor'); web.close(() => process.exit(0)); setTimeout(() => process.exit(0), 1500).unref(); };
process.on('SIGTERM', encerrar); process.on('SIGINT', encerrar);
// saiu versão nova: espera as salas acabarem (até 10 min; com partida em andamento, até 40) e sai. O systemd liga de novo, já com as regras novas
if (VIGIA) { const onde = () => { try { return fs.realpathSync(VIGIA); } catch { return ''; } }, minha = onde(); let desde = 0; setInterval(() => { const q = onde(); if (!q || q === minha) return; desde ||= Date.now(); const min = (Date.now() - desde) / 60e3, joga = [...salas.values()].some(s => s.mesa.J); if (!salas.size || min > 10 && !joga || min > 40) encerrar(); }, 10e3).unref(); }
web.listen(PORTA, HOST, () => console.log(`salas em http://${HOST}:${PORTA} · regras ${MARCA}`));
