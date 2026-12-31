extends SceneTree
## Monta os .pck a partir de uma lista (json): {"saida.pck": [["res://caminho", "arquivo no disco"], ...]}
func _init() -> void:
	var l: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(OS.get_cmdline_user_args()[0]))
	for s in l:
		var p := PCKPacker.new(); var e := p.pck_start(s)
		for a in l[s]: e = maxi(e, p.add_file(a[0], a[1]))
		e = maxi(e, p.flush()); print("PACOTE ", s.get_file(), " ", l[s].size(), " arquivos, erro ", e)
	quit()
