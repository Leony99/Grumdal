class_name Luz
## A luz dos modelos em blocos, igual em todas as telas: sol quente, céu claro e cor viva.
const PERFIS := ["Econômico", "Equilibrado", "Ultra"]
static var perfil := 2

static func configurar(raiz: Viewport, nome: String) -> void:
	perfil = PERFIS.find(nome)
	if perfil < 0: perfil = 1
	raiz.msaa_3d = [Viewport.MSAA_2X, Viewport.MSAA_4X, Viewport.MSAA_8X][perfil]
	RenderingServer.directional_shadow_atlas_set_size([1024, 2048, 4096][perfil], false)
	RenderingServer.directional_soft_shadow_filter_set_quality([0, 2, 5][perfil])

static func aplicar(v: Node, e: Environment, transparente := false) -> void:
	if v is SubViewport:
		v.msaa_3d = [Viewport.MSAA_DISABLED, Viewport.MSAA_2X, Viewport.MSAA_4X][perfil]
	e.ssao_enabled = perfil > 0
	e.ssil_enabled = perfil == 2 and not transparente
	e.glow_enabled = perfil > 0 and not transparente

static func montar(onde: Node, fundo: Color, chao := false, transparente := false) -> Environment:
	var s := DirectionalLight3D.new(); s.rotation_degrees = Vector3(-48, 38, 0); s.light_color = Color("#ffe6bd"); s.light_energy = 1.7; s.shadow_enabled = true; s.shadow_blur = 1.2; s.directional_shadow_max_distance = 90; s.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL; onde.add_child(s)
	var r := DirectionalLight3D.new(); r.rotation_degrees = Vector3(-20, -150, 0); r.light_color = Color(.62, .78, 1); r.light_energy = .34; onde.add_child(r)
	var w := WorldEnvironment.new(); var e := Environment.new(); e.background_mode = Environment.BG_COLOR if not transparente else Environment.BG_CLEAR_COLOR; e.background_color = fundo; e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.86, .90, 1); e.ambient_light_energy = .50
	e.tonemap_mode = Environment.TONE_MAPPER_FILMIC; e.tonemap_exposure = 1.02; e.tonemap_white = 2.4; e.adjustment_enabled = true; e.adjustment_saturation = 1.07; e.adjustment_contrast = 1.05; e.ssao_radius = .55; e.ssao_intensity = 1.5; e.ssil_radius = 2.0; e.ssil_intensity = .8
	aplicar(onde, e, transparente); e.glow_intensity = .55; e.glow_bloom = .02; e.glow_hdr_threshold = 1.15; w.environment = e; onde.add_child(w)
	if chao:
		var m := MeshInstance3D.new(); var p := PlaneMesh.new(); p.size = Vector2(900, 900); m.mesh = p; var t := ShaderMaterial.new(); t.shader = Shader.new(); t.shader.code = "shader_type spatial; uniform vec3 cor: source_color; varying vec3 w; void vertex(){w=VERTEX;} void fragment(){float k=smoothstep(6.0,40.0,length(w.xz)); ALBEDO=cor*(1.0-k); EMISSION=cor*k; ROUGHNESS=1.0; SPECULAR=0.0;}"
		t.set_shader_parameter("cor", fundo); m.material_override = t; m.position.y = -.01; onde.add_child(m)
	return e
