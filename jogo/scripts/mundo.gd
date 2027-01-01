class_name Mundo
extends Node3D
## O mapa da partida: chão, árvores, tropas, construções, tiros, fagulhas e a câmera. Só mostra o que o motor manda.
const OLHA := .92     # quanto a câmera olha para baixo
## cor, espalha, tamanho, cresce, dura, sobe, peso, folga
const PO := {"golpe": ["#fff2c0", 3, .2, .22, 2, 0, .15], "crit": ["#ffb52e", 4.5, .3, .32, 3, 0, .15], "sangue": ["#a8281e", 2.2, .18, .5, 2.6, 9, .15], "poeira": ["#c8a878", 1.6, .42, .6, .8, 0, .2], "fogo": ["#ff8a1e", .5, .36, .45, 2.2, 0, .15], "fumaca": ["#5c5a60", .6, .6, 1.2, 1.4, 0, .2], "nevoa": ["#d4dce8", .5, .6, .8, .6, 0, .5], "cura": ["#6dff8a", .4, .24, .8, 2.4, 0, .5], "alma": ["#6ff5da", .5, .3, .9, 2.4, 0, .4], "grito": ["#ff5a3a", .3, .2, .5, 2.2, 0, .4], "ouro": ["#ffd23a", 1.8, .22, .7, 4.5, 9, .15], "tiro": ["#ffc84a", 0, .4, .22, 0, 0, .02], "bomba": ["#2a2a2e", 0, .4, .1, 0, 0, .01], "faisca": ["#ffdf7a", 7, .24, .4, 5, 8, .15], "azul": ["#8fd6ff", .3, .22, .3, 0, 0, .05], "magia": ["#ffe9a0", 3, .3, .7, 3, 0, .6],
	"veneno": ["#8fe83a", .5, .26, .6, 1.8, 0, .4], "gelo": ["#a8e8ff", .6, .26, .6, 1.2, 0, .4], "folha": ["#7ad04a", 1.2, .22, .8, 1.5, 3, .3], "brilho": ["#fff0a0", .3, .16, .7, 1, 0, .3], "lasca": ["#b0804a", 2.4, .24, .6, 3, 9, .2], "pedra": ["#9a9ca4", 2.4, .28, .6, 3, 9, .2]}
var cam := Camera3D.new()
var piso := 0.0
var direcao_sombra := Vector3.ZERO
var vista := Vector3(0, 0, 34)    # x, z, distância
var quer := 34.0
var perto := 17.0
var longe := 58.0
var lim := Rect2()
var cores: Array[Color] = []
var dt := .1
var modelos: PackedStringArray = []
var lotes: Array = []
var antes := {}
var agora := {}
var ordem: Array = []
var tiros_a := {}
var tiros: Array = []
var obras: Array = []
var tropas := Tropas.new()
var predios := Tropas.new()
var passo := {}
var giro := {}
var barras: Array
var discos: Array
var auras := preload("res://scripts/auras.gd").new()   # o efeito em volta dos heróis do Castle Wars
var riscos: Array
var setas: Array
var cubos: Array
var po := GPUParticles3D.new()
var aneis: Array = []
var raios: Array = []
var chao: ShaderMaterial
var relevo := {}
var barras_obra: Array = []
var marcas_obra: Array = []
var fixos: Array = []
var agito := 0.0
var hora := 0.0

func montar(m: Dictionary, cs: Array, passo_dt: float) -> void:
	dt = passo_dt; for c in cs: cores.append(Color(c))
	var amb := Luz.montar(self, Color(m.ceu)); amb.ssil_enabled = false
	var sol := get_child(get_child_count() - 3) as DirectionalLight3D
	var luz := -sol.transform.basis.z
	direcao_sombra = luz / -luz.y
	cam.fov = 34; cam.near = 1.0; cam.far = 300; add_child(cam); cam.make_current(); add_child(tropas); add_child(predios)
	vista = Vector3(m.vista[0], m.vista[1], m.vista[2]); quer = vista.z; perto = m.vista[3]; longe = m.vista[4]; lim = Rect2(m.lim[0], m.lim[1], m.lim[2] - m.lim[0], m.lim[3] - m.lim[1])
	var g: Dictionary = m.chao; var b := String(g.t).to_ascii_buffer(); for i in b.size(): b[i] -= 48
	chao = ShaderMaterial.new(); chao.shader = preload("res://shaders/chao.gdshader"); chao.set_shader_parameter("tipos", ImageTexture.create_from_image(Image.create_from_data(int(g.w), int(g.h), false, Image.FORMAT_R8, b))); pinta(m); chao.set_shader_parameter("area", Vector4(g.x, g.z, g.w * g.cel, g.h * g.cel))
	var n := MeshInstance3D.new(); add_child(n)
	if m.has("alto"): relevo = m.alto; piso = relevo.v.min(); n.mesh = _relevo()
	else: var p := PlaneMesh.new(); p.size = Vector2(g.w, g.h) * g.cel + Vector2(160, 160); n.mesh = p; n.position = Vector3(g.x + g.w * g.cel / 2, 0, g.z + g.h * g.cel / 2)
	n.material_override = chao; fixos = Tropas.fixos(self, m.itens, 16.0, true) if m.has("alto") or m.has("setores") else Tropas.fixos(self, m.itens)
	var caixa := BoxMesh.new(); caixa.size = Vector3.ONE; var q := PlaneMesh.new(); q.size = Vector2(2, 2); var qd := QuadMesh.new(); qd.size = Vector2.ONE
	barras = _muitos(qd, preload("res://shaders/barra.gdshader")); add_child(auras); discos = _muitos(q, preload("res://shaders/disco.gdshader")); (discos[1].material_override as Material).render_priority = -1
	var brilha := Shader.new(); brilha.code = "shader_type spatial; render_mode unshaded, fog_disabled; varying flat vec3 c; void vertex(){ c = COLOR.rgb; } void fragment(){ ALBEDO = c * c * mix(.8, 1.35, abs(NORMAL.y)); }"
	cubos = _muitos(caixa, brilha); riscos = _muitos(caixa, brilha); setas = _muitos(_flecha(), brilha)
	var fag := ShaderMaterial.new(); fag.shader = preload("res://shaders/fagulha.gdshader"); po.process_material = fag; po.amount = 3000; po.lifetime = 2.0; po.emitting = false; po.fixed_fps = 0; po.draw_pass_1 = caixa.duplicate(); po.custom_aabb = AABB(Vector3(-600, -20, -600), Vector3(1200, 80, 1200)); var fm := ShaderMaterial.new(); fm.shader = brilha; po.material_override = fm; po.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(po)
	camera(0)

## As cores do chão: quatro tons por tipo; a última linha é o barranco. Chamado de novo quando a base ganha o tema da raça.
func pinta(m: Dictionary) -> void:
	var tons: Array = m.tons.duplicate(); tons.append(m.get("barranco", ["#6b5a44", "#7a674e", "#877458", "#927e60"])); var it := Image.create(5, tons.size(), false, Image.FORMAT_RGBAF)
	for y in tons.size():
		for x in 4: it.set_pixel(x, y, Color(tons[y][x]).srgb_to_linear())
		# A quinta coluna guarda a cor linear e o índice do desenho no alfa.
		var detalhe := Color(0, 0, 0, 0)
		if tons[y].size() > 5:
			detalhe = Color(tons[y][4]).srgb_to_linear()
			detalhe.a = float(tons[y][5])
		it.set_pixel(4, y, detalhe)
	chao.set_shader_parameter("tons", ImageTexture.create_from_image(it))

func enfeita(itens: Array) -> void: fixos.append_array(Tropas.fixos(self, itens))

func _muitos(malha: Mesh, sh: Shader) -> Array:
	var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_colors = true; m.use_custom_data = true; m.mesh = malha; var n := MultiMeshInstance3D.new(); n.multimesh = m; var t := ShaderMaterial.new(); t.shader = sh; n.material_override = t; n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; n.custom_aabb = AABB(Vector3(-600, -20, -600), Vector3(1200, 80, 1200)); add_child(n); return [m, n, 0]

func _bota(q: Array, t: Transform3D, cor: Color, extra := Color(0, 0, 0, 0)) -> void:
	var m: MultiMesh = q[0]; var i: int = q[2]
	if i >= m.instance_count: var v := m.buffer; m.instance_count = maxi(64, m.instance_count * 2); v.resize(m.instance_count * 20); m.buffer = v
	m.set_instance_transform(i, t); m.set_instance_color(i, cor); m.set_instance_custom_data(i, extra); q[2] = i + 1

func _flecha() -> ArrayMesh:
	var s := SurfaceTool.new(); s.begin(Mesh.PRIMITIVE_TRIANGLES)
	for c in [[Vector3(.07, .07, .8), Vector3.ZERO, "#c89a5a"], [Vector3(.15, .15, .16), Vector3(0, 0, .46), "#dfe7ec"], [Vector3(.07, .07, .1), Vector3(0, 0, .58), "#ffffff"], [Vector3(.22, .05, .2), Vector3(0, 0, -.36), "#ffffff"], [Vector3(.05, .22, .2), Vector3(0, 0, -.36), "#ffffff"]]:
		var b := BoxMesh.new(); b.size = c[0]; var a := b.get_mesh_arrays(); var cs := PackedColorArray(); cs.resize(a[Mesh.ARRAY_VERTEX].size()); cs.fill(Color(c[2])); a[Mesh.ARRAY_COLOR] = cs; var m := ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); s.append_from(m, 0, Transform3D(Basis.IDENTITY, c[1]))
	return s.commit()

## ---- relevo (só no Troll and Elves) ----
func altura(x: float, z: float) -> float:
	if relevo.is_empty(): return 0.0
	var w := int(relevo.w); var fx := clampf(x / relevo.cel, 0, w - 1.001); var fz := clampf(z / relevo.cel, 0, relevo.h - 1.001); var i := int(fx); var j := int(fz); var v: Array = relevo.v; var a := j * w + i; return lerpf(lerpf(v[a], v[a + 1], fx - i), lerpf(v[a + w], v[a + w + 1], fx - i), fz - j)

## Cada setor conserva os mesmos triângulos e normais. O Godot pode
## descartar o relevo distante, sem costuras entre setores.
const LADO := 24
func _setor(x0: int, z0: int) -> ArrayMesh:
	var w := int(relevo.w); var h := int(relevo.h); var c: float = relevo.cel; var v: Array = relevo.v; var V := PackedVector3Array(); var N := PackedVector3Array()
	for j in range(z0, mini(z0 + LADO, h - 1)):
		for i in range(x0, mini(x0 + LADO, w - 1)):
			var a := Vector3(i * c, v[j * w + i], j * c); var b := Vector3((i + 1) * c, v[j * w + i + 1], j * c); var d := Vector3(i * c, v[(j + 1) * w + i], (j + 1) * c); var e := Vector3((i + 1) * c, v[(j + 1) * w + i + 1], (j + 1) * c)
			for t in [[a, b, d], [b, e, d]]: var n: Vector3 = (t[2] - t[0]).cross(t[1] - t[0]).normalized(); V.append_array(t); N.append_array([n, n, n])
	return _malha_terreno(V, N)

func _relevo() -> ArrayMesh:
	var w := int(relevo.w)
	var h := int(relevo.h)
	var c: float = relevo.cel
	var v: Array = relevo.v
	var V := PackedVector3Array()
	var N := PackedVector3Array()
	for z in range(0, h - 1, LADO):
		for x in range(0, w - 1, LADO):
			var parte := MeshInstance3D.new()
			parte.mesh = _setor(x, z)
			parte.material_override = chao
			add_child(parte)
	var y0: float = v[0]; var X := (w - 1) * c; var Z := (h - 1) * c   # a borda continua reta, para não aparecer o fim do mundo
	for r in [[-60, -60, X + 60, 0], [-60, Z, X + 60, Z + 60], [-60, 0, 0, Z], [X, 0, X + 60, Z]]: var a := Vector3(r[0], y0, r[1]); var b := Vector3(r[2], y0, r[1]); var d := Vector3(r[0], y0, r[3]); var e := Vector3(r[2], y0, r[3]); V.append_array([a, b, d, b, e, d]); for k in 6: N.append(Vector3.UP)
	return _malha_terreno(V, N)

static func _malha_terreno(V: PackedVector3Array, N: PackedVector3Array) -> ArrayMesh:
	var ar := []; ar.resize(Mesh.ARRAY_MAX); ar[Mesh.ARRAY_VERTEX] = V; ar[Mesh.ARRAY_NORMAL] = N; var m := ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, ar); return m

## ---- câmera ----
func camera(d: float) -> void:
	vista.z = lerpf(vista.z, quer, 1.0 - exp(-10.0 * d)); vista.x = clampf(vista.x, lim.position.x, lim.end.x); vista.y = clampf(vista.y, lim.position.y, lim.end.y); agito = maxf(0, agito - d * 1.6); var y := altura(vista.x, vista.y); var o := Vector3(vista.x, y, vista.y)
	cam.position = o + Vector3(0, sin(OLHA) * vista.z, cos(OLHA) * vista.z); cam.look_at(o); if agito > 0: cam.position += Vector3(sin(hora * 71), sin(hora * 83), 0) * agito * .35

## O chão liso debaixo do mouse, sem o relevo: arrastar a câmera por ele não treme.
func plano(m: Vector2) -> Vector2:
	var o := cam.project_ray_origin(m); var d := cam.project_ray_normal(m); if d.y > -.05: d.y = -.05
	var p := o - d * (o.y / d.y); return Vector2(p.x, p.z)

func ponto(m: Vector2) -> Vector2:
	var o := cam.project_ray_origin(m); var d := cam.project_ray_normal(m); if d.y > -.05: d.y = -.05
	var p := o - d * (o.y / d.y)
	for i in 4 if relevo else 0: p = o - d * ((o.y - altura(p.x, p.z)) / d.y)
	return Vector2(p.x, p.z)

## Quem está debaixo do mouse: [número, distância em pontos], do mais perto ao mais longe.
func sob(m: Vector2) -> Array:
	var r := []
	for u in ordem:
		var p := cam.unproject_position(Vector3(u[2], altura(u[2], u[4]) + u[3] + 1.0 * u[6], u[4])); var d := p.distance_to(m); if d < 90: r.append([int(u[0]), snappedf(d, .1)])
	r.sort_custom(func(a, b): return a[1] < b[1]); return r.slice(0, 12)

func caixa(r: Rect2) -> Array:
	var l := []
	for u in ordem: if r.has_point(cam.unproject_position(Vector3(u[2], u[3] + .8, u[4]))): l.append(int(u[0]))
	return l

## ---- o que chega do motor ----
func novos(l: Array) -> void: for n in l: modelos.append(n); lotes.append(null)

func recebe(r: Dictionary) -> void:
	if r.has("u"):
		antes = agora; agora = {}; ordem = r.u
		for u in ordem: agora[int(u[0])] = u
		tiros_a.clear(); for t in tiros: tiros_a[t[0]] = t
		tiros = r.get("p", [])
		if hora > 0 and passo.size() > ordem.size() * 3 + 200: for k in passo.keys(): if not agora.has(k): passo.erase(k)
	if r.has("ob"): obras = r.ob; _obras()

func _cor(i: int) -> Color: return cores[i] if i >= 0 and i < cores.size() else Color(1, 1, 1, 0)

func _obras() -> void:
	predios.comecar(); barras_obra.clear(); marcas_obra.clear()
	for o in obras:
		var y: float = altura(o[2], o[4]) + o[3]
		if o[10] >= 0: barras_obra.append([Vector3(o[2], y + o[11], o[4]), Color(o[10], o[12], o[13])])
		if o[1] < 0: marcas_obra.append([Vector3(o[2], y + .1, o[4]), _cor(o[9])]); continue
		var l := predios.lote(modelos[o[1]]); if not l: continue
		var b := Basis(Vector3.UP, o[5]) * Basis.from_scale(Vector3(o[6] * o[8], o[6] * o[7], o[6])); predios.por(l, Transform3D(b, Vector3(o[2], y, o[4])), 0, fmod(o[2] * .37 + o[4] * .21, 1.0) if o[2] * .37 + o[4] * .21 > 0 else .3, o[14], _cor(o[9]), 1.0)
		if o.size() > 15 and o[15]: marcas_obra.append([Vector3(o[2], y + .1, o[4]), Color("#ffd23a"), o[15]])
	predios.mostrar()

# Só descarta quando um mesmo plano exclui o modelo e toda a sombra.
static func fora(planos: Array[Plane], p: Vector3, fim: Vector3, raio: float) -> bool:
	for plano in planos:
		if plano.distance_to(p) > raio and plano.distance_to(fim) > raio: return true
	return false

var ultima_camera := Vector3.INF
var ultima_tela := Vector2.ZERO

## Inclui a projeção até o ponto mais baixo do mapa e uma folga para
## movimentos curtos. Só recalcula quando a câmera anda ou a janela muda.
func _visibilidade(planos: Array[Plane]) -> void:
	var tela := get_viewport().get_visible_rect().size
	if ultima_camera.distance_squared_to(cam.position) < 1.0 and tela == ultima_tela: return
	ultima_camera = cam.position
	ultima_tela = tela
	for lote in fixos:
		var caixa: AABB = lote.custom_aabb
		if not caixa.has_volume(): continue
		var centro := caixa.get_center()
		var fim := centro + direcao_sombra * maxf(0.0, caixa.end.y - piso)
		var visivel := not fora(planos, centro, fim, caixa.size.length() * .5 + 2.0)
		if lote.visible != visivel: lote.visible = visivel

func quadro(al: float, d: float) -> void:
	var planos := cam.get_frustum()
	if not relevo.is_empty(): _visibilidade(planos)
	hora += d; tropas.comecar(); auras.comecar(); for q in [barras, discos, riscos, setas, cubos]: q[2] = 0
	for u in ordem:
		var id := int(u[0]); var a: Array = antes.get(id, u); var x := lerpf(a[2], u[2], al); var z := lerpf(a[4], u[4], al); var anda := Vector2(u[2] - a[2], u[4] - a[4]).length(); if anda > 6: x = u[2]; z = u[4]; anda = 0
		var y := altura(x, z); var pose := int(u[7]); var e := lerpf(a[6], u[6], al); var l := tropas.lote(modelos[u[1]]); if not l: continue
		var g: float = lerp_angle(giro.get(id, u[5]), u[5], 1.0 - exp(-12.0 * d)); giro[id] = g; var f := 0.0; var b := Basis(Vector3.UP, g); var p := Vector3(x, y + lerpf(a[3], u[3], al), z)
		match pose:
			0: f = fposmod(hora / 5.98 + id * .37, 1.0)
			1: f = fposmod(passo.get(id, id * .13) + anda / dt * d / (3.1 * maxf(e, .3)), 1.0); passo[id] = f
			2:
				f = u[8] if a[7] != 2 or a[8] > u[8] else lerpf(a[8], u[8], al); f = f / .47 * l.bate if f < .47 else l.bate + (f - .47) / .53 * (1.0 - l.bate)
			3:
				var m: float = u[8] + (al - 1.0) * dt; b = b * Basis(Vector3.RIGHT, -1.5 * minf(1, m * m * 5.0)); p.y += .15 - maxf(0, m - 1.3) * 1.2; pose = 0
		# Mantém giro e passo atualizados mesmo quando a unidade está fora da tela.
		var raio := maxf(l.raio * absf(e), maxf(u[11], u[16] * 1.25)) + 1.0
		var fim := p + direcao_sombra * maxf(0.0, p.y + raio - piso)
		if fora(planos, p, fim, raio): continue
		tropas.por(l, Transform3D(b.scaled(Vector3.ONE * e), p), pose, f, u[14], _cor(u[9]))
		if u[7] != 3:
			var r: float = u[16]; var s: bool = u[15] == 1; var c := Color("#ffd23a") if s else _cor(u[9]); if u[3] < 1.0 and (c.a > 0 or s): _bota(discos, Transform3D(Basis.from_scale(Vector3(r, 1, r) * (1.25 if s else 1.0)), Vector3(x, y + .06, z)), c, Color(.72 if s else 0.0, .95 if s else .4, 0))
			if u.size() > 17 and u[17]: auras.por(u[17], Vector3(x, y + .07, z), r * .95 * clampf(l.alto / 2.8, 1.0, 1.35), fposmod(id * .37, 1.0), u[3])
			if u[10] >= 0: _bota(barras, Transform3D(Basis.IDENTITY, Vector3(x, p.y + u[11], z)), Color.WHITE, Color(u[10], u[12], u[13]))
	for q in barras_obra: _bota(barras, Transform3D(Basis.IDENTITY, q[0]), Color.WHITE, q[1])
	for q in marcas_obra: var r: float = q[2] if q.size() > 2 else .7 + sin(hora * 4) * .08; _bota(discos, Transform3D(Basis.from_scale(Vector3(r, 1, r)), q[0]), q[1], Color(.8 if q.size() > 2 else .6, .9, 0))
	for m in marcas: _bota(discos, Transform3D(Basis.from_scale(Vector3(m[2], 1, m[2])), Vector3(m[0], altura(m[0], m[1]) + .14, m[1])), Color(m[3]), Color(m[6], m[4], m[5]))
	for t in tiros:
		var a: Array = tiros_a.get(t[0], t); var p := Vector3(lerpf(a[2], t[2], al), lerpf(a[3], t[3], al), lerpf(a[4], t[4], al)); p.y += altura(p.x, p.z); var v := Vector3(t[2] - a[2], t[3] - a[3], t[4] - a[4]); if v.length() < .01: v = Vector3.FORWARD
		if t[1] == "flecha": _bota(setas, Transform3D(Basis.looking_at(-v, Vector3.UP if absf(v.normalized().y) < .98 else Vector3.RIGHT).scaled(Vector3.ONE * t[6]), p), Color.WHITE)
		else: var c := Color(t[5]); var s: float = {"magia": .34, "bomba": .42, "meteoro": .9, "pedra": .4}.get(t[1], .34) * t[6]; _bota(cubos, Transform3D(Basis.from_euler(Vector3(hora * 7, hora * 5, 0)).scaled(Vector3.ONE * s), p), c); if t[1] == "magia": _bota(cubos, Transform3D(Basis.from_euler(Vector3(hora * -5, hora * 8, 1)).scaled(Vector3.ONE * s * .62), p - v.normalized() * s), c.lerp(Color.WHITE, .5))
	for i in range(aneis.size() - 1, -1, -1):
		var q: Array = aneis[i]; q[4] += d; var k: float = q[4] / q[3]; if k >= 1: aneis.remove_at(i); continue
		if q[5] and agora.has(q[5]): q[0] = Vector3(agora[q[5]][2], q[0].y, agora[q[5]][4])
		var r: float = q[1] * (.25 + .75 * (1.0 - pow(1.0 - k, 2.0))) if q[6] else q[1] * (1.25 - k * .5); _bota(discos, Transform3D(Basis.from_scale(Vector3(r, 1, r)), q[0]), q[2], Color(.84 if q[6] else .7, 1.0 - k * k, 0))
	for i in range(raios.size() - 1, -1, -1):
		var q: Array = raios[i]; q[3] -= d; if q[3] <= 0: raios.remove_at(i); continue
		var de: Vector3 = q[0]
		for k in 6:
			var ate: Vector3 = (q[0] as Vector3).lerp(q[1], (k + 1) / 6.0); if k < 5: ate += Vector3(randf() - .5, randf() - .5, randf() - .5) * .8
			_risco(de, ate, .13, q[2]); de = ate
	tropas.mostrar(); auras.mostrar(); for q in [barras, discos, riscos, setas, cubos]: q[0].visible_instance_count = q[2]

func _risco(a: Vector3, b: Vector3, g: float, c: Color) -> void:
	var v := b - a; if v.length() < .01: return
	_bota(riscos, Transform3D(Basis.looking_at(v, Vector3.UP if absf(v.normalized().y) < .98 else Vector3.RIGHT) * Basis.from_scale(Vector3(g, g, v.length())), (a + b) / 2), c)

## Um efeito vindo do motor. Devolve falso quando não é daqui (som, aviso, número que sobe).
func efeito(f: Array) -> bool:
	match f[0]:
		"po":
			var t: Array = PO.get(f[5], PO.golpe); var c := Color(t[0]); var y0 := altura(f[1], f[3])
			for i in int(f[4]):
				var a := randf() * TAU; var v := randf_range(.3, 1) * float(t[1]); var o := Vector3(randf_range(-1, 1), randf_range(-.4, .4), randf_range(-1, 1)) * float(t[6]); var k := randf_range(.8, 1.15); po.emit_particle(Transform3D(Basis.IDENTITY, Vector3(f[1], f[2] + y0, f[3]) + o), Vector3(cos(a) * v, randf_range(.4, 1) * float(t[4]), sin(a) * v), Color(c.r * k, c.g * k, c.b * k), Color(float(t[2]) * randf_range(.7, 1.2), t[5], float(t[3]) * randf_range(.7, 1.2), 0), GPUParticles3D.EMIT_FLAG_POSITION | GPUParticles3D.EMIT_FLAG_VELOCITY | GPUParticles3D.EMIT_FLAG_COLOR | GPUParticles3D.EMIT_FLAG_CUSTOM)
		"onda": aneis.append([Vector3(f[1], altura(f[1], f[2]) + .12, f[2]), f[3], Color(f[4]), f[5], 0.0, 0, true])
		"marca": aneis.append([Vector3(f[1], altura(f[1], f[2]) + .12, f[2]), f[5], Color(f[3]), .38, 0.0, int(f[4]), false])
		"raio": raios.append([Vector3(f[1], altura(f[1], f[2]) + 3.6, f[2]), Vector3(f[3], altura(f[3], f[4]) + 1.0, f[4]), Color("#bfe8ff"), .22])
		"clarao": agito = 1.0
		_: return false
	return true

## ---- neblina e construção sendo escolhida ----
var ultimo_mapa := ""
var nev_tex: ImageTexture
## Um número por quadro do mapa: 0 nunca visto, 1 já visto, 2 à vista.
func neblina(n: Dictionary, mapa: Painel.MiniMapa) -> void:
	if nev_tex and ultimo_mapa == n.t: return
	ultimo_mapa = n.t
	var w := int(n.w); var h := int(n.h); var b := String(n.t).to_ascii_buffer(); var px := PackedByteArray(); px.resize(w * h * 2); var pm := PackedByteArray(); pm.resize(w * h * 4)
	for i in b.size():
		var v := b[i] - 48; px[i * 2] = 255 if v == 2 else 0; px[i * 2 + 1] = 255 if v > 0 else 0; pm[i * 4 + 3] = 0 if v == 2 else 105 if v == 1 else 235
	var im := Image.create_from_data(w, h, false, Image.FORMAT_RG8, px)
	if nev_tex: nev_tex.update(im)
	else: nev_tex = ImageTexture.create_from_image(im); RenderingServer.global_shader_parameter_set("neblina", nev_tex.get_rid()); RenderingServer.global_shader_parameter_set("neblina_tam", Vector4(w * n.cel, h * n.cel, 1, 0))
	var mini := Image.create_from_data(w, h, false, Image.FORMAT_RGBA8, pm)
	if mapa.nevoa is ImageTexture: mapa.nevoa.update(mini)
	else: mapa.nevoa = ImageTexture.create_from_image(mini)

var fantasma := Tropas.new()
var marcas := []
## O que aparece enquanto se escolhe onde construir: a obra transparente, os quadros livres e os círculos de alcance.
func guia(g) -> void:
	if not fantasma.get_parent(): add_child(fantasma)
	fantasma.comecar(); marcas = g.marcas if g else []
	if g and g.get("mod") != null:
		var l := fantasma.lote(modelos[g.mod]); if l: fantasma.por(l, Transform3D(Basis(Vector3.UP, g.rot).scaled(Vector3.ONE * float(g.esc)), Vector3(g.x, altura(g.x, g.z), g.z)), 0, 0, 5.0 if g.ok else 6.0, Color(1, 1, 1, 0))
	fantasma.mostrar(); chao.set_shader_parameter("grade", 1.0 if g and g.has("livres") else 0.0)
	if g and g.has("livres"):
		if g.livres:
			var b := String(g.livres.t).to_ascii_buffer(); for i in b.size(): b[i] = [0, 255, 128][b[i] - 48]   # fora, livre, ocupado
			chao.set_shader_parameter("livres", ImageTexture.create_from_image(Image.create_from_data(int(g.livres.w), int(g.livres.h), false, Image.FORMAT_R8, b))); chao.set_shader_parameter("quadro", g.livres.cel); chao.set_shader_parameter("livre0", Vector2(g.livres.get("x", 0), g.livres.get("z", 0)))
		var a: Array = g.get("alvo", [-9, -9, -9, -9]); chao.set_shader_parameter("alvo", Vector4(a[0], a[1], a[2], a[3])); chao.set_shader_parameter("cor_alvo", Color(.25, 1, .3) if g.ok else Color(1, .25, .15))
