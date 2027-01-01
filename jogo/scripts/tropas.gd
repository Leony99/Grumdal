class_name Tropas
extends Node3D
## Desenha muitos bonecos e construções de uma vez: cada modelo vira um lote só, com os movimentos gravados numa imagem.
const Q := 32             # quadros por movimento (parado, anda, golpe)
const N := 20             # números por boneco: lugar (12), cor (4), quadro e efeito (4)
class Lote:
	var mm := MultiMesh.new()
	var no := MultiMeshInstance3D.new()
	var buf := PackedFloat32Array()
	var n := 0
	var cabe := 0
	var anda := false
	var golpe := false
	var alto := 2.0
	var raio := 0.0
	var bate := .4
static var feitos := {}    # nome -> {malha, material, anda, golpe, alto}
var lotes := {}
var usados := []

## "modelo" ou "modelo@nível"
static func fazer(nome: String) -> Dictionary:
	if feitos.has(nome): return feitos[nome]
	var p := nome.split("@"); var nv := int(p[1]) if p.size() > 1 else 0; var cam := "res://blocos/%s.blo" % p[0]
	if not FileAccess.file_exists(cam): push_warning("sem modelo: " + nome); feitos[nome] = {}; return {}
	var b := Boneco.new(cam); if nv: b.nivel(nv)
	var ps := []; var pais := []; var malhas := []; var some := {}
	for c in b.pecas.size():
		var ini := ps.size()
		for k in b.pecas[c].size():
			var x: Node3D = b.pecas[c][k]; ps.append(x); var pai := int(b.dados.camadas[c].pecas[k].p); pais.append([c, ini + pai if pai >= 0 else -1])
			for m in b.dados.camadas[c].pecas[k].m: malhas.append([ps.size() - 1, b.dados.lista[int(m)]])
	# o pai antes do filho: no Arqueiro e no Lança-Ossos, a peça das costas vem antes do tronco
	var seq := []
	while seq.size() < ps.size():
		for k in ps.size(): if not k in seq and (pais[k][1] < 0 or pais[k][1] in seq): seq.append(k)
	var esconde := {}
	for k in seq: if not ps[k].visible or pais[k][1] >= 0 and esconde.has(pais[k][1]): esconde[k] = true
	for l in b.luzes: some[l.no] = [l.de, l.ate, true]
	for v in b.voam: some[v.no] = [v.sai, v.volta, false]
	for x in some: esconde.erase(ps.find(x))
	# uma malha só, com o número da peça em cada ponto
	var V := PackedVector3Array(); var NO := PackedVector3Array(); var U := PackedVector2Array(); var U2 := PackedVector2Array(); var I := PackedInt32Array(); var C := PackedFloat32Array(); var usa := {}; var mat: Material
	var caixas: Array[AABB] = []
	var alcance := AABB()
	for m in malhas:
		if esconde.has(m[0]): continue
		if not usa.has(m[0]):
			usa[m[0]] = usa.size()
			caixas.append(m[1].get_aabb())
		else:
			var indice: int = usa[m[0]]
			caixas[indice] = caixas[indice].merge(m[1].get_aabb())
		var a: Array = m[1].surface_get_arrays(0); mat = m[1].surface_get_material(0); var base := V.size(); var pv: PackedVector3Array = a[Mesh.ARRAY_VERTEX]; V.append_array(pv); NO.append_array(a[Mesh.ARRAY_NORMAL]); U.append_array(a[Mesh.ARRAY_TEX_UV]); U2.append_array(a[Mesh.ARRAY_TEX_UV2])
		var c := PackedFloat32Array(); c.resize(pv.size()); c.fill(usa[m[0]]); C.append_array(c); var ix: PackedInt32Array = a[Mesh.ARRAY_INDEX]; for i in ix.size(): ix[i] += base
		I.append_array(ix)
	var ar := []; ar.resize(Mesh.ARRAY_MAX); ar[Mesh.ARRAY_VERTEX] = V; ar[Mesh.ARRAY_NORMAL] = NO; ar[Mesh.ARRAY_TEX_UV] = U; ar[Mesh.ARRAY_TEX_UV2] = U2; ar[Mesh.ARRAY_CUSTOM0] = C; ar[Mesh.ARRAY_INDEX] = I
	var malha := ArrayMesh.new(); malha.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, ar, [], {}, Mesh.ARRAY_CUSTOM_R_FLOAT << Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT)
	# os movimentos
	var tem_anda := false; var tem_golpe: bool = b.dados.has("ritmo"); var mexe := false
	for q in b.poses: tem_anda = tem_anda or q.has("anda"); tem_golpe = tem_golpe or q.has("golpe")
	for x in ps:
		for t in ["asa", "rabo", "cauda", "helice", "roda", "ponta"]: mexe = mexe or String(x.name).begins_with(t)
		mexe = mexe or String(x.name).contains("gira")
	var modos := ["parado"]; if tem_anda or tem_golpe: modos.append_array(["anda", "golpe"])
	var linhas := (Q + 1) * modos.size() if mexe or modos.size() > 1 else 1; var larg := usa.size() * 3; var dados := PackedFloat32Array(); dados.resize(larg * linhas * 4); var inv := {}; for k in usa: inv[usa[k]] = k
	var pose_fixa: Array[Transform3D] = []
	var y := 0
	for mo in modos:
		b.modo = mo; var dur := TAU / 1.05 if mo == "parado" else TAU / 3.5 if mo == "anda" else b.duracao(); Boneco.ciclo = TAU / dur; Boneco.ciclo_max = 5 if mo != "golpe" else 3
		for f in Q + 1 if linhas > 1 else 1:
			b.tempo = dur * (f % Q) / Q if mo != "golpe" else minf(dur * f / Q, dur - .001); b.aplica(1.0); var tr := []; tr.resize(ps.size())
			for k in seq: var pa: Array = pais[k]; tr[k] = (tr[pa[1]] if pa[1] >= 0 else b.raizes[pa[0]].transform) * ps[k].transform
			for i in larg / 3:
				var k: int = inv[i]; var t: Transform3D = tr[k]; var no: Node3D = ps[k]
				while no and no is Node3D and no != b:
					if some.has(no):
						var s: Array = some[no]; var d: bool = mo == "golpe" and b.tempo >= s[0] and b.tempo < s[1]
						if d != s[2]: t = Transform3D(Basis.from_scale(Vector3.ONE * .0001), t.origin)
					no = no.get_parent()
				# A interpolação linear do shader fica dentro da união das poses.
				if y == 0: pose_fixa.append(t)
				alcance = alcance.merge(t * caixas[i])
				var o := (y * larg + i * 3) * 4; var bx := t.basis
				dados[o] = bx.x.x; dados[o + 1] = bx.y.x; dados[o + 2] = bx.z.x; dados[o + 3] = t.origin.x; dados[o + 4] = bx.x.y; dados[o + 5] = bx.y.y; dados[o + 6] = bx.z.y; dados[o + 7] = t.origin.y; dados[o + 8] = bx.x.z; dados[o + 9] = bx.y.z; dados[o + 10] = bx.z.z; dados[o + 11] = t.origin.z
			y += 1
	var bate := .365   # em que parte do golpe a arma acerta
	for r in b.dados.get("ritmo", []):
		if String(r[1]).begins_with("golpe"): bate = clampf(float(r[0]) / b.duracao(), .1, .9); break
	Boneco.ciclo = 0.0; var alto := b.caixa().end.y; b.free()
	var ma := ShaderMaterial.new(); ma.shader = preload("res://shaders/tropa.gdshader"); ma.set_shader_parameter("img", (mat as ShaderMaterial).get_shader_parameter("img")); ma.set_shader_parameter("ossos", ImageTexture.create_from_image(Image.create_from_data(larg, linhas, false, Image.FORMAT_RGBAF, dados.to_byte_array())))
	feitos[nome] = {"pose_fixa": pose_fixa, "malha": malha, "material": ma, "linhas": linhas, "modos": modos.size(), "raio": alcance.position.abs().max(alcance.end.abs()).length(), "alto": alto, "bate": bate}; return feitos[nome]

func lote(nome: String) -> Lote:
	if lotes.has(nome): return lotes[nome]
	var d := fazer(nome); var l: Lote = null
	if d:
		l = Lote.new(); l.mm.transform_format = MultiMesh.TRANSFORM_3D; l.mm.use_colors = true; l.mm.use_custom_data = true; l.mm.mesh = d.malha; l.no.multimesh = l.mm; l.no.material_override = d.material; l.no.custom_aabb = AABB(Vector3(-600, -20, -600), Vector3(1200, 80, 1200)); l.anda = d.linhas > 1; l.golpe = d.modos > 1; l.raio = d.raio; l.alto = d.alto; l.bate = d.bate; add_child(l.no)
	lotes[nome] = l; return l

func comecar() -> void:
	for l in usados: l.n = 0

## pose: 0 parado, 1 andando, 2 golpe; fase de 0 a 1. A cor com alfa 0 deixa o azul original.
func por(l: Lote, t: Transform3D, pose: int, fase: float, efeito: float, cor: Color, sozinho := 0.0) -> void:
	if l.n == 0 and not l in usados: usados.append(l)
	if l.n >= l.cabe: l.cabe = maxi(4, l.cabe * 2); l.buf.resize(l.cabe * N); l.mm.instance_count = 0; l.mm.instance_count = l.cabe
	var o := l.n * N; l.n += 1; var b := l.buf; var x := t.basis; var q := 0.0
	if l.anda: q = clampf(fase, 0, .9999) * Q + ((Q + 1) * pose if l.golpe else 0)
	b[o] = x.x.x; b[o + 1] = x.y.x; b[o + 2] = x.z.x; b[o + 3] = t.origin.x; b[o + 4] = x.x.y; b[o + 5] = x.y.y; b[o + 6] = x.z.y; b[o + 7] = t.origin.y; b[o + 8] = x.x.z; b[o + 9] = x.y.z; b[o + 10] = x.z.z; b[o + 11] = t.origin.z
	b[o + 12] = cor.r; b[o + 13] = cor.g; b[o + 14] = cor.b; b[o + 15] = 1.0; b[o + 16] = q; b[o + 17] = efeito; b[o + 18] = 1.0 if cor.a > .5 else 0.0; b[o + 19] = sozinho if l.anda else 0.0

func mostrar() -> void:
	for l in usados:
		l.no.visible = l.n > 0
		if l.n: l.mm.buffer = l.buf; l.mm.visible_instance_count = l.n
	usados = usados.filter(func(l): return l.n > 0)

## Os lotes fixos sempre usam o primeiro quadro. Aplica a pose uma vez
## por modelo para dispensar as leituras da textura de ossos em cada passe.
static func _estatico(d: Dictionary) -> Dictionary:
	if d.has("estatico"): return d.estatico
	var a: Array = d.malha.surface_get_arrays(0)
	var v: PackedVector3Array = a[Mesh.ARRAY_VERTEX]
	var normais: PackedVector3Array = a[Mesh.ARRAY_NORMAL]
	var indices: PackedFloat32Array = a[Mesh.ARRAY_CUSTOM0]
	for i in v.size():
		var pose: Transform3D = d.pose_fixa[int(indices[i])]
		v[i] = pose * v[i]
		normais[i] = (pose.basis * normais[i] + Vector3(0, .00001, 0)).normalized()
	a[Mesh.ARRAY_VERTEX] = v
	a[Mesh.ARRAY_NORMAL] = normais
	a[Mesh.ARRAY_CUSTOM0] = null
	var malha := ArrayMesh.new()
	malha.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a)
	var material := ShaderMaterial.new()
	material.shader = preload("res://shaders/bloco.gdshader")
	material.set_shader_parameter("img", d.material.get_shader_parameter("img"))
	material.set_shader_parameter("cenario_fixo", true)
	d.estatico = {"malha": malha, "material": material}
	return d.estatico

## Coisas que não saem do lugar (árvores, pedras): lista de [modelo, x, y, z, giro, tamanho], em pedaços para só desenhar o que está à vista.
static func fixos(onde: Node3D, itens: Array, pedaco := 26.0, estatico := false) -> Array[MultiMeshInstance3D]:
	var g := {}; var r: Array[MultiMeshInstance3D] = []
	for i in itens:
		var k := "%s|%d|%d" % [i[0], floori(i[1] / pedaco), floori(i[3] / pedaco)]
		if not g.has(k): g[k] = []
		g[k].append(i)
	for k in g:
		var d := fazer(k.get_slice("|", 0)); if d.is_empty(): continue
		if estatico: d = _estatico(d)
		var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_colors = not estatico; m.use_custom_data = not estatico; m.mesh = d.malha; m.instance_count = g[k].size()
		var limites := AABB()
		for i in g[k].size():
			var t: Array = g[k][i]
			var tr := Transform3D(Basis(Vector3.UP, t[4]).scaled(Vector3.ONE * t[5]), Vector3(t[1], t[2], t[3]))
			m.set_instance_transform(i, tr)
			if estatico:
				var caixa := tr * m.mesh.get_aabb()
				limites = caixa if i == 0 else limites.merge(caixa)
			if not estatico: m.set_instance_color(i, Color.WHITE); m.set_instance_custom_data(i, Color(0, 0, 0, 0))
		var n := MultiMeshInstance3D.new(); n.multimesh = m; n.material_override = d.material; n.set_meta("itens", g[k]); if k.begins_with("lt_tufo") or k.begins_with("lt_flor|"): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if estatico: n.custom_aabb = limites
		onde.add_child(n); r.append(n)
	return r
