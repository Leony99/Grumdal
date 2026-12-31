class_name Cenario
extends SubViewportContainer
## O cenário vivo do menu (dados/cenario.json): construções, tropas paradas respirando, nuvens passando.
var vista := SubViewport.new()
var nuvens := []

func _init(caminho := "res://dados/cenario.json") -> void:
	stretch = true; mouse_filter = Control.MOUSE_FILTER_IGNORE; vista.own_world_3d = true; vista.msaa_3d = Viewport.MSAA_4X; add_child(vista); var c: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(caminho))
	for b in monta(vista, c, true):
		if b.get_meta("nome", "").begins_with("cena_nuvem"): nuvens.append(b)

func _process(d: float) -> void:
	for n in nuvens: n.position.x = n.position.x + d * .35 if n.position.x < 48 else -48.0

## Cena: {fov, de, para, ceu, chao:[cores], nevoa, noite, sol, cor_sol, forca, itens:[[modelo, x, z, giro, nível ou pose, vermelho, escala, altura] ou ["luz", x, z, cor, altura, força, alcance]]}
static func monta(v: SubViewport, c: Dictionary, vivo := false) -> Array:
	var e := Luz.montar(v, Color(c.ceu)); var sol: DirectionalLight3D = v.get_child(v.get_child_count() - 3); sol.directional_shadow_max_distance = 130; var l := []
	if c.has("sol"): sol.rotation_degrees = Vector3(c.sol[0], c.sol[1], 0)
	if c.get("noite", false): sol.light_color = Color("#8fb0ff"); sol.light_energy = .75; e.ambient_light_color = Color("#6f86c8"); e.ambient_light_energy = .42; e.glow_intensity = .8
	if c.has("cor_sol"): sol.light_color = Color(c.cor_sol); sol.light_energy = c.get("forca", 1.7)
	e.fog_enabled = true; e.fog_light_color = Color(c.ceu); e.fog_light_energy = 1.0; e.fog_density = c.get("nevoa", .006); e.fog_sky_affect = 0.0; _chao(v, c)
	for q in c.itens:
		if q[0] == "luz": var o := OmniLight3D.new(); o.position = Vector3(q[1], q[4], q[2]); o.light_color = Color(q[3]); o.light_energy = q[5]; o.omni_range = q[6]; o.shadow_enabled = true; v.add_child(o); continue
		var b := Boneco.new("res://blocos/%s.blo" % q[0], q.size() > 5 and int(q[5]) == 1); v.add_child(b)
		if b.dados.is_empty(): push_error("falta o modelo " + str(q[0])); continue
		var p = q[4] if q.size() > 4 else 5; b.mexe = vivo; b.set_meta("nome", q[0]); b.tempo = fmod(absf(q[1] * 3.1 + q[2] * 1.3), 1.0) * (3.0 if vivo else 1.0)
		if p is String:
			b.modo = p.split("@")[0]
			if "@" in p: b.tempo = float(p.split("@")[1])
			elif p == "golpe": b.tempo = .5 + fmod(absf(q[1] * 1.7 + q[2]), 1.0) * .4
			b.aplica(1.0)
		elif "_" in q[0]: b.nivel(maxi(1, int(p)))
		if q[0].begins_with("cena_"): b.set_process(false)
		b.scale *= float(q[6]) if q.size() > 6 else 1.0; b.rotation.y = deg_to_rad(q[3]); b.position = Vector3(q[1], q[7] if q.size() > 7 else 0.0, q[2]); l.append(b)
	var k := Camera3D.new(); k.fov = c.fov; v.add_child(k); k.look_at_from_position(Vector3(c.de[0], c.de[1], c.de[2]), Vector3(c.para[0], c.para[1], c.para[2])); k.current = true; k.far = 600; return l

static func _chao(v: Node, c: Dictionary) -> void:
	var n := 256; var im := Image.create(n, n, false, Image.FORMAT_RGB8); var s := RandomNumberGenerator.new(); s.seed = 7; var cs := []
	for x in c.chao: cs.append(Color(x))
	for y in n:
		for x in n: im.set_pixel(x, y, cs[mini(cs.size() - 1, int(s.randf() * s.randf() * 1.5 * cs.size()))])
	var m := MeshInstance3D.new(); var p := PlaneMesh.new(); p.size = Vector2(400, 400); m.mesh = p; im.generate_mipmaps(); var t := StandardMaterial3D.new(); t.albedo_texture = ImageTexture.create_from_image(im); t.uv1_scale = Vector3(25, 25, 1); t.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS_ANISOTROPIC; t.roughness = 1.0; t.metallic_specular = .1; m.material_override = t; v.add_child(m)
