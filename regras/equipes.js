// Times da sala: quantos são, quantos lugares cada um tem e quem está em qual. Roda no servidor e no navegador (para quem joga sozinho).
// s: { equipes: [lugares de cada time] ou null (cada um por si), bots, n, gente: [{ time }] }
(g => {
  const MAX = 16, soma = l => l.reduce((a, b) => a + b, 0), dentro = (s, t) => s.gente.filter(q => q.time === t).length, vale = (s, t) => Number.isInteger(t) && t >= 0 && t < s.equipes.length;
  const serve = l => Array.isArray(l) && l.length > 1 && l.every(q => Number.isInteger(q) && q > 0) && soma(l) <= MAX;

  // o que o dono pede: { times: liga ou desliga, cria: true, tira: time, lugares: [time, quantos], mistura: true, bots }
  function editar(s, m) {
    if (m.unificado === true && !s.unificado) {
      s.unificado = true;
      s.equipes = (s.equipes || [2, 2]).map(n => Math.min(n, 4));
    } else if (m.unificado === false && s.unificado && s.gente.length <= MAX) {
      s.unificado = false;
      if (soma(s.equipes) > MAX) s.equipes = null;
      s.n = Math.min(MAX, s.n);
    }
    if (!s.unificado && typeof m.times === 'boolean') s.equipes = m.times ? s.equipes || [Math.ceil(s.n / 2), Math.max(1, Math.floor(s.n / 2))] : null;
    if (typeof m.bots === 'boolean') { s.bots = m.bots; s.semBots = []; }
    if (!s.equipes) { s.semBots = []; s.padrao = null; return; }
    const E = s.equipes;
    s.semBots ||= [];
    s.padrao = Math.min(s.padrao || E[0], s.unificado ? 4 : MAX);
    if (Number.isInteger(m.tamanho) && m.tamanho >= 1 && m.tamanho <= (s.unificado ? 4 : Math.floor(MAX / E.length))
        && E.every((_, i) => dentro(s, i) <= m.tamanho)) {
      s.padrao = m.tamanho; E.fill(m.tamanho);
    }
    if (s.bots && vale(s, m.botTime) && typeof m.completa === 'boolean') {
      s.semBots = s.semBots.filter(i => i !== m.botTime);
      if (!m.completa) s.semBots.push(m.botTime);
    }
    const livre = s.unificado ? 4 : MAX - soma(E);
    if (m.cria === true && livre > 0 && E.length < MAX) E.push(Math.min(s.padrao, livre));
    if (vale(s, m.tira) && E.length > 2) { E.splice(m.tira, 1); s.semBots = s.semBots.filter(i => i !== m.tira).map(i => i > m.tira ? i - 1 : i); for (const q of s.gente) if (q.time === m.tira) q.time = null; else if (q.time > m.tira) q.time--; }
    if (Array.isArray(m.lugares) && vale(s, m.lugares[0]) && Number.isInteger(m.lugares[1])) { const [t, n] = m.lugares; E[t] = Math.max(1, dentro(s, t), Math.min(n, s.unificado ? 4 : E[t] + livre)); }
    if (m.mistura === true) misturar(s);
  }
  // sorteia as pessoas entre os times, com quantidade parecida em cada um. Tenta de novo quando a divisão sai igual à de antes
  const sorteio = l => { l = l.slice(); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; };
  function misturar(s) {
    const antes = s.gente.map(q => q.time).join(), E = s.equipes;
    for (let k = 0; k < 30; k++) { const tem = E.map(() => 0), ordem = sorteio(E.map((n, t) => t)); for (const q of sorteio(s.gente)) { let v = -1; for (const t of ordem) if (tem[t] < E[t] && (v < 0 || tem[t] < tem[v])) v = t; if (v < 0) return; q.time = v; tem[v]++; } if (s.gente.map(q => q.time).join() !== antes) return; }
  }
  function entrar(s, q, t) { if (!s.equipes || !vale(s, t) || q.time === t || dentro(s, t) >= s.equipes[t]) return false; q.time = t; return true; }
  // ninguém fica sem time: quem chega vai para o que tem menos gente; se tudo encheu, o menor time ganha um lugar
  function ajustar(s) {
    if (!s.equipes) return; const E = s.equipes, tem = E.map(() => 0), sem = [];
    for (const q of s.gente) if (vale(s, q.time) && tem[q.time] < E[q.time]) tem[q.time]++; else sem.push(q);
    for (const q of sem) { let t = -1; E.forEach((n, i) => { if (tem[i] < n && (t < 0 || tem[i] < tem[t])) t = i; }); if (t < 0) {
        t = E.indexOf(Math.min(...E));
        if (s.unificado && E[t] === 4) { t = E.length; E.push(1); tem.push(0); }
        else E[t]++;
      } q.time = t; tem[t]++; }
  }
  // o time de cada jogador da partida: primeiro as pessoas, na ordem da sala, depois o computador nos lugares que sobraram
  const escalar = s => { const l = s.gente.map(q => q.time); if (s.bots) s.equipes.forEach((n, t) => { if (s.semBots?.includes(t)) return; for (let k = dentro(s, t); k < n; k++) l.push(t); }); return l; };
  const pode = s => !s.equipes || new Set(escalar(s)).size > 1;   // sem adversário não há partida
  const Equipes = { MAX, soma, serve, dentro, editar, entrar, ajustar, escalar, pode };
  if (typeof module !== 'undefined') module.exports = Equipes; else g.Equipes = Equipes;
})(typeof window !== 'undefined' ? window : globalThis);
