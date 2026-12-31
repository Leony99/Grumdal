// Lê o catálogo e as regras do site da Struplay e grava jogo/dados/catalogo.json: nomes, textos e números da enciclopédia.
// uso: node ferramentas/catalogo.cjs caminho/da/Struplay/site
const fs = require('fs'), path = require('path'), site = path.resolve(process.argv[2]), le = p => require(path.join(site, p));
const Racas = global.Racas = le('comum/racas.js'), Castelo = global.Castelo = le('castle-wars/sim.js'), Elfos = global.Elfos = le('troll-and-elves/sim.js'), Sim = global.Sim = le('pimp-my-peon/sim.js');
const t = fs.readFileSync(path.join(site, 'enciclopedia/enciclopedia.js'), 'utf8'), miolo = t.slice(t.indexOf('/* ---------- textos'), t.indexOf('/* ---------- a página'));
const f = new Function('Racas', 'Castelo', 'Elfos', 'Sim', `const C=Castelo,E=Elfos,CW=C.RACAS,CAT=Racas.RACAS,COR='',Casas={MAX:5},dec=(n,c=0)=>n.toLocaleString('pt-BR',{maximumFractionDigits:c}),PIMPA='Pimp My Peon',CASTELO='Castle Wars',ELFOS='Troll and Elves',liga=l=>l.filter(Boolean).map(([x,y])=>'<dt>'+x+'</dt><dd>'+y+'</dd>').join(''),peao=()=>()=>0,vestido=()=>0,boneco=()=>0;${miolo};return{unidades,construcoes}`)(Racas, Castelo, Elfos, Sim);
const pares = h => [...h.matchAll(/<dt>(.*?)<\/dt><dd>(.*?)<\/dd>/g)].map(m => [m[1], m[2]]), um = (h, r) => (r.exec(h) || [])[1] || '';
function ler(q) {
  const o = { id: q.id, nome: q.nome, niveis: q.niveis || 1 }, l = []; if (q.heroi) o.heroi = true;
  for (let nv = 1; nv <= o.niveis; nv++) { let h = q.miolo(nv); const m = /<dl class="mag">(.*?)<\/dl>/.exec(h); if (m) { const [n, x] = pares(m[1])[0]; o.magia = { nome: n, texto: x.replace(/<\/?i>/g, '') }; h = h.replace(m[0], ''); } if (nv === 1) { o.papel = um(h, /<small>(.*?)<\/small>/); o.texto = um(h, /<p>(.*?)<\/p>/); } l.push(pares(h)); }
  o.dados = l; return o;
}
const saida = Object.keys(Racas.RACAS).map(r => { const u = f.unidades(r), c = f.construcoes(r), R = Castelo.RACAS[r], g = (nome, l, tipo) => ({ nome, tipo, itens: l.map(ler) }); return { id: r, nome: R.nome, frase: R.frase, cor: R.cor, grupos: [g('Trabalho', u.trabalho, 'unidades'), g('Combate', u.combate, 'unidades'), g('Heróis', u.herois, 'unidades'), g('Estrutura', c.estrutura, 'construcoes'), g('Combate', c.combate, 'construcoes'), g('Específicas', c.especifica, 'construcoes')] }; });
const alvo = path.join(__dirname, '../jogo/dados/catalogo.json'); fs.writeFileSync(alvo, JSON.stringify(saida, null, 1)); let n = [0, 0]; for (const r of saida) for (const g of r.grupos) n[g.tipo === 'unidades' ? 0 : 1] += g.itens.length; console.log(saida.length, 'raças,', n[0], 'unidades,', n[1], 'construções');
