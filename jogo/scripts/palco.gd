class_name Palco
extends SubViewportContainer
## O palco 3D, na tela toda, com o cenário desfocado atrás: mostra um modelo em blocos, gira com o mouse e aproxima com a roda.
## "livre" é o pedaço da tela sem painéis (de 0 a 1), onde o modelo fica centralizado.
var vista := SubViewport.new()
var cam := Camera3D.new()
var eixo := Node3D.new()
var fundo := MeshInstance3D.new()
var sombra := MeshInstance3D.new()
var modelo: Boneco
var livre := Rect2(0, 0, 1, 1)
var giro := -.3
var inclina := .2
var zoom := 1.0
var alvo := AABB(Vector3(-1, 0, -1), Vector3(2, 2, 2))
var vendo := AABB()
var arrasta := false
var gira_so := true

func _init() -> void:
	stretch = true; vista.own_world_3d = true; vista.msaa_3d = Viewport.MSAA_4X; add_child(vista); mouse_default_cursor_shape = Control.CURSOR_DRAG
	Luz.montar(vista, Color("#8fd0f0")); vista.add_child(eixo); vista.get_child(0).light_specular = .35; vista.get_child(1).light_specular = .35; vista.add_child(cam); cam.fov = 26
	var q := QuadMesh.new(); q.size = Vector2(2, 2); fundo.mesh = q; fundo.extra_cull_margin = 16000; fundo.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; var m := ShaderMaterial.new(); m.shader = preload("res://shaders/fundo.gdshader"); m.set_shader_parameter("img", load("res://interface/fundo.webp")); fundo.material_override = m; vista.add_child(fundo)
	var p := PlaneMesh.new(); p.size = Vector2(2, 2); sombra.mesh = p; sombra.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; var s := ShaderMaterial.new(); s.shader = preload("res://shaders/sombra.gdshader"); sombra.material_override = s; eixo.add_child(sombra)

func mostrar(caminho: String, modo := "parado", nivel := 0, mantem := false, vermelho := false) -> void:
	if not mantem: giro = -.3; zoom = 1.0; inclina = .2; gira_so = true
	if modelo: modelo.queue_free(); modelo = null
	var b := Boneco.new(caminho, vermelho)
	if b.dados.is_empty(): b.free(); push_error("falta o modelo " + caminho); return
	modelo = b; b.modo = modo
	if nivel > 0: b.nivel(nivel)
	eixo.add_child(b); alvo = b.caixa(); var m := alvo.get_center(); b.position = Vector3(-m.x, 0, -m.z); alvo.position.x -= m.x; alvo.position.z -= m.z; sombra.position.y = alvo.position.y - .01; sombra.scale = Vector3(alvo.size.x * .72, 1, alvo.size.z * .72 + alvo.size.y * .06)
	if not mantem or vendo.size == Vector3.ZERO: vendo = alvo

func _process(d: float) -> void:
	if gira_so and not arrasta: giro += d * .25
	vendo = AABB(vendo.position.lerp(alvo.position, minf(1, d * 7)), vendo.size.lerp(alvo.size, minf(1, d * 7))); enquadrar()

func enquadrar() -> void:
	eixo.rotation.y = giro; var c := Vector3(0, vendo.get_center().y, 0); var asp := maxf(.1, size.x / maxf(1.0, size.y)); var larg := Vector2(vendo.size.x, vendo.size.z).length() * .5; var tg := tan(deg_to_rad(cam.fov * .5)); var alto := vendo.size.y * .5 + larg * sin(maxf(0, inclina)) * .8
	var dist := (maxf(alto * 1.12 / (tg * livre.size.y), larg * 1.04 / (tg * asp * livre.size.x)) + larg * .5) * zoom; cam.position = c + Vector3(0, sin(inclina), cos(inclina)) * dist; cam.look_at(c); cam.near = maxf(.05, dist * .05); cam.far = dist * 6
	var m := livre.get_center() - Vector2(.5, .5); cam.h_offset = -m.x * 2 * tg * asp * dist; cam.v_offset = m.y * 2 * tg * dist; (fundo.material_override as ShaderMaterial).set_shader_parameter("asp", asp)

func _gui_input(e: InputEvent) -> void:
	if e is InputEventMouseButton:
		if e.button_index == MOUSE_BUTTON_LEFT: arrasta = e.pressed
		elif e.button_index == MOUSE_BUTTON_WHEEL_UP and e.pressed: zoom = maxf(.3, zoom * .9); accept_event()
		elif e.button_index == MOUSE_BUTTON_WHEEL_DOWN and e.pressed: zoom = minf(1.5, zoom * 1.1); accept_event()
	elif e is InputEventMouseMotion and arrasta: giro += e.relative.x * .008; inclina = clampf(inclina + e.relative.y * .005, 0, 1.2); gira_so = false
