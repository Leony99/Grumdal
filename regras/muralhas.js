// A cerca viva dos elfos já existe em Troll and Elves. As larguras
// correspondem ao corpo de um trecho, sem contar os detalhes das pontas.
const modelo = raca => raca === 'elfo' ? 'te_muro' : raca + '_muralha';
const largura = (raca, nv) => raca === 'elfo' ? (nv === 1 ? 3.35 : 3.65) : 3;
const altura = (raca, nv) => raca === 'elfo' ? [1, .86, .75, .61, .56][nv-1] : 1;
module.exports = { modelo, largura, altura };
