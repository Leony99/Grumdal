// As salas do online: quem está em cada uma, o que cada jogo aceita e a partida, que roda aqui com as mesmas regras do jogo.
// Veio do servidor do Struplay. Nada que chega de fora é confiável: toda mensagem confere tipo, dono e limites.
const R = '../regras/', fs = require('node:fs'), path = require('node:path'); globalThis.Racas = require(R + 'racas.js');
const Sim = require(R + 'pimpa.js'), Equipes = require(R + 'equipes.js'), Protocolo = require(R + 'protocolo.js'), Castelo = require(R + 'castelo.js'), Elfos = require(R + 'elfos.js');
const PRONTOS = ['pimpa', 'castelo', 'elfos'];   // jogos que já abrem partida
// a marca das regras: quem está com outra versão calcularia uma partida diferente, e não entra. O jogo faz a mesma conta em jogo/scripts/rede.gd
const MARCA = ['castelo', 'elfos', 'elfos_mapas', 'elfos_tabela', 'equipes', 'itens', 'pimpa', 'protocolo', 'racas'].reduce((h, n) => h.update(fs.readFileSync(path.join(__dirname, R, n + '.js'))), require('node:crypto').createHash('sha256').update('selecao-v1')).digest('hex').slice(0, 16);

/* ======== o que toda sala tem ======== */
const PASSO = 1 / 30, MAX_TEXTO = 2000, MAX_POR_SEGUNDO = 40;
const ESPERA_VOLTA = 30, FESTA = 5, PAUSA_MAX = 15 * 60;   // segundos: sala vazia antes de encerrar; depois da vitória; a pausa mais longa, para sala esquecida não ficar ligada
const tem = (o, k) => typeof k === 'string' && Object.hasOwn(o, k), num = v => typeof v === 'number' && Number.isFinite(v);

function limparNome(v) { return String(v ?? '').normalize('NFC').replace(/[\p{C}<>&"'`]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 14).trim() || 'Peão'; }

/* Cada jogo completa a sala com:
   maximo, jogo; perfil(g, m): lê o que a pessoa escolheu; configurar(m, g); cartao(g): o que os outros veem dela; dadosDaSala();
   ajustar(); montar(semente): cria this.J e liga cada pessoa a um jogador; inicio(g); andar(); jogada(g, m); assumir(g, robo) */
class SalaBase {
  constructor(codigo = '') { this.codigo = codigo; this.gente = []; this.dif = 1; this.J = null; this.passos = 0; this.vazia = 0; this.festa = 0; this.pausa = null; }
  get dono() { return this.gente.find(g => g.con); }
  get conectados() { return this.gente.filter(g => g.con); }

  /* con: { enviar(dado), fechar() } */
  entrar(con, m) {
    let g = typeof m.chave === 'string' && this.gente.find(q => q.chave === m.chave); if (g && g.con && m.nova) g = null;   // outra janela no mesmo computador: é mais uma pessoa
    if (g) { if (g.con && g.con !== con) { this.para(g, { t: 'erro', q: 'outra-aba' }); g.con.fechar(); } g.con = con; if (g.p && !g.fora) this.assumir(g, false); }
    else {
      const erro = this.J || this.selecao ? 'andamento' : this.gente.length >= this.maximo ? 'cheia' : null;
      if (erro) { con.enviar(JSON.stringify({ t: 'erro', q: erro })); con.fechar(); return null; }
      g = { chave: crypto.randomUUID(), con, nome: this.nomeLivre(m.nome), p: null, fora: false, pronto: false, longe: false, fichas: MAX_POR_SEGUNDO, marca: 0 }; this.perfil(g, m, true);
      this.gente.push(g);
    }
    this.vazia = 0; this.para(g, { t: 'voce', chave: g.chave }); this.avisar(); if (this.J && g.p && !g.fora) { this.inicio(g); if (this.pausa) this.para(g, this.pausa.m); } return g;
  }
  sair(g, con) {
    if (!g || g.con !== con) return; g.con = null; this.selecao = 0;
    if (this.J && g.p) { if (!this.J.fim) this.assumir(g, true); } else this.gente = this.gente.filter(q => q !== g);
    this.avisar();
  }
  trocar() { return false; }   // quem sabe trocar de jogo é a Mesa
  pode() { return PRONTOS.includes(this.jogo); }   // dá para começar? cada jogo soma o que exige
  nomeLivre(v, menos) { const base = limparNome(v); let nome = base; for (let k = 2; this.gente.some(g => g !== menos && g.nome === nome); k++) nome = base.slice(0, 11) + ' ' + k; return nome; }
  para(g, m) { if (g.con) g.con.enviar(m instanceof ArrayBuffer ? m : JSON.stringify(m)); }
  // quem começa é o dono, e só depois que todos chegaram e deram o pronto
  get todosProntos() { const dono = this.dono; return this.pode() && this.gente.every(g => g.con && !g.longe && (g === dono || g.pronto)); }
  avisar() { if (!this.J) this.ajustar(); const dono = this.dono, lista = this.gente.map(g => ({ nome: g.nome, confirmou: !!this.selecao && !!g.confirmou, ...this.cartao(g), dono: g === dono, on: !!g.con, longe: g.longe, pronto: g === dono || g.pronto })); this.gente.forEach((g, eu) => this.para(g, { t: 'sala', escolha: this.selecao ? Math.max(1, this.selecao - Date.now()) : 0, codigo: this.codigo, jogo: this.jogo, pode: this.pode(), dif: this.dif, ...this.dadosDaSala(), jogando: !!this.J, lista, eu })); }

  concluirSelecao() {
    if (!this.selecao) return;
    this.selecao = 0;
    if (this.todosProntos) this.comecar();
    else this.avisar();
  }

  /* ---- partida ---- */
  comecar(semente = Math.floor(Math.random() * 1e9)) {
    this.gente = this.conectados; this.ajustar(); this.passos = 0; this.festa = 0; this.pausa = null; this.montar(semente); this.gente.forEach(g => { g.fora = false; g.pronto = false; });
    this.avisar(); this.gente.forEach(g => this.inicio(g));
  }
  encerrar() { this.J = null; this.pausa = null; this.gente = this.conectados; this.gente.forEach(g => { g.p = null; }); this.avisar(); }
  // chame a cada 1/30 s enquanto houver partida
  passo() {
    const J = this.J; if (!J) return; if (this.pausa) this.esperar(); else { this.passos++; this.andar(); }
    const on = this.conectados; this.vazia = on.length ? 0 : this.vazia + PASSO; if (J.fim) this.festa += PASSO;
    if (this.vazia > ESPERA_VOLTA || this.festa > FESTA || (on.length && on.every(g => g.fora))) this.encerrar();
  }

  /* ---- pausa: qualquer pessoa da partida põe e qualquer uma tira, mesmo quem já caiu e só assiste ---- */
  pausar(g, v) { if (v === !!this.pausa) return false; const m = { t: 'pausa', v, nome: g ? g.nome : '' }; this.pausa = v ? { m, k: 0 } : null; this.contar(m); return true; }
  contar(m) { for (const g of this.gente) if (!g.fora) this.para(g, m); }
  // parado, nada mais viaja: o aviso repetido a cada 2 s mostra à tela que a conexão está viva
  esperar() { const p = this.pausa; if (++p.k * PASSO > PAUSA_MAX) this.pausar(null, false); else if (p.k % 60 === 0) this.contar(p.m); }

  /* ---- mensagens de quem joga: nada aqui é confiável ---- */
  receber(g, texto, agora = Date.now()) {
    if (!g || typeof texto !== 'string' || texto.length > MAX_TEXTO) return false;
    g.fichas = Math.min(MAX_POR_SEGUNDO, g.fichas + (agora - g.marca) / 1000 * MAX_POR_SEGUNDO); g.marca = agora; if (g.fichas < 1) return false; g.fichas--;
    let m; try { m = JSON.parse(texto); } catch { return false; } if (!m || typeof m !== 'object') return false;
    const J = this.J, p = g.p, dono = g === this.dono;
    if (this.selecao) {
      if (m.t === 'cancelar' && dono) { this.selecao = 0; this.avisar(); return true; }
      if (m.t === 'confirmar') {
        g.confirmou = true;
        if (this.gente.every(q => q.confirmou)) this.concluirSelecao();
        else this.avisar();
        return true;
      }
      if (m.t !== 'perfil' || g.confirmou) return false;
      m = this.jogo === 'elfos' ? { t: 'perfil', lado: m.lado } : { t: 'perfil', raca: m.raca, classe: m.classe };
    }
    switch (m.t) {
      case 'perfil': if (J) return false; if (m.nome !== undefined) g.nome = this.nomeLivre(m.nome, g); this.perfil(g, m, false); this.avisar(); return true;
      case 'cfg': if (J || !dono) return false; this.configurar(m); if ([0, 1, 2, 3].includes(m.dif)) this.dif = m.dif; this.avisar(); return true;
      case 'jogo': if (J || !dono) return false; if (this.trocar(m.jogo)) return true; this.para(g, { t: 'nao', q: 'cheia' }); return false;
      case 'longe': if (J) return false; g.longe = m.v === true; this.avisar(); return true;   // jogando sozinho, sem sair da sala
      case 'pronto': if (J || dono) return false; g.pronto = m.v === true; this.avisar(); return true;
      case 'comecar': if (J || !dono || !this.todosProntos) return false;
        this.selecao = Date.now() + 30000;
        for (const q of this.gente) q.confirmou = false;
        this.avisar(); return true;
      case 'voltar': if (J && p && (p.vivo === false || J.fim)) g.fora = true; return true;
      case 'desistir': if (J && p) { if (p.vivo !== false && !J.fim) this.assumir(g, true); g.fora = true; } return true;
      case 'pausa': return !!J && !!p && !g.fora && !J.fim && typeof m.v === 'boolean' && this.pausar(g, m.v);
    }
    if (this.pausa || !J || !p || p.vivo === false || J.fim || p.bot) return false;
    return this.jogada(g, m);
  }
}

/* ======== Pimp My Peon: a partida roda aqui e a tela só desenha; 30 passos e 15 pacotes por segundo ======== */
const A_CADA = 2, COMPLETO = 6;      // ouro e placar vão 5 vezes por segundo

class SalaPimpa extends SalaBase {
  constructor(codigo) { super(codigo); this.jogo = 'pimpa'; this.unificado = false; this.maximo = 16; this.mapa = '2x2'; this.n = 4; this.equipes = null; this.bots = true; }
  perfil(g, m, novo) { if (novo) { g.raca = 'orc'; g.classe = 'guerreiro'; g.time = null; } if (tem(Sim.RACAS, m.raca)) g.raca = m.raca; if (tem(Sim.CLASSES, m.classe)) g.classe = m.classe; if (m.time !== undefined) Equipes.entrar(this, g, m.time); }
  cartao(g) { return { raca: g.raca, classe: g.classe, time: this.equipes ? g.time : null }; }
  dadosDaSala() { return { mapa: this.mapa, unificado: this.unificado, n: this.n, equipes: this.equipes, bots: this.bots, semBots: this.semBots || [], padrao: this.padrao || 2 }; }
  // com times, precisa de gente ou computador em pelo menos dois; sem times e sem computador, de duas pessoas
  pode() { return super.pode() && (this.equipes ? Equipes.pode(this) : this.bots || this.gente.length > 1); }
  configurar(m) {
    Equipes.editar(this, m); this.maximo = this.unificado ? 64 : 16; if (Number.isInteger(m.n)) this.n = m.n;
    // escolher o mapa enche as bases dele; com times, só vale um em que todos eles cabem
    if (tem(Sim.MAPAS, m.mapa) && Sim.BASES(m.mapa) >= (this.unificado ? this.equipes.length : this.equipes ? Equipes.soma(this.equipes) : this.gente.length)) { this.mapa = m.mapa; this.n = Sim.BASES(m.mapa); }
  }
  // a quantidade acompanha quem está na sala, e o mapa cresce quando falta base
  ajustar() { Equipes.ajustar(this); const g = this.equipes ? this.n = Equipes.soma(this.equipes) : Math.max(2, this.gente.length); this.n = Math.max(g, Math.min(this.n, this.maximo)); const bases = this.unificado ? this.equipes.length : this.n; if (Sim.BASES(this.mapa) < bases) this.mapa = Sim.mapaPara(bases); }
  montar(semente) {
    const times = this.equipes ? Equipes.escalar(this) : undefined;
    this.cfg = { semente, mapa: this.mapa, unificado: this.unificado, n: times ? times.length : this.bots ? this.n : this.gente.length, times, dif: this.dif, jogadores: this.gente.map(g => ({ nome: g.nome, raca: g.raca, classe: g.classe })) };
    this.J = Sim.novo(this.cfg); this.gente.forEach((g, i) => { g.p = this.J.js[i]; });
  }
  // quem volta no meio da pausa precisa de um pacote para ter o que desenhar
  inicio(g) { this.para(g, { t: 'inicio', ...this.cfg, meu: g.p.i }); g.fora = false; this.completo = true; if (this.pausa) this.para(g, Protocolo.empacotar(this.J, this.passos, true)); }
  assumir(g, robo) { g.p.bot = robo; }
  andar() {
    const J = this.J; J.passo(PASSO); if (this.passos % A_CADA) return;
    const pac = Protocolo.empacotar(J, this.passos, this.completo || this.passos % COMPLETO === 0); this.completo = false; J.ev.length = 0;
    for (const g of this.gente) if (!g.fora) this.para(g, pac);
  }
  jogada(g, m) {
    const J = this.J, p = g.p;
    const meus = () => { const us = J.tropa(p); if (!Array.isArray(m.i)) return us; const s = new Set(m.i.slice(0, 100)); return us.filter(u => s.has(u.id)); };
    switch (m.t) {
      case 'ordem': {
        if (!num(m.x) || !num(m.z)) return false; const us = meus(); if (!us.length) return false; let foco = null;
        if (Array.isArray(m.f)) { const q = J.js[m.f[0]]; foco = m.f.every(Number.isInteger) && q && !J.amigo(q, p) && q.predios[m.f[1]] || null; } else if (num(m.f)) foco = J.un.find(u => u.id === m.f && !J.amigo(u.p, p) && !u.morto) || null;
        J.ordenar(us, m.x, m.z, m.m ? 'mov' : 'atk', foco); return true; }
      case 'parar': J.parar(meus()); return true;
      case 'encontro': if (!num(m.x) || !num(m.z)) return false; J.encontro(p, m.x, m.z); this.completo = true; return true;
      case 'comprar': return tem(Sim.LOJA, m.k) && J.comprar(p, m.k);
      case 'carta': if (typeof m.k !== 'string' || !J.escolher(p, m.k)) return false; this.completo = true; return true;
      case 'talento': return tem(p.tal, m.k) && J.talento(p, m.k);
      case 'super': return !!J.chamarSuper(p);
      case 'poder': if (J.poder(p)) return true; this.para(g, { t: 'nao', q: 'poder' }); return false;
    }
    return false;
  }
}

/* ======== jogos em que todas as telas calculam a mesma partida: aqui se diz em que passo cada ordem vale ======== */
const PASSOS_POR_CONTA = 3, CONFERE = 50, FILA = 20;   // 3 passos do relógio = 1 passo do jogo; de quantos em quantos passos vai o resumo; ordens por pessoa em cada passo

// quem herda diz: opcoes() (o que vai para Regras.novo além da semente e da dificuldade), jogador(g) e ler(m, g) (a ordem limpa, ou nada)
class SalaPassos extends SalaBase {
  constructor(codigo, Regras) { super(codigo); this.Regras = Regras; }
  montar(semente) {
    this.cfg = { semente, dif: this.dif, ...this.opcoes(), jogadores: this.gente.map(g => this.jogador(g)) };
    this.J = this.Regras.novo(this.cfg); this.fila = []; this.diario = []; this.gente.forEach(g => { g.p = this.J.js.find(p => p.humano && p.nome === g.nome); g.naFila = 0; g.repetiu = -99; });
  }
  // quem volta recebe o diário das ordens e refaz a partida até aqui
  inicio(g) { this.para(g, { t: 'inicio', ...this.cfg, meu: g.p.i, passo: this.J.passos, diario: this.diario }); g.fora = false; }
  assumir(g, robo) { this.fila.push([g.p.i, { t: 'bot', v: robo ? 1 : 0 }]); }
  andar() {
    if (this.passos % PASSOS_POR_CONTA) return; const J = this.J, o = this.fila; this.fila = []; for (const g of this.gente) g.naFila = 0;
    const m = { t: 'q', n: J.passos }, vale = o.filter(([i, q]) => J.ordem(i, q)); if (vale.length) { m.o = vale; for (const [i, q] of vale) this.diario.push([J.passos, i, q]); }   // ordem recusada não viaja
    if (J.passos % CONFERE === 0) m.c = J.marca(); J.passo(); J.ev.length = 0; const txt = JSON.stringify(m);
    for (const g of this.gente) if (!g.fora && g.con) g.con.enviar(txt);
  }
  jogada(g, m) {
    if (m.t === 'repetir') { if (this.J.t - g.repetiu < 10) return false; g.repetiu = this.J.t; this.inicio(g); return true; }
    if (g.naFila >= FILA) return false; const o = this.ler(m, g); if (!o) return false; g.naFila++; this.fila.push([g.p.i, o]); return true;
  }
}

/* ======== Castle Wars ======== */
const casaValida = (p, c) => Number.isInteger(c) && c >= 0 && c < p.casas.length;

class SalaCastelo extends SalaPassos {
  constructor(codigo) { super(codigo, Castelo); this.jogo = 'castelo'; this.maximo = 6; this.n = 1; this.bots = true; }
  // cada pessoa escolhe a raça e o lado; entra no lado mais vazio
  perfil(g, m, novo) {
    if (novo) { g.raca = 'humano'; const c = l => this.gente.filter(q => q.lado === l).length; g.lado = c(1) < c(0) ? 1 : 0; }
    if (tem(Castelo.RACAS, m.raca)) g.raca = m.raca;
    if ((m.lado === 0 || m.lado === 1) && !novo && this.gente.filter(q => q !== g && q.lado === m.lado).length < 3) g.lado = m.lado;
  }
  cartao(g) { return { raca: g.raca, lado: g.lado }; }
  dadosDaSala() { return { n: this.n, bots: this.bots }; }
  pode() { return super.pode() && (this.bots || [0, 1].every(l => this.gente.some(g => g.lado === l))); }   // sem computador, precisa de gente dos dois lados
  configurar(m) { if ([1, 2, 3].includes(m.n)) this.n = m.n; if (typeof m.bots === 'boolean') this.bots = m.bots; if (m.mistura === true) this.misturar(); }
  // sorteia as pessoas entre os dois lados, metade em cada. Com três ou mais, os grupos sempre mudam; com duas, elas trocam de lado
  misturar() {
    const g = this.gente, grupos = () => g.map(q => g.length > 2 ? q.lado === g[0].lado : q.lado).join(), antes = grupos();
    for (let k = 0; k < 40; k++) { const l = g.map((_, i) => i % 2), v = Math.random() < .5 ? 1 : 0; for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } g.forEach((q, i) => { q.lado = l[i] ^ v; }); if (grupos() !== antes) return; }
  }
  // o tamanho acompanha o lado com mais gente
  ajustar() { const c = l => this.gente.filter(g => g.lado === l).length; this.n = Math.max(this.n, c(0), c(1)); }
  opcoes() { return { n: this.n, bots: this.bots }; }
  jogador(g) { return { nome: g.nome, raca: g.raca, lado: g.lado }; }
  ler(m, g) {
    const raca = Castelo.RACAS[g.p.raca];
    if (m.t === 'constroi' && casaValida(g.p, m.c) && (tem(Castelo.COMUNS, m.k) || tem(raca.todas, m.k) || tem(raca.casas, m.k))) return { t: m.t, k: m.k, c: m.c };
    if ((m.t === 'evolui' || m.t === 'vende') && casaValida(g.p, m.c)) return { t: m.t, c: m.c };
    if (m.t === 'pesquisa' && tem(Castelo.PESQUISAS, m.k)) return { t: m.t, k: m.k };
    if (m.t === 'voto') return (m.q === 'castelo' || m.q === 'torres') && tem(Castelo.RACAS, m.raca) ? { t: m.t, q: m.q, raca: m.raca } : null;
    if (m.t === 'skill' || m.t === 'wisp') return { t: m.t };
    if (m.t === 'carta' && [0, 1, 2].includes(m.i) && Number.isInteger(m.q)) return { t: m.t, i: m.i, q: m.q };
    return null;
  }
}

/* ======== Troll and Elves ======== */
const idVale = v => Number.isInteger(v) && v > 0, quadro = v => Number.isInteger(v) && v >= 0 && v < 400, nivel = v => Number.isInteger(v) && v >= 1 && v <= 40, espaco = v => Number.isInteger(v) && v >= 0 && v < Elfos.Itens.ESPACOS, MADEIRA = [1, 8, 10, 200, -1, -8, -10, -200];

class SalaElfos extends SalaPassos {
  constructor(codigo) { super(codigo, Elfos); this.jogo = 'elfos'; this.maximo = Elfos.MAX_JOGADORES; this.mapa = 'atenas'; this.elfos = 6; this.trolls = 1; this.vel = 1; this.bots = true; }
  pode() {
    if (!super.pode()) return false;
    if (this.bots) return true;
    return this.gente.length >= 2;
  }
  // lado: 'elfo', 'troll' ou 'sorte'. É um pedido: qualquer um pode marcar Troll, e escalar() sorteia quando a partida começa
  perfil(g, m, novo) { if (novo) g.lado = 'sorte'; else if (['elfo', 'troll', 'sorte'].includes(m.lado)) g.lado = m.lado; }
  cartao(g) { return { lado: g.lado }; }
  dadosDaSala() { return { mapa: this.mapa, elfos: this.elfos, trolls: this.trolls, vel: this.vel, bots: this.bots }; }
  configurar(m) {
    if (tem(Elfos.MAPAS, m.mapa)) { this.mapa = m.mapa; const [a, b] = Elfos.MAPAS[m.mapa].ideal; this.elfos = Math.max(a, Math.min(b, this.elfos)); }
    if (Number.isInteger(m.elfos) && m.elfos > 0 && m.elfos <= 11) this.elfos = m.elfos; if (m.trolls === 1 || m.trolls === 2) this.trolls = m.trolls; if ([1, 2, 4].includes(m.vel)) this.vel = m.vel; if (typeof m.bots === 'boolean') this.bots = m.bots;
  }
  // cabe todo mundo: sobe a quantidade de Elfos e, se preciso, o mapa
  ajustar() {
    this.elfos = Math.max(this.elfos, this.gente.length - this.trolls); if (this.elfos > Elfos.MAPAS[this.mapa].elfos) this.mapa = Object.keys(Elfos.MAPAS).find(k => Elfos.MAPAS[k].elfos >= Math.min(11, this.elfos));
    this.elfos = Math.min(this.elfos, Elfos.MAPAS[this.mapa].elfos);
  }
  opcoes() {
    const o = this.dadosDaSala();
    // sem computador, os lugares são só os das pessoas, e nenhum lado fica vazio
    if (!o.bots) {
      const n = this.gente.length;
      o.trolls = Math.max(1, n - o.elfos, Math.min(this.trolls, n - 1, this.gente.filter(g => g.lado === 'troll').length));
      o.elfos = n - o.trolls;
    }
    return o;
  }
  montar(semente) { this.escalar(); super.montar(semente); }
  // sorteia os Trolls entre quem pediu. Se faltar gente para as vagas, completa com quem deixou "Tanto faz" e, por último, com quem pediu Elfo
  escalar() {
    const o = this.opcoes(), fila = []; for (const l of ['troll', 'sorte', 'elfo']) { const g = this.gente.filter(q => q.lado === l); while (g.length) fila.push(g.splice(Math.floor(Math.random() * g.length), 1)[0]); }
    const pedem = this.gente.filter(g => g.lado === 'troll').length, n = Math.max(Math.min(pedem, o.trolls), this.bots ? this.gente.length - o.elfos : o.trolls);
    this.escalados = new Map(fila.map((g, i) => [g, i < n ? 'troll' : g.lado === 'troll' ? 'elfo' : g.lado]));
  }
  jogador(g) { return { nome: g.nome, lado: this.escalados.get(g) }; }
  ler(m) {
    const ponto = num(m.x) && num(m.z), alvo = idVale(m.id);
    switch (m.t) {
      case 'ir': return ponto ? { t: 'ir', x: m.x, z: m.z } : null;
      case 'parar': return { t: 'parar' };
      case 'bater': return alvo ? { t: 'bater', id: m.id } : ponto ? { t: 'bater', x: m.x, z: m.z } : null;
      case 'constroi': return tem(Elfos.OBRAS, m.k) && quadro(m.i) && quadro(m.j) ? { t: 'constroi', k: m.k, i: m.i, j: m.j } : null;
      case 'mina': return nivel(m.nv) && quadro(m.i) && quadro(m.j) ? { t: 'mina', nv: m.nv, i: m.i, j: m.j } : null;
      case 'evolui': return alvo && nivel(m.v) ? { t: 'evolui', id: m.id, v: m.v } : null;
      case 'conserta': case 'vende': case 'wispSobe': return alvo ? { t: m.t, id: m.id } : null;
      case 'wisp': case 'treina': return nivel(m.nv) ? { t: m.t, nv: m.nv } : null;
      case 'dourado': case 'trabSobe': case 'dispensa': case 'cabana': return { t: m.t };
      case 'colher': return alvo && quadro(m.i) && quadro(m.j) ? { t: 'colher', id: m.id, i: m.i, j: m.j } : null;
      case 'trab': return ponto ? { t: 'trab', x: m.x, z: m.z } : null;
      case 'madeira': return MADEIRA.includes(m.q) ? { t: 'madeira', q: m.q } : null;
      case 'item': return tem(Elfos.ITENS, m.k) ? { t: 'item', k: m.k } : null;
      case 'vendeItem': return espaco(m.v) ? { t: 'vendeItem', v: m.v } : null;
      case 'trocaItem': return espaco(m.v) && espaco(m.w) ? { t: 'trocaItem', v: m.v, w: m.w } : null;
      case 'usaItem': return espaco(m.v) && ponto ? { t: 'usaItem', v: m.v, x: m.x, z: m.z } : null;
      case 'papel': return m.v === 'hiena' || m.v === 'fada' ? { t: 'papel', v: m.v } : null;
      case 'magia': return Object.values(Elfos.MAGIAS).some(l => tem(l, m.k)) ? { t: 'magia', k: m.k, ...(ponto && { x: m.x, z: m.z }), ...(alvo && { id: m.id }) } : null;
    }
    return null;
  }
}

/* ======== a sala que as pessoas veem: o código, a gente e o dono continuam os mesmos quando o jogo muda ======== */
const JOGOS = { pimpa: SalaPimpa, castelo: SalaCastelo, elfos: SalaElfos }, jogoValido = j => typeof j === 'string' && Object.hasOwn(JOGOS, j) ? j : 'castelo';
class Mesa {
  constructor(jogo, codigo) { this.codigo = codigo; this.por(new JOGOS[jogoValido(jogo)](codigo)); }
  por(sala) { this.sala = sala; sala.trocar = jogo => this.trocar(jogo); }
  get J() { return this.sala.J; }
  get gente() { return this.sala.gente; }
  entrar(con, m) { return this.sala.entrar(con, m); }
  sair(g, con) { this.sala.sair(g, con); }
  receber(g, texto, agora) { return this.sala.receber(g, texto, agora); }
  para(g, m) { this.sala.para(g, m); }
  passo() { this.sala.passo(); }
  trocar(jogo) {
    const velha = this.sala; if (typeof jogo !== 'string' || !Object.hasOwn(JOGOS, jogo)) return false; if (jogo === velha.jogo) return true;
    const nova = new JOGOS[jogo](this.codigo); if (velha.gente.length > nova.maximo) return false; nova.dif = velha.dif; nova.bots = velha.bots;
    for (const g of velha.gente) { const { raca, classe } = g; g.pronto = false; nova.perfil(g, { raca: raca || g.raca0, classe: classe || g.classe0 }, true); g.raca0 = raca || g.raca0; g.classe0 = classe || g.classe0; nova.gente.push(g); }
    this.por(nova); nova.avisar(); return true;
  }
}
module.exports = { Mesa, SalaBase, SalaPimpa, SalaCastelo, SalaElfos, limparNome, jogoValido, MARCA, PRONTOS, Regras: { Sim, Castelo, Elfos, Equipes, Protocolo } };
