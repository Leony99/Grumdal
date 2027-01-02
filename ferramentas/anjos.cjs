// A raça dos Anjos existe apenas no Grumdal. As fichas usam as regras locais.
module.exports = function anjos(R, C) {
  const r = 'anjo', A = R.RACAS[r], K = C.RACAS[r];
  const num = x => x.toLocaleString('pt-BR', { maximumFractionDigits: 2 });
  const grupo = (nome, tipo, itens) => ({ nome, tipo, itens });
  const unidade = D => {
    const origem = R.casaDe(r, D.k);
    const dados = [['Sai de', D.heroi ? A.altarh[0] : A[origem].nome], ['Vida', num(D.vida)],
      ['Dano', num(D.dano) + ' a cada ' + num(D.cad) + ' s'], ['Luta', (D.alc > 2 ? 'de longe' : 'de perto') + (D.voa ? ', voando' : '')],
      ['Alcance', num(D.alc)], ['Ataque', C.ATAQUES[D.atq]], ['Armadura', C.ARMADURAS[D.arm]], ['Velocidade', num(D.vel)]];
    return { id: D.k, nome: D.nome, niveis: 1, papel: D.titulo || '', texto: D.texto, dados: [dados],
      ...(D.heroi ? { heroi: true, magia: { nome: D.magia.nome, texto: D.magia.texto + '. A cada ' + D.magia.cd + ' s.' } } : {}) };
  };
  const casa = id => {
    const D = K.casas[id], B = D || A[id] || ['Muralha Celeste', 'Protege as laterais da entrada. Acompanha a evolução das torres.'];
    const dados = C.NIVEL.efeito.map((e, i) => {
      if (B.forma) return [['Forma', B.forma.map(k => K.todas[k].nome).join(', ')], ['Vida da tropa', '×' + num(C.vezes(C.NIVEL.vida, i+1))], ['Dano da tropa', '×' + num(C.vezes(C.NIVEL.dano, i+1))]];
      if (id === 'altarh') return [['Chama', 'Miguel, Gabriel e Rafael']];
      if (id === 'sede') return [['Trabalhador', 'Centelha'], ['Castelo', C.BONUS.anjo.castelo.texto]];
      if (id === 'torre') return [['Dano', num(D.dano * C.NIVEL.torre[i])], ['Alcance', num(D.alc)], ['Ataque', 'Magia']];
      if (id === 'farol') return [['Raio', num(D.raio)], ['Cura por segundo', num(100 * e * D.cura) + '%'], ['Reparo por segundo', num(.8 * e) + '%']];
      if (id === 'portalluz') return [['Mais vida', num(100 * e * D.bonus.vida) + '%'], ['Mais dano', num(100 * e * D.bonus.dano) + '%']];
      if (id === 'loja') return [['Ouro por segundo', num(C.RENDA.mercado * e)]];
      return [['Nível', String(i+1)]];
    });
    return { id, nome: B.nome || B[0], papel: R.ESTRUTURA[id] || R.COMBATE[id] || (id === 'muralha' ? 'Defesa' : 'Só dos Anjos'), texto: B.texto || B[1], niveis: 5, dados };
  };
  const [nome, texto] = A.trabalho.centelha;
  return { id: r, nome: K.nome, frase: K.frase, cor: K.cor, grupos: [
    grupo('Trabalho', 'unidades', [{ id: 'centelha', nome, texto, niveis: 1, papel: 'Trabalhador', dados: [[['Sai da', A.sede.nome], ['Madeira por segundo', num(C.RENDA.wisp)]]] }]),
    grupo('Combate', 'unidades', Object.values(K.tropas).map(unidade)),
    grupo('Heróis', 'unidades', Object.values(K.herois).map(unidade)),
    grupo('Estrutura', 'construcoes', Object.keys(R.ESTRUTURA).map(casa)),
    grupo('Combate', 'construcoes', [...Object.keys(R.COMBATE), 'muralha'].map(casa)),
    grupo('Específicas', 'construcoes', R.ESPECIFICAS.anjo.map(casa))
  ] };
};
