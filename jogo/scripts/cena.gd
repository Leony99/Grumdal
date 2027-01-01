extends Node3D
## Fotografa cenários (formato em cenario.gd): -- <cenas.json> <pasta>
## Com "cine", a cena ganha luz, céu e lente de cinema (usado por cubos/capas.py)
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var l: Array = JSON.parse_string(FileAccess.get_file_as_string(a[0]))
	for c in l:
		var v := SubViewport.new(); v.size = Vector2i(c.w, c.h); v.own_world_3d = true; v.msaa_3d = Viewport.MSAA_4X; v.render_target_update_mode = SubViewport.UPDATE_ALWAYS; add_child(v); Cenario.monta(v, c)
		if c.has("cine"): _cine(v, c.cine)
		for i in (40 if c.has("cine") else 8): await get_tree().process_frame
		await RenderingServer.frame_post_draw; v.get_texture().get_image().save_png(a[1].path_join(c.nome + ".png")); v.free()
	print("cena ok"); get_tree().quit()

## {sol:[altura, direção, cor, força], enche:[altura, direção, cor, força], ambiente:[cor, força], ceu:[cor de cima, do meio, de baixo], nevoa:[densidade, cor, brilho], foco:[perto, longe, quanto], inclina, corre: graus que quem anda pende para a frente, cubos:[[posição, tamanho, cor, brilho, giros]]}
func _cine(v: SubViewport, c: Dictionary) -> void:
	var luzes := v.get_children().filter(func(n): return n is DirectionalLight3D); var e: Environment = v.get_children().filter(func(n): return n is WorldEnvironment)[0].environment
	for i in 2:
		var q: Array = [c.sol, c.enche][i]; var s: DirectionalLight3D = luzes[i]; s.rotation_degrees = Vector3(q[0], q[1], 0); s.light_color = Color(q[2]); s.light_energy = q[3]; s.light_volumetric_fog_energy = 1.0 - i
	e.ambient_light_color = Color(c.ambiente[0]); e.ambient_light_energy = c.ambiente[1]; e.ssao_enabled = true; e.ssil_enabled = true; e.glow_enabled = true; e.glow_intensity = .45
	e.volumetric_fog_enabled = true; e.volumetric_fog_density = c.nevoa[0]; e.volumetric_fog_albedo = Color(c.nevoa[1]); e.volumetric_fog_emission = Color(c.nevoa[1]); e.volumetric_fog_emission_energy = c.nevoa[2]; e.volumetric_fog_length = 70; e.volumetric_fog_anisotropy = .55; e.volumetric_fog_sky_affect = 0.0
	var g := Gradient.new(); g.set_color(0, Color(c.ceu[0])); g.set_color(1, Color(c.ceu[2])); g.add_point(.66, Color(c.ceu[1])); var t := GradientTexture2D.new(); t.gradient = g; t.fill_from = Vector2(0, 0); t.fill_to = Vector2(0, 1); t.height = 512
	var p := MeshInstance3D.new(); var m := QuadMesh.new(); m.size = Vector2(1000, 320); p.mesh = m; var k := StandardMaterial3D.new(); k.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; k.albedo_texture = t; k.disable_fog = true; p.material_override = k; p.position = Vector3(0, 135, -240); p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; v.add_child(p)
	for q in c.cubos: _cubo(v, q)
	for b in v.get_children(): if b is Boneco and b.modo == "anda": b.rotate_object_local(Vector3.RIGHT, deg_to_rad(c.get("corre", 0.0)))
	var cam := v.get_camera_3d(); cam.rotate_object_local(Vector3.BACK, deg_to_rad(c.get("inclina", 0.0))); var o := CameraAttributesPractical.new(); o.dof_blur_near_enabled = true; o.dof_blur_near_distance = c.foco[0]; o.dof_blur_near_transition = c.foco[0] * .6; o.dof_blur_far_enabled = true; o.dof_blur_far_distance = c.foco[1]; o.dof_blur_far_transition = c.foco[1]; o.dof_blur_amount = c.foco[2]; cam.attributes = o

func _cubo(v: Node, q: Array) -> void:
	var m := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = Vector3(q[1][0], q[1][1], q[1][2]); m.mesh = b; var t := StandardMaterial3D.new(); t.albedo_color = Color(q[2]); t.roughness = .85
	if q[3] > 0: t.emission_enabled = true; t.emission = Color(q[2]); t.emission_energy_multiplier = q[3]; t.disable_fog = q[0][2] < -60; m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.material_override = t; m.position = Vector3(q[0][0], q[0][1], q[0][2]); m.rotation_degrees = Vector3(q[4][0], q[4][1], q[4][2]); v.add_child(m)
