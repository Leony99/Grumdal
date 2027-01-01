extends Node
## A ligação com o servidor de salas: cria, entra, volta sozinha quando cai e guarda o que chega da partida até a tela pedir.
signal mudou                       # a sala mudou (veja "sala")
signal comecou(inicio: Dictionary) # a partida começou, ou voltou depois de uma queda
signal erro(texto: String)         # saiu da sala, e por quê
signal recado(texto: String)
signal parou                       # alguém pôs ou tirou a pausa (veja "pausada")
const PUBLICO := "https://163-176-56-53.sslip.io"
const TENTATIVAS := 8
const GUARDA := "user://ultima_sala.json"
const ERROS := {"nao-existe": "Não achei essa sala. Confira o código.", "andamento": "Essa sala está no meio de uma partida. Tente quando ela acabar.", "cheia": "Essa sala está cheia.", "versao": "Seu jogo e o servidor estão em versões diferentes. Feche o jogo e abra pelo launcher para atualizar.", "outra-aba": "Você entrou nesta sala por outra janela.", "parada": "A sala fechou por ficar muito tempo parada.", "servidor": "O servidor foi atualizado. Abra o jogo pelo launcher e crie a sala de novo.", "defeito": "A sala teve um defeito e fechou.", "muitas": "Muitas salas criadas em pouco tempo. Espere um minuto.", "lotado": "O servidor está cheio agora. Tente daqui a pouco.", "queda": "Sem conexão com o servidor."}
var sala := {}          # o último retrato da sala; vazio quando não se está em nenhuma
var fila: Array = []    # mensagens da partida que a tela ainda não usou
var pausada := {}       # {nome} de quem pausou
var ativa := false      # há uma partida online na tela
var ligado := false
var codigo := ""
var _ws: WebSocketPeer
var _aberto := false
var _chave := ""
var _nova := false      # a chave veio do arquivo: só vale se o lugar estiver vazio
var _vez := 0
var _volta := 0.0       # segundos até a próxima tentativa
var _sinal := 0.0
var _mudo := 0.0
var _marca := ""
var _web := HTTPRequest.new()

func _ready() -> void:
	process_mode = PROCESS_MODE_ALWAYS; _web.timeout = 10; _web.body_size_limit = 4096; add_child(_web)

## O endereço é o mesmo de onde o launcher baixa o jogo. "--servidor=http://localhost:8787" serve para testar.
static func endereco() -> String:
	for a in OS.get_cmdline_user_args(): if a.begins_with("--servidor="): return a.trim_prefix("--servidor=").trim_suffix("/")
	var f := OS.get_executable_path().get_base_dir().path_join("dados/endereco.txt"); var e := FileAccess.get_file_as_string(f).strip_edges().trim_suffix("/") if FileAccess.file_exists(f) else ""
	return e if e.begins_with("https://") else PUBLICO

## Quem tem regras diferentes calcularia outra partida: o servidor compara esta marca com a dele (servidor/salas.js faz a mesma conta).
func marca() -> String:
	if _marca: return _marca
	var d := "res://motor/" if FileAccess.file_exists("res://motor/versao.txt") else ProjectSettings.globalize_path("res://").path_join("../regras/").simplify_path() + "/"; var h := HashingContext.new(); h.start(HashingContext.HASH_SHA256); h.update("selecao-v1".to_utf8_buffer())
	for n in ["castelo", "elfos", "elfos_mapas", "elfos_tabela", "equipes", "itens", "pimpa", "protocolo", "racas"]: h.update(FileAccess.get_file_as_bytes(d + n + ".js"))
	_marca = h.finish().hex_encode().left(16); return _marca

func dentro() -> bool: return not sala.is_empty()
func dono() -> bool: return dentro() and sala.lista[sala.eu].dono
func eu() -> Dictionary: return sala.lista[sala.eu]
func manda(m: Dictionary) -> void: if _aberto: _ws.send_text(JSON.stringify(m))

## Cria a sala e já entra nela. Devolve "" ou o motivo de não ter dado.
func criar(jogo: String) -> String:
	sair(); _web.cancel_request()
	if _web.request(endereco() + "/api/sala?jogo=" + jogo, [], HTTPClient.METHOD_POST) != OK: return ERROS.queda
	var r: Array = await _web.request_completed; var j = JSON.parse_string(r[3].get_string_from_utf8()) if r[0] == HTTPRequest.RESULT_SUCCESS else null
	if not j is Dictionary: return ERROS.queda
	if not j.get("codigo") is String: return ERROS.get(j.get("erro", ""), ERROS.queda)
	entrar(j.codigo); return ""

func entrar(c: String) -> void:
	sair(); codigo = c; _vez = 0; _chave = ""; _nova = false
	if not OS.get_cmdline_user_args().has("--tela") and FileAccess.file_exists(GUARDA):
		var g = JSON.parse_string(FileAccess.get_file_as_string(GUARDA)); if g is Dictionary and g.get("codigo") == c and g.get("chave") is String: _chave = g.chave; _nova = true   # fechou o jogo no meio: volta para o mesmo lugar
	_ligar()

func sair() -> void:
	if _ws: _ws.close()
	_ws = null; _aberto = false; codigo = ""; sala = {}; ligado = false; _volta = 0; largar()

func largar() -> void: ativa = false; fila.clear(); pausada = {}

func _ligar() -> void:
	_ws = WebSocketPeer.new(); _ws.inbound_buffer_size = 1 << 20; _ws.max_queued_packets = 4096; _aberto = false; _mudo = 0
	if _ws.connect_to_url(endereco().replace("http", "ws") + "/api/sala/" + codigo) != OK: _caiu()

func _caiu() -> void:
	_ws = null; _aberto = false; ligado = false; if codigo == "": return
	if _chave == "" and _vez >= 1 or _vez >= TENTATIVAS: _erro("queda"); return
	_vez += 1; _volta = minf(5.0, .4 * pow(2, _vez - 1)); mudou.emit()

func _erro(q: String) -> void: sair(); erro.emit(ERROS.get(q, "A sala fechou."))

func _process(d: float) -> void:
	if _volta > 0:
		_volta -= d
		if _volta <= 0: _volta = 0; _ligar()
	if not _ws: return
	_ws.poll(); var e := _ws.get_ready_state(); _mudo += d
	if e == WebSocketPeer.STATE_OPEN and not _aberto: _aberto = true; manda({"t": "entrar", "marca": marca(), "nome": Dados.pref.nome, "raca": Dados.pref.raca, "classe": Dados.sala.classe, "chave": _chave, "nova": _nova})
	while _ws and _ws.get_available_packet_count() > 0:
		var b := _ws.get_packet(); _mudo = 0
		if _ws.was_string_packet(): _mensagem(JSON.parse_string(b.get_string_from_utf8()))
		elif ativa: fila.append({"t": "p", "b": Marshalls.raw_to_base64(b)})
	if not _ws: return
	if e == WebSocketPeer.STATE_CLOSED and _ws.get_close_code() == 4000: _erro(_ws.get_close_reason()); return
	if e == WebSocketPeer.STATE_CLOSED or e != WebSocketPeer.STATE_OPEN and _mudo > 12: _ws.close(); _caiu(); return
	_sinal += d
	if _sinal > 15: _sinal = 0; if _aberto: _ws.send_text("p")
	if ativa and ligado and not acabou and _mudo > 7: _ws.close(); _caiu()   # na partida sempre chega algo: silêncio é queda
var acabou := false

func _mensagem(m) -> void:
	if not m is Dictionary: return
	match m.get("t"):
		"voce":
			_chave = m.chave; _nova = false; _vez = 0; ligado = true
			if not OS.get_cmdline_user_args().has("--tela"):
				var f := FileAccess.open(GUARDA, FileAccess.WRITE)
				if f: f.store_string(JSON.stringify({"codigo": codigo, "chave": _chave}))
		"sala": sala = m; mudou.emit()
		"inicio": ativa = true; acabou = false; fila.clear(); pausada = {}; comecou.emit(m)
		"q": if ativa: fila.append(m)
		"nao":
			if m.get("q") == "cheia": recado.emit("Tem gente demais na sala para esse jogo.")
			elif ativa: fila.append(m)
		"pausa":
			if ativa and bool(m.v) == pausada.is_empty(): pausada = m if m.v else {}; parou.emit()
		"erro": _erro(m.get("q", ""))
