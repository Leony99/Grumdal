// O motor das partidas: lê pedidos (uma linha de JSON cada) e responde na mesma ordem. O Godot só desenha e manda os cliques.
globalThis.Racas = require('./racas.js');
const P = require('./ponte.js'), pontes = { pimpa: './ponte_pimpa.js', castelo: './ponte_castelo.js', elfos: './ponte_elfos.js' };
let G = null;
function atende(m) {
  if (m.t === 'abrir') { P.limpa(); P.zera(); P.sai.length = 0; P.Rede.ativa = !!m.net; G = require(pontes[m.jogo]); return { t: 'abriu', ...G.abrir(m), fx: P.fx.splice(0), m: P.novos() }; }
  P.req = m; const r = G.pedido(m) || {}; r.fx = P.fx.splice(0); r.m = P.novos(); if (P.sai.length) r.sai = P.sai.splice(0); return r;
}
if (require.main === module) {
  let resto = ''; process.stdin.setEncoding('utf8');
  process.stdin.on('data', d => { resto += d; let i; while ((i = resto.indexOf('\n')) >= 0) { const l = resto.slice(0, i); resto = resto.slice(i + 1); if (!l.trim()) continue; let r; try { r = atende(JSON.parse(l)); } catch (e) { r = { t: 'erro', erro: String(e.stack || e) }; } const b = Buffer.from(JSON.stringify(r)); process.stdout.write(Buffer.concat([Buffer.from(String(b.length).padStart(8, '0')), b])); } });
  process.stdin.on('end', () => process.exit());
}
module.exports = atende;
