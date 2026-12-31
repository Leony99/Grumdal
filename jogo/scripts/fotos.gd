class_name Fotos
extends Node3D
## Tira fotos de peças em blocos num processo só: --folha ou --mini (sem fundo) <pasta> larg alt nome[:giro[:pose ou nível[:vermelho[:altura]]]] …
func _ready() -> void: tirar(OS.get_cmdline_user_args())
func tirar(a: PackedStringArray) -> void:
	var t := Vector2i(int(a[2]), int(a[3])); var v := SubViewport.new(); v.size = t; v.own_world_3d = true; v.msaa_3d = Viewport.MSAA_4X; v.render_target_update_mode = SubViewport.UPDATE_ALWAYS; add_child(v); var mini := a[0] == "--mini"; v.transparent_bg = mini; Luz.montar(v, Color("#4e7079"), not mini, mini)
	var c := Camera3D.new(); c.fov = 24; v.add_child(c); c.current = true
	for q in a.slice(4):
		var p := q.split(":"); var b := Boneco.new("res://blocos/%s.blo" % p[0], p.size() > 3 and p[3] == "1"); b.mexe = false; v.add_child(b)
		if b.dados.is_empty(): print("FALTA ", p[0]); b.free(); continue
		if p.size() > 2 and p[2].is_valid_int(): b.nivel(int(p[2]))
		elif p.size() > 2 and p[2] != "": var m := p[2].split("@"); b.modo = m[0]; b.tempo = float(m[1]) if m.size() > 1 else .7 if m[0] == "golpe" else 0.0; b.aplica(1.0)
		var cx := b.caixa()
		if p.size() > 5 and p[5] == "f":   # quadro fixo, para animação
			b.modo = "parado"; b.tempo = 0.0; b.aplica(1.0); cx = b.caixa(); b.modo = p[2].split("@")[0]; b.tempo = float(p[2].split("@")[1]); b.aplica(1.0); cx = AABB(Vector3(-cx.size.y * .62, 0, -cx.size.y * .5), Vector3(cx.size.y * 1.24, cx.size.y * 1.12, cx.size.y * 1.25))
		enquadra(c, cx, float(p[1]) if p.size() > 1 else 18.0, float(p[4]) if p.size() > 4 else 10.0, float(t.x) / t.y)
		for i in 5: await get_tree().process_frame
		await RenderingServer.frame_post_draw; v.get_texture().get_image().save_png(a[1].path_join(q.replace("/", "_").replace(":", "_") + ".png")); b.free()
	print("fotos ok"); get_tree().quit()
static func enquadra(c: Camera3D, x: AABB, giro: float, sobe: float, asp: float, folga := 1.08) -> void:
	var g := deg_to_rad(giro); var s := deg_to_rad(sobe); var m := x.get_center(); var dir := Vector3(sin(g) * cos(s), sin(s), cos(g) * cos(s)); c.position = m + dir * 100; c.look_at(m); var bs := c.basis; var tg := tan(deg_to_rad(c.fov * .5)); var lo := Vector2(9e9, 9e9); var hi := -lo
	for i in 8: var e := x.get_endpoint(i) - m; var u := Vector2(e.dot(bs.x), e.dot(bs.y)); lo = lo.min(u); hi = hi.max(u)
	var fundo := (absf(x.size.x * sin(g)) + absf(x.size.z * cos(g))) * .32; var d := maxf((hi.y - lo.y) * .5 / tg, (hi.x - lo.x) * .5 / (tg * asp)) * folga + fundo; m += bs.x * (lo.x + hi.x) * .5 + bs.y * (lo.y + hi.y) * .5; c.position = m + dir * d; c.look_at(m); c.near = maxf(.05, d * .05); c.far = d * 8 + 200
