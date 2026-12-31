extends Node3D
## Fotografa cenários (formato em cenario.gd): -- <cenas.json> <pasta>
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var l: Array = JSON.parse_string(FileAccess.get_file_as_string(a[0]))
	for c in l:
		var v := SubViewport.new(); v.size = Vector2i(c.w, c.h); v.own_world_3d = true; v.msaa_3d = Viewport.MSAA_4X; v.render_target_update_mode = SubViewport.UPDATE_ALWAYS; add_child(v); Cenario.monta(v, c)
		for i in 8: await get_tree().process_frame
		await RenderingServer.frame_post_draw; v.get_texture().get_image().save_png(a[1].path_join(c.nome + ".png")); v.free()
	print("cena ok"); get_tree().quit()
