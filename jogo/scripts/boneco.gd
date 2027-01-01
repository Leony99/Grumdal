class_name Boneco
extends Node3D
## Um modelo em blocos (arquivo .blo): as peças ficam separadas e se mexem sozinhas: parado, andando ou atacando.
static var guarda := {}
static var ciclo := 0.0     # ao gravar em ciclo (tropas.gd): o passo a que toda velocidade se ajusta
static var ciclo_max := 1
var dados: Dictionary
var modo := "parado"
var tempo := 0.0
var mexe := true
var raizes: Array[Node3D] = []
var pecas := []     # por camada: os nós
var agora := []     # por camada: [giro, lugar] de cada peça
var poses := []     # por camada: pose -> {"q": [], "p": [], "s": [], "b": Vector3}
var voam := []      # o que sai da mão no golpe: {no, sai, volta, vel, sobe, gira}
var luzes := []     # o que só aparece no disparo: {no, de, ate}

static func ler(caminho: String) -> Dictionary:
	if guarda.has(caminho): return guarda[caminho]
	var f := FileAccess.open(caminho, FileAccess.READ)
	if not f: return {}
	var j: Dictionary = JSON.parse_string(f.get_buffer(f.get_32()).get_string_from_utf8()); var b := f.get_buffer(int(j.z)).decompress(int(j.bruto), FileAccess.COMPRESSION_DEFLATE); var im := Image.new(); im.load_webp_from_buffer(f.get_buffer(int(j.im)))
	var nv := 0
	for m in j.malhas: nv += int(m[0])
	var pv := 0; var pn := nv * 12; var pu := nv * 24; var pt := nv * 32; var pi := nv * 40; var l := []; var mat := ShaderMaterial.new(); mat.shader = preload("res://shaders/bloco.gdshader"); mat.set_shader_parameter("img", ImageTexture.create_from_image(im))
	for m in j.malhas:
		var v := int(m[0]); var i := int(m[1]); var a := []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = b.slice(pv, pv + v * 12).to_vector3_array(); a[Mesh.ARRAY_NORMAL] = b.slice(pn, pn + v * 12).to_vector3_array(); a[Mesh.ARRAY_TEX_UV] = b.slice(pu, pu + v * 8).to_vector2_array(); a[Mesh.ARRAY_TEX_UV2] = b.slice(pt, pt + v * 8).to_vector2_array(); a[Mesh.ARRAY_INDEX] = b.slice(pi, pi + i * 4).to_int32_array()
		pv += v * 12; pn += v * 12; pu += v * 8; pt += v * 8; pi += i * 4; var s := ArrayMesh.new(); s.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); s.surface_set_material(0, mat); l.append(s)
	j.lista = l; guarda[caminho] = j; return j

func _init(caminho: String, vermelho := false) -> void:
	dados = ler(caminho)
	for c in dados.get("camadas", []):
		var r := Node3D.new(); add_child(r); raizes.append(r); var ns := []; var ps := {}
		for k in c.poses:
			var q := []; var p := []; var e := []
			for t in c.poses[k].j: q.append(Quaternion(t[0], t[1], t[2], t[3]).normalized()); p.append(Vector3(t[4], t[5], t[6])); e.append(float(t[7]) if t.size() > 7 else 1.0)
			ps[k] = {"q": q, "p": p, "s": e, "b": Vector3(c.poses[k].b[0], c.poses[k].b[1], c.poses[k].b[2])}
		r.scale = Vector3.ONE * float(c.poses.values()[0].e)
		for x in c.pecas:
			var n := Node3D.new(); n.name = x.n; ns.append(n)
			for m in x.m:
				var i := MeshInstance3D.new(); i.mesh = dados.lista[int(m)]
				if vermelho: i.set_instance_shader_parameter("time", Color(1, .1, .1))
				n.add_child(i)
		for k in ns.size(): var pai := int(c.pecas[k].p); (r if pai < 0 else ns[pai]).add_child(ns[k])
		if ps.has("anda"): ps["anda2"] = _espelho(c.pecas, ps["anda"])
		for v in dados.get("voa", []):
			for n in ns: if n.name == v[0]: voam.append({"no": n, "sai": v[1], "volta": v[2], "vel": v[3], "sobe": v[4], "gira": v[5]})
		for v in dados.get("luz", []):
			for n in ns: if n.name == v[0]: luzes.append({"no": n, "de": v[1], "ate": v[2]}); n.visible = false
		pecas.append(ns); poses.append(ps); agora.append([ps.values()[0].q.duplicate(), ps.values()[0].p.duplicate(), ps.values()[0].b, ps.values()[0].s.duplicate()])
	aplica(1.0)

## O outro passo: a perna direita faz o que a esquerda fazia, e as patas trocam de lado.
func _espelho(l: Array, p: Dictionary) -> Dictionary:
	var ix := {}; var q: Array = p.q.duplicate()
	for k in l.size(): ix[l[k].n] = k
	for par in [["pernaD", "pernaE"], ["mantoFD", "mantoFE"], ["mantoTD", "mantoTE"], ["canelaD", "canelaE"], ["pata0", "pata1"], ["pata2", "pata3"]]:
		if ix.has(par[0]) and ix.has(par[1]):
			for d in 2: var o: Quaternion = p.q[ix[par[1 - d]]]; q[ix[par[d]]] = Quaternion(o.x, -o.y, -o.z, o.w)
	return {"q": q, "p": p.p, "s": p.s, "b": p.b}

static func _w(v: float) -> float: return v if ciclo == 0.0 else clampf(roundf(v / ciclo), 1, ciclo_max) * ciclo

func _process(d: float) -> void:
	if mexe: tempo += d; aplica(1.0 - exp(-14.0 * d))

func _mistura(a: Dictionary, b: Dictionary, t: float, k: int) -> Array: return [(a.q[k] as Quaternion).slerp(b.q[k], t) if t >= 0 else ((b.q[k] as Quaternion).slerp(a.q[k], 1.0 - t)).normalized(), (a.p[k] as Vector3).lerp(b.p[k], t), lerpf(a.s[k], b.s[k], t)]

## Duração de um golpe, em segundos.
func duracao() -> float: return float(dados.ritmo[-1][0]) if dados.has("ritmo") else 1.7

func aplica(f: float) -> void:
	var rit: Array = dados.get("ritmo", []) if modo == "golpe" else []; var ra := ""; var rb := ""; var rt := 0.0
	if rit:
		var u := fmod(tempo, duracao())
		for i in rit.size() - 1:
			if u <= rit[i + 1][0]: ra = rit[i][1]; rb = rit[i + 1][1]; rt = inverse_lerp(rit[i][0], rit[i + 1][0], u); break
		rt = rt * rt if rb.begins_with("golpe") else rt * (2.0 - rt) if rb == "fim" else smoothstep(0.0, 1.0, rt); f = 1.0 if tempo > .15 else f
	for c in raizes.size():
		var ps: Dictionary = poses[c]; var a: Dictionary = ps.values()[0]; var b := a; var t := 0.0
		if modo == "anda" and ps.has("anda"): a = ps["anda"]; b = ps["anda2"]; t = .5 - .5 * cos(tempo * _w(7.0))
		elif rit: a = ps.get(ra, a); b = ps.get(rb, a); t = rt
		elif modo == "golpe" and ps.has("golpe"):
			b = ps["golpe"]; var u := fmod(tempo, 1.7)
			t = -.18 * smoothstep(0.0, .45, u) if u < .45 else lerpf(-.18, 1.0, smoothstep(.45, .62, u)) if u < .62 else 1.0 if u < .95 else 1.0 - smoothstep(.95, 1.45, u)
		var g: Array = agora[c]
		for k in pecas[c].size():
			var nome := String(pecas[c][k].name); var m := _mistura(a, b, t, k); var q: Quaternion = m[0]; var s := sin(tempo * _w(2.1))
			if nome.begins_with("asa"): var sg := 1.0 if nome.ends_with("D") else -1.0; q = q * Quaternion(Vector3.FORWARD, sg * sin(tempo * _w(3.4 if modo == "parado" else 7.0)) * float(dados.get("bate", .22)))
			elif nome.begins_with("rabo") or nome.begins_with("cauda"): q = q * Quaternion(Vector3.UP, sin(tempo * _w(2.4) - k * .35) * (.16 if nome == "rabo" else .05))
			elif nome.contains("gira"): q = q * Quaternion(Vector3.BACK, tempo * _w(.8))
			elif nome.begins_with("helice"): q = Quaternion(Vector3.UP, tempo * _w(16.0))
			elif nome.begins_with("roda") and modo == "anda": q = Quaternion(Vector3.RIGHT, tempo * _w(4.0))
			elif nome.begins_with("ponta") and modo != "parado": q = q * Quaternion(Vector3.BACK, tempo * _w(9.0))
			elif nome == "cabeca" or nome == "cara": q = q * Quaternion(Vector3.UP, sin(tempo * _w(.9)) * .05) * Quaternion(Vector3.RIGHT, s * .02)
			elif nome.begins_with("manto") and modo != "parado": q = q * Quaternion(Vector3.RIGHT, sin(tempo * _w(14.0) + (1.6 if nome.ends_with("D") else 0.0)) * .04)   # o pano treme de leve
			elif nome == "tronco" and modo == "parado" and pecas[c].size() > 3: q = q * Quaternion(Vector3.RIGHT, s * .012)
			elif nome.begins_with("braco") and modo == "parado": q = q * Quaternion(Vector3.RIGHT, s * .025)
			if nome.contains("gira") or nome.begins_with("helice") or nome.begins_with("roda") or nome.begins_with("ponta"): g[0][k] = q
			else: g[0][k] = (g[0][k] as Quaternion).slerp(q, f)
			g[1][k] = (g[1][k] as Vector3).lerp(m[1], f); g[3][k] = lerpf(g[3][k], m[2], f); pecas[c][k].quaternion = g[0][k]; pecas[c][k].position = g[1][k]; if g[3][k] != 1.0 or pecas[c][k].scale.y != 1.0: pecas[c][k].scale = Vector3(1, g[3][k], 1)
		var alvo: Vector3 = (a.b as Vector3).lerp(b.b, clampf(t, 0, 1))
		if modo == "anda": alvo.y += absf(sin(tempo * _w(7.0))) * .03
		g[2] = (g[2] as Vector3).lerp(alvo, f); raizes[c].position = g[2]
	_soltos()

## Flechas, bombas e magias saem da mão, voam para a frente e somem; o clarão aparece só no disparo.
func _soltos() -> void:
	var u := fmod(tempo, duracao())
	for l in luzes: l.no.visible = modo == "golpe" and u >= l.de and u < l.ate
	for v in voam:
		var n: Node3D = v.no; var s: float = u - v.sai; n.visible = modo != "golpe" or s < 0 or u >= v.volta or s < .32
		if modo != "golpe" or s <= 0 or u >= v.volta or not n.visible or not is_inside_tree(): continue
		var g := n.global_transform; var fr := global_basis.z.normalized(); var e := global_basis.get_scale().y; g.origin += (fr * v.vel * s + Vector3.UP * (v.sobe * s - 5.0 * s * s * (1.0 if v.sobe > 0 else 0.0))) * e
		if v.gira != 0: g.basis = Basis(global_basis.x.normalized(), s * v.gira) * g.basis
		n.global_transform = g

## Construções: cada peça "n2_…" só aparece do nível 2 em diante; "n1a2_…" aparece do 1 ao 2.
func nivel(n: int) -> void:
	for l in pecas:
		for p in l: p.visible = _tem(String(p.name), n)
static func _tem(nome: String, n: int) -> bool:
	if nome.length() < 2 or nome[0] != "n" or not nome[1].is_valid_int(): return true
	return n >= int(nome[1]) and not (nome.length() > 3 and nome[2] == "a" and nome[3].is_valid_int() and n > int(nome[3]))

func caixa() -> AABB:   # tamanho na pose atual
	var r := AABB(); var um := true
	for n in find_children("*", "MeshInstance3D", true, false):
		if not n.get_parent().visible: continue
		var t := Transform3D.IDENTITY; var x: Node3D = n
		while x != self: t = x.transform * t; x = x.get_parent()
		var b: AABB = t * (n as MeshInstance3D).mesh.get_aabb(); r = b if um else r.merge(b); um = false
	return r
