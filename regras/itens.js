// Os espaços de itens: servem para qualquer jogo. Hoje só o Troll do Troll and Elves (e o Lobo dele) usa.
// Uma bolsa é uma lista de ESPACOS lugares; cada lugar está vazio (null) ou tem { k: qual item, cd: segundos até poder usar de novo }.
// O jogo traz a própria tabela de itens: { dmg_1: { n: nome, ouro, madeira, unico, usa, ...números } }.
(g => {
  const ESPACOS = 6;
  const nova = (n = ESPACOS) => Array.from({ length: n }, () => null), lugar = b => b.indexOf(null), tem = (b, k) => b.some(q => q && q.k === k), certo = (b, v) => Number.isInteger(v) && v >= 0 && v < b.length;
  // por que não dá para guardar este item: 'cheia', 'unico' ou nada
  const recusa = (b, T, k) => lugar(b) < 0 ? 'cheia' : T[k].unico && b.some(q => q && T[q.k].unico === T[k].unico) ? 'unico' : '';
  const poe = (b, k) => { const v = lugar(b); if (v >= 0) b[v] = { k, cd: 0 }; return v; }, tira = (b, v) => { if (!certo(b, v) || !b[v]) return null; const q = b[v]; b[v] = null; return q; };
  const troca = (b, v, w) => { if (!certo(b, v) || !certo(b, w) || v === w) return false; [b[v], b[w]] = [b[w], b[v]]; return true; };
  // quanto os itens somam de um número ('dano'), e o maior deles
  const soma = (b, T, campo) => b.reduce((s, q) => s + (q && T[q.k][campo] || 0), 0), maior = (b, T, campo) => b.reduce((s, q) => Math.max(s, q && T[q.k][campo] || 0), 0);
  const passa = (b, dt) => { for (const q of b) if (q && q.cd > 0) q.cd = Math.max(0, q.cd - dt); };
  const Itens = { ESPACOS, nova, lugar, tem, certo, recusa, poe, tira, troca, soma, maior, passa };
  if (typeof module !== 'undefined' && module.exports) module.exports = Itens; else g.Itens = Itens;
})(typeof globalThis !== 'undefined' ? globalThis : this);
