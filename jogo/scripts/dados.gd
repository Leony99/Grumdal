extends Node
## Raças, unidades e construções (dados/catalogo.json) e o que a pessoa escolheu (nome, raça, jogo).
const JOGOS := [
	{"id": "pimpa", "nome": "Pimp My Peon", "frase": "Enfeite a tropa, derrube as garagens e seja o último de pé.", "lugares": 16},
	{"id": "castelo", "nome": "Castle Wars", "frase": "Construa em volta do castelo e mande a tropa derrubar o do outro time.", "lugares": 6},
	{"id": "elfos", "nome": "Troll and Elves", "frase": "Esconda-se, erga a base e resista, ou cace todos os Elfos.", "lugares": 12}]
## Quem representa cada raça, e onde está o rosto na miniatura (de 256 x 256).
const ROSTOS := {"anjo": ["vigia", 76, 8, 110], "humano": ["paladino", 93, 0, 94], "orc": ["bruto", 85, 38, 98], "morto": ["lich", 77, 36, 102], "elfo": ["cacadora", 90, 0, 100], "anao": ["guardiao", 72, 61, 105], "demonio": ["guarda", 88, 40, 90], "goblin": ["estilingue", 80, 28, 128], "troll": ["brigao", 77, 13, 109], "mino": ["machadeiro", 100, 5, 110], "trog": ["pm_troglodita", 60, 0, 90]}
const GUARDA := "user://preferencias.json"
## Como a sala está montada em cada jogo. Vale enquanto o jogo está aberto.
var sala := {"codigo": "", "bots": true, "dif": 1, "classe": "guerreiro", "pimpa": {"mapa": "2x2", "unificado": false, "times": false, "n": 4, "equipes": [2, 2], "meu": 0, "padrao": 2, "semBots": []}, "castelo": {"n": 1, "meu": 0}, "elfos": {"mapa": "atenas", "elfos": 6, "trolls": 1, "vel": 1, "meu": 0}}
var sem_rede := ""      # por que a sala é só deste computador
const CORES := ["#d42a1f", "#2563eb", "#12a594", "#7c3aed", "#f2c511", "#f07818", "#1f9d3a", "#ec5fa8", "#8b949e", "#6fc3ea", "#0f5c46", "#6b4423", "#b8f03a", "#ff9a8c", "#3a2a78", "#f4ecd8"]
## Mapas do Troll and Elves: chave, nome, tamanho, quantos Elfos cabem, quantos entram ao escolher.
const MAPAS := [["atenas", "Atenas", "Grande", 11, 6], ["atlantida", "Atlântida", "Grande", 11, 6], ["outono", "Outono", "Grande", 11, 6], ["vila", "Vila Sangrenta", "Grande", 11, 6], ["china", "China", "Grande", 11, 6], ["deserto", "Deserto", "Grande", 11, 6], ["jardim", "Jardim", "Grande", 11, 6], ["fantasma", "Cidade Fantasma", "Grande", 11, 6], ["desfiladeiro", "Desfiladeiro", "Grande", 11, 6], ["helheim", "Helheim", "Grande", 11, 6], ["selva", "Selva", "Grande", 11, 6], ["canion", "Cânion", "Grande", 11, 6], ["minas", "Minas", "Grande", 11, 6], ["norte", "Norte", "Grande", 11, 6], ["oasis", "Oásis", "Grande", 11, 6], ["okinawa", "Okinawa", "Grande", 11, 6], ["primavera", "Primavera", "Grande", 11, 6], ["verao", "Verão", "Grande", 11, 6], ["inverno", "Inverno", "Grande", 11, 6], ["acropole", "Acrópole", "Duelo", 1, 1], ["amazonia", "Amazônia", "Duelo", 1, 1], ["fiorde", "Fiorde", "Duelo", 1, 1], ["toquio", "Tóquio", "Duelo", 1, 1]]
## Mapas do Pimp My Peon: chave, nome e quantas bases tem.
const BASES := [["x1", "1x1", 2], ["2x2", "2x2", 4], ["3x3", "3x3", 9], ["4x4", "4x4", 16]]
## Lados do Troll and Elves (meu = 0, 1 ou 2): chave no servidor, nome, o que faz e quem aparece.
const LADOS := [["elfo", "Elfo", "Esconda-se, erga a base e derrube o Troll com as torres.", "druida"], ["troll", "Troll", "Bata nas construções, compre itens e cace todos.", "brigao"], ["sorte", "Tanto faz", "O jogo sorteia o seu lado quando a partida começa.", ""]]
var racas: Array = []
var jogos: Array = []   # a enciclopédia de cada jogo (dados/jogos.json)
var pref := {"graficos": "Equilibrado", "volume":100, "mudo":false, "video":Luz.padrao("Equilibrado"), "nome": "", "raca": "anao", "jogo": "castelo"}

## Fora do editor, os modelos vêm em pacotes ao lado do executável (dados/*.pck), baixados pelo atualizador.
func _enter_tree() -> void:
	var d := OS.get_executable_path().get_base_dir().path_join("dados")
	for f in DirAccess.get_files_at(d) if DirAccess.dir_exists_absolute(d) else PackedStringArray():
		if f.ends_with(".pck") and f != "base.pck": ProjectSettings.load_resource_pack(d.path_join(f))

func _ready() -> void:
	racas = JSON.parse_string(FileAccess.get_file_as_string("res://dados/catalogo.json"))
	for r in racas:
		for g in r.grupos:
			for i in g.itens: i.mods = [[i.id, 0]] if g.tipo == "unidades" else range(1, int(i.niveis) + 1).map(func(n): return [r.id + "_" + i.id, n])
	jogos = JSON.parse_string(FileAccess.get_file_as_string("res://dados/jogos.json"))
	if FileAccess.file_exists(GUARDA):
		var g = JSON.parse_string(FileAccess.get_file_as_string(GUARDA))
		if g is Dictionary:
			for k in ["nome","raca","jogo"]:
				if g.get(k) is String: pref[k] = g[k]
			if g.get("graficos") in Luz.PERFIS: pref.graficos = g.graficos
			pref.video = Luz.validar(pref.graficos, g.get("video"))
			if g.get("volume") is float or g.get("volume") is int: pref.volume = clampi(int(g.volume),0,100)
			if g.get("mudo") is bool: pref.mudo = g.mudo
	aplicar_som(pref.volume,pref.mudo)

func aplicar_som(volume: int, mudo: bool) -> void:
	AudioServer.set_bus_volume_db(0,linear_to_db(maxi(1,volume)/100.0))
	AudioServer.set_bus_mute(0,mudo or volume == 0)

## O que o motor precisa saber para abrir a partida, do jeito que a sala está.
func partida() -> Dictionary:
	var q: Dictionary = sala[pref.jogo]; var o := {"jogo": pref.jogo, "nome": pref.nome if pref.nome else "Peão", "raca": pref.raca, "dif": sala.dif}
	match pref.jogo:
		"pimpa":
			o.unificado = q.unificado; o.classe = sala.classe; o.n = q.n; o.mapa = q.mapa
			if q.times: o.semBots = q.semBots; o.equipes = q.equipes; o.meu = q.meu; o.n = q.equipes.reduce(func(a, b): return a + b, 0)
		"castelo": o.n = q.n; o.lado = q.meu
		"elfos": o.mapa = q.mapa; o.elfos = q.elfos; o.trolls = q.trolls; o.vel = q.vel; o.lado = q.meu if q.meu < 2 else int(randi() % (q.elfos + q.trolls) >= q.elfos)
	return o

func guardar() -> void:
	if "--tela" in OS.get_cmdline_user_args(): return   # testes não mexem no que a pessoa escolheu
	var f := FileAccess.open(GUARDA, FileAccess.WRITE)
	if f: f.store_string(JSON.stringify(pref))

func raca(id: String) -> Dictionary:
	for r in racas:
		if r.id == id: return r
	return racas[0]

## As raças da base ou os lados de um jogo.
func lados(jogo: String) -> Array:
	for j in jogos:
		if j.id == jogo: return j.racas
	return racas

## A miniatura de um visual: [modelo, nível]. "grande" é a da lista.
func mini(m: Array, grande := false) -> Texture2D:
	var n := int(m[1]); var g := "res://miniaturas/%s.webp" % m[0]
	return load(g if n == 0 or grande and n == 5 else "res://miniaturas/%s_%d.webp" % [m[0], n])

func modelo(r: String, tipo: String, id: String) -> String:
	return "res://blocos/%s.blo" % (id if tipo == "unidades" else r + "_" + id)

func miniatura(r: String, tipo: String, id: String) -> String:
	return "res://miniaturas/%s.webp" % (id if tipo == "unidades" else r + "_" + id)

func rosto(r: String) -> Texture2D:
	var a := AtlasTexture.new(); var q: Array = ROSTOS[r]; a.atlas = load("res://miniaturas/%s.webp" % q[0]); a.region = Rect2(q[1], q[2], q[3], q[3]); return a

static func romano(n: int) -> String: return ["", "I", "II", "III", "IV", "V"][n]
