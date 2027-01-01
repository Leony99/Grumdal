extends Node3D
## A aura dos heróis do Castle Wars: cada raça tem um efeito em cubos, feito uma vez. Quem mexe os cubos é o shader (aura.gdshaderinc).
enum { PARADO, GIRA, SOBE, CHAMA, RAIO, ESPIRAL, PULSA, ALMA }
static var malhas := {}   # raça -> [cheia, transparente]
var lotes := {}           # raça -> [[MultiMesh, nó], ...]
var quem := {}            # raça -> [[lugar, números], ...]
var _cheio: Array
var _claro: Array
var _r := RandomNumberGenerator.new()

func comecar() -> void:
	for r in quem: quem[r].clear()

## "voa": a altura de quem voa. O que fica no chão continua no chão.
func por(raca: String, p: Vector3, tamanho: float, fase: float, voa: float) -> void:
	if not quem.has(raca): quem[raca] = []
	quem[raca].append([Transform3D(Basis.from_scale(Vector3.ONE * tamanho), p), Color(fase, voa / tamanho, 0, 0)])

func mostrar() -> void:
	for r in quem:
		var l: Array = quem[r]
		if l and not lotes.has(r): lotes[r] = _lote(r)
		for q in lotes.get(r, []):
			var m: MultiMesh = q[0]
			if l.size() > m.instance_count: m.instance_count = l.size() + 4
			m.visible_instance_count = l.size(); q[1].visible = not l.is_empty()
			for i in l.size(): m.set_instance_transform(i, l[i][0]); m.set_instance_custom_data(i, l[i][1])

func _lote(raca: String) -> Array:
	if not malhas.has(raca): _cheio = _vazio(); _claro = _vazio(); _r.seed = 7; _faz(raca); malhas[raca] = [_malha(_cheio), _malha(_claro)]
	var r := []
	for i in 2:
		if not malhas[raca][i]: continue
		var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; m.mesh = malhas[raca][i]
		var t := ShaderMaterial.new(); t.shader = preload("res://shaders/aura_clara.gdshader") if i else preload("res://shaders/aura.gdshader")
		var n := MultiMeshInstance3D.new(); n.multimesh = m; n.material_override = t; n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; n.custom_aabb = AABB(Vector3(-600, -20, -600), Vector3(1200, 80, 1200)); add_child(n); r.append([m, n])
	return r

func _vazio() -> Array: return [PackedVector3Array(), PackedVector3Array(), PackedColorArray(), PackedFloat32Array(), PackedFloat32Array(), PackedInt32Array()]

func _malha(d: Array) -> ArrayMesh:
	if d[0].is_empty(): return null
	var a := []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = d[0]; a[Mesh.ARRAY_NORMAL] = d[1]; a[Mesh.ARRAY_COLOR] = d[2]; a[Mesh.ARRAY_CUSTOM0] = d[3]; a[Mesh.ARRAY_CUSTOM1] = d[4]; a[Mesh.ARRAY_INDEX] = d[5]
	var m := ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a, [], {}, Mesh.ARRAY_CUSTOM_RGBA_FLOAT << Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT | Mesh.ARRAY_CUSTOM_RGBA_FLOAT << Mesh.ARRAY_FORMAT_CUSTOM1_SHIFT); return m

## Um cubo: meio, tamanho, cor (com alfa menor que 1, vai para a parte transparente), jeito de se mexer, sorte e os dois números do jeito
func _cubo(c: Vector3, t: Vector3, cor: Color, jeito := PARADO, sorte := 0.0, a := 0.0, b := 0.0, giro := Vector3.ZERO) -> void:
	var d := _claro if cor.a < 1 else _cheio; var bs := Basis.from_euler(giro)
	for e in [Vector3.RIGHT, Vector3.LEFT, Vector3.UP, Vector3.BACK, Vector3.FORWARD]:   # a face de baixo nunca aparece
		var u: Vector3 = Vector3.UP if absf(e.y) < .5 else Vector3.BACK; var v: Vector3 = e.cross(u); var i: int = d[0].size()
		for k in [[-1, -1], [1, -1], [1, 1], [-1, 1]]:
			d[0].append(c + bs * ((e + v * k[0] + u * k[1]) * t * .5)); d[1].append(bs * e); d[2].append(cor); d[3].append_array([c.x, c.y, c.z, jeito]); d[4].append_array([sorte, a, b, 0.0])
		d[5].append_array([i, i + 1, i + 2, i, i + 2, i + 3])

func _em(a: float, r: float, y: float) -> Vector3: return Vector3(cos(a) * r, y, sin(a) * r)

func _anel(r: float, larg: float, c: Color, falha := 0.0, px := .12) -> void:
	var k := int(ceil((r + larg) / px))
	for i in range(-k, k + 1): for j in range(-k, k + 1):
		var d := Vector2(i, j).length() * px
		if d >= r and d < r + larg and _r.randf() >= falha: _cubo(Vector3(i * px, .03, j * px), Vector3(px, .03, px), c)

func _disco(r: float, c: Color) -> void:
	var px := .24; var k := int(ceil(r / px))
	for i in range(-k, k + 1): for j in range(-k, k + 1): if Vector2(i, j).length() * px < r: _cubo(Vector3(i * px, .005, j * px), Vector3(px, .01, px), c)

func _faz(raca: String) -> void:
	match raca:
		"humano":   # feixes de luz e auréola
			var c := Color("#ffe48f"); _disco(1.45, Color(c, .35)); _anel(1.4, .16, Color("#fffbe6"))
			for k in 9:
				var a := k * TAU / 9 + .2; var alto := (1.6 + _r.randf() * 1.5) * (.4 if sin(a) > .2 else 1.0)
				for s in 5: _cubo(_em(a, 1.35, alto * (s + .5) / 5 + .16), Vector3(.22, alto / 5, .22), Color(c.lerp(Color.WHITE, .45), .85 - s * .15), PULSA, k * .11)
			for k in 16: _cubo(_em(k * TAU / 16, .5, 3.1), Vector3(.18, .1, .18), Color("#ffe36a") if k % 4 else Color("#fffbe6"), GIRA, 0, 1.2, .05)
			for k in 8: _cubo(_em(k * 2.4, .9 + _r.randf() * .5, .3), Vector3.ONE * .09, Color("#fff6c8"), SOBE, _r.randf(), 2.6, .3)
		"orc":   # raios vermelhos e chão rachado
			var c := Color("#ff3020"); var c2 := Color("#ff9a50"); _disco(1.5, Color(c, .28))
			for k in 7:
				var g := k * TAU / 7
				for s in 9: g += _r.randf_range(-.17, .17); _cubo(_em(g, .5 + s * .17, .03), Vector3(.17, .04, .17), c if s % 3 else c2)
			for k in 7:
				var a := k * TAU / 7 + .5; var p := _em(a, 1.35, .1); var q := _r.randf()
				for s in 5 if sin(a) > .3 else 11: p += Vector3(_r.randf_range(-.17, .17), .2, _r.randf_range(-.1, .1)); _cubo(p, Vector3(.19, .26, .19), c2 if s % 3 == 0 else c, RAIO, q)
			for k in 10: _cubo(_em(_r.randf() * TAU, 1 + _r.randf() * .6, .2), Vector3.ONE * .1, c2, SOBE, _r.randf(), 1.8, .6)
		"morto":   # almas subindo
			var c := Color("#45f0d8"); _disco(1.45, Color(c, .28)); _anel(1.4, .16, c, .3)
			for k in 5:
				var b := _em(k * TAU / 5 + .3, 1.45, .35); var q := k * .4
				for s in range(3, -1, -1): _cubo(b + Vector3(sin(s * 1.3) * .1, .3 - s * .14, 0), Vector3(.4 - s * .09, .17, .24 - s * .04), Color(c, .8 - s * .17), ALMA, q, 2.3, .2)
				_cubo(b + Vector3(0, .6, 0), Vector3(.46, .46, .3), Color("#d8fff8", .94), ALMA, q, 2.3, .2)
				for o in [-.11, .11]: _cubo(b + Vector3(o, .62, .16), Vector3(.1, .14, .04), Color("#063c3a", .99), ALMA, q, 2.3, .2)
		"elfo":   # folhas em espiral e raízes floridas
			var c := Color("#4fe03c"); _disco(1.4, Color(c, .25)); _anel(1.35, .24, Color("#3a8f2a"), .15)
			for k in 12: _cubo(_em(k * TAU / 12, 1.5, .12), Vector3(.2, .2, .2), [Color("#ff8fd0"), Color("#fff6b0"), c][k % 3])
			for k in 30: _cubo(_em(k * .62, 1.5, .2), Vector3(.28, .05, .15), c if k % 2 else Color("#d6ff8a"), ESPIRAL, k / 30.0, 3.0, .16, Vector3(_r.randf() * 1.5, 0, _r.randf()))
		"anao":   # pedras de runa girando
			var c := Color("#38a4ff"); _disco(1.45, Color(c, .28)); _anel(1.42, .14, c)
			for k in 6:
				var a := k * TAU / 6; var b := _em(a, 1.5, .85 + .25 * (k % 2)); var g := PI / 2 - a; var bs := Basis(Vector3.UP, g); var q := k / 6.0
				_cubo(b, Vector3(.5, .74, .2), Color("#6d7886"), GIRA, q, .45, .1, Vector3(0, g, 0))
				for p in [[0, 0], [0, 1], [0, -1], [0, 2], [0, -2], [1, 1], [1, -1] if k % 2 else [1, 2], [-1, 0] if k % 3 else [-1, -1]]:
					_cubo(b + bs * Vector3(p[0] * .1, p[1] * .11, 0), Vector3(.1, .11, .27), Color("#d0f0ff") if k % 2 else c, GIRA, q, .45, .1, Vector3(0, g, 0))
		"demonio":   # roda de fogo
			var c := Color("#ff6a10"); var c2 := Color("#ffd84a"); _disco(1.4, Color(c, .4))
			for k in 20:
				var a := k * TAU / 20; var alto := 2 + _r.randi() % 3 if sin(a) > .25 else 4 + _r.randi() % 5; var q := _r.randf(); a += _r.randf_range(-.05, .05)
				for s in alto: var t := .36 * (1.0 - float(s) / (alto + 1)); _cubo(_em(a, 1.38, .17 + s * .22), Vector3(t, .25, t), Color("#ffe870") if s == 0 else c2 if s < alto * .4 else c if s < alto * .75 else Color("#d02810"), CHAMA, q)
			for k in 14: _cubo(_em(_r.randf() * TAU, 1.0 + _r.randf() * .6, .3), Vector3.ONE * .1, c2, SOBE, _r.randf(), 3.0, .45)
		"goblin":   # poça tóxica, bolhas e moedas
			var c := Color("#b8f018"); _disco(1.25, Color("#6a9a10", .65)); _anel(1.2, .45, Color("#86b814"), .42, .15)
			for k in 18: var a := k * TAU / 18; _cubo(_em(a, 1.0 + _r.randf() * .6, .2), Vector3.ONE * (.14 + _r.randf() * .22), Color(c if k % 3 else Color("#f4ff9a"), .82), SOBE, _r.randf(), .9 if sin(a) > .2 else 2.5, .22 + _r.randf() * .2)
			for k in 5: _cubo(_em(k * TAU / 5, 1.55, .9 + (k % 2) * .5), Vector3(.3, .3, .08), Color("#ffc21a"), GIRA, k * .2, .8, .18, Vector3(0, k, 0))
		"troll":   # tochas de caveira e fumaça roxa
			var c := Color("#a848ff"); var c2 := Color("#e8b8ff"); _disco(1.45, Color(c, .3)); _anel(1.4, .14, c, .25)
			for k in 4:
				var b := _em(k * TAU / 4 + PI / 4, 1.55, 0); _cubo(b + Vector3(0, .4, 0), Vector3(.13, .8, .13), Color("#6b4426")); _cubo(b + Vector3(0, .88, 0), Vector3(.36, .32, .3), Color("#efe6cf"))
				for o in [-.09, .09]: _cubo(b + Vector3(o, .9, .15), Vector3(.09, .1, .04), Color("#3a1050"))
				for s in 5: _cubo(b + Vector3(0, 1.1 + s * .17, 0), Vector3(.32 - s * .06, .19, .3 - s * .055), c2 if s < 2 else c, CHAMA, k * .27, 1.0)
			for k in 26: _cubo(_em(k * .9, 1.2, .2), Vector3.ONE * (.13 + _r.randf() * .12), Color(c, .55), ESPIRAL, k / 26.0, 2.9, .14)
		"anjo":
			var c := Color("#ffe39a")
			_disco(1.36, Color(c, .16))
			_anel(1.32, .1, c)
			for k in 12:
				_cubo(_em(k * TAU / 12, 1.24, .15), Vector3(.09, .24, .09), c, SOBE, k / 12.0, 1.8, .6)
		"mino":   # pedras erguidas e poeira
			_anel(1.15, .5, Color("#5a2f12"), .45, .15)
			for k in 9: var t := .26 + _r.randf() * .28; _cubo(_em(k * TAU / 9, 1.5, .5 + _r.randf() * 1.3), Vector3(t, t * .8, t), Color("#a08c78").lerp(Color("#7a5234"), _r.randf()), GIRA, _r.randf(), .35, .22, Vector3(_r.randf(), _r.randf() * 3, _r.randf()))
			for k in 24: _cubo(_em(_r.randf() * TAU, 1.2 + _r.randf() * .6, .17), Vector3.ONE * (.14 + _r.randf() * .2), Color("#e0a860", .5), SOBE, _r.randf(), .9, .5)
