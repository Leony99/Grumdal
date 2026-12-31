shader_type spatial;
// Chão em pixels: "tipos" diz o que há em cada quadro e "tons" traz quatro tons por tipo; a última linha é o barranco
#include "bloco.gdshaderinc"
uniform sampler2D tipos : filter_nearest, repeat_disable; uniform sampler2D tons : filter_nearest, repeat_disable; uniform vec4 area; uniform float grade = 0.0; uniform sampler2D livres : filter_nearest, repeat_disable; uniform vec2 livre0; uniform vec4 alvo; uniform float quadro = 1.6; uniform vec3 cor_alvo : source_color = vec3(.3, 1., .3);
varying vec3 w; varying vec3 nw;
float acaso(vec2 p) { return fract(sin(dot(mod(p, 977.0), vec2(127.1, 311.7))) * 43758.5453); }
int lugar(vec2 p) { return int(texture(tipos, (p - area.xy) / area.zw).r * 255.0 + .5); }
vec3 linear(vec3 c) { return mix(c / 12.92, pow((c + .055) / 1.055, vec3(2.4)), step(.04045, c)); }
// distância até a rachadura mais perto (borda entre células irregulares)
float racha(vec2 p) { vec2 b = floor(p); float a = 9.0, c = 9.0; for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { vec2 k = b + vec2(float(i), float(j)); float d = distance(p, k + vec2(acaso(k), acaso(k + 17.0))); if (d < a) { c = a; a = d; } else c = min(c, d); } return c - a; }
float nuvem(vec2 p) { vec2 b = floor(p), f = smoothstep(0.0, 1.0, fract(p)); return mix(mix(acaso(b), acaso(b + vec2(1.0, 0.0)), f.x), mix(acaso(b + vec2(0.0, 1.0)), acaso(b + vec2(1.0, 1.0)), f.x), f.y); }
// pedrinhas chatas espalhadas, em grupos
float pedras(vec2 p) { vec2 b = floor(p); float v = 0.0; for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { vec2 k = b + vec2(float(i), float(j)); if (acaso(k + 5.0) > smoothstep(.45, .75, nuvem(k / 4.0 + 3.0)) * .9) continue; vec2 m = p - k - .3 - .4 * vec2(acaso(k), acaso(k + 17.0)); float r = .2 + acaso(k + 9.0) * .16; m.y *= 1.3; if (length(m) < r) v = max(v, length(m + vec2(.05, .07)) < r * .8 ? .55 : .9); } return v; }
// o desenho do chão da base: 1 calçamento, 2 lajes, 3 rachaduras, 4 tábuas, 5 labirinto, 6 manchas, 7 pedrinhas. Devolve quanto da cor do desenho entra
float desenho(int d, vec2 p) {
	if (d == 1) { float l = floor(p.y / .75); vec2 f = fract(vec2(p.x / 1.25 + mod(l, 2.0) * .5, p.y / .75)); return f.x < .11 || f.y < .18 ? .75 : 0.0; }
	if (d == 2) { vec2 f = fract(p / 2.0), k = floor(p / 2.0); if (f.x < .07 || f.y < .07) return .85; vec2 m = abs(f - .53); return acaso(k) > .72 && max(m.x, m.y) < .25 && max(m.x, m.y) > .17 ? .5 : 0.0; }
	if (d == 3) return racha(p / 2.6) < .055 ? .85 : 0.0;
	if (d == 4) { float l = floor(p.y / .7); return fract(p.y / .7) < .18 || fract(p.x / 3.4 + acaso(vec2(l, 3.0))) < .04 ? .75 : 0.0; }
	if (d == 5) { vec2 k = floor(p / 1.6), f = fract(p / 1.6); return (acaso(k) > .5 ? f.x : f.y) < .16 ? .7 : 0.0; }
	if (d == 6) { float n = nuvem(p / 4.2) * .65 + nuvem(p / 1.5 + 40.0) * .35; return smoothstep(.5, .54, n) * .3 + smoothstep(.62, .66, n) * .3; }
	if (d == 7) return pedras(p / 1.25);
	return 0.0;
}
void vertex(){ w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; nw = NORMAL; }
void fragment(){
	vec2 q = floor(w.xz * 8.0); vec2 p = (q + .5) / 8.0; float longe = smoothstep(.9, 2.6, max(fwidth(w.x), fwidth(w.z)) * 8.0); int t = lugar(p);
	float r = mix(acaso(q), .5, longe); float g = acaso(floor(w.xz * 1.6) + 31.0); int ult = textureSize(tons, 0).y - 1; float ingreme = 1.0 - normalize(nw).y; if (ingreme > .12 + acaso(q + 7.0) * .1) t = ult;
	vec3 c = linear(texelFetch(tons, ivec2(int(clamp(r * 2.3 + g * 1.7, 0.0, 3.0)), t), 0).rgb);
	int ds = int(texelFetch(tons, ivec2(5, t), 0).r * 255.0 + .5); if (ds > 0) { vec2 mk = p / 5.0, mf = smoothstep(0.0, 1.0, fract(mk)), mb = floor(mk); float gasto = mix(mix(acaso(mb), acaso(mb + vec2(1.0, 0.0)), mf.x), mix(acaso(mb + vec2(0.0, 1.0)), acaso(mb + vec2(1.0, 1.0)), mf.x), mf.y); float des = desenho(ds, p) * (ds == 3 || ds > 5 ? 1.0 : smoothstep(.3, .5, gasto + acaso(floor(p * 2.0)) * .2 - .1)); c *= .9 + gasto * .2; c = mix(c, linear(texelFetch(tons, ivec2(4, t), 0).rgb), des * (1.0 - longe * .45)); }
	if (t != ult) { if (lugar(p + vec2(0.0, -.13)) != t || lugar(p + vec2(.13, 0.0)) != t) c *= .72; else if (lugar(p + vec2(0.0, .26)) != t) c *= 1.12; }
	if (grade > .5) { vec2 k = floor(w.xz / quadro); vec2 d = fract(w.xz / quadro); float b = step(min(min(d.x, d.y), min(1.0 - d.x, 1.0 - d.y)), .045); vec2 s = vec2(textureSize(livres, 0)); vec2 kl = k - livre0; float l = kl.x < 0.0 || kl.y < 0.0 || kl.x >= s.x || kl.y >= s.y ? 0.0 : texture(livres, (kl + .5) / s).r;
		bool dentro = k.x >= alvo.x && k.y >= alvo.y && k.x < alvo.z && k.y < alvo.w; if (l > .75) c = mix(c, vec3(.95, .9, .6), b * .5 + .03); else if (l > .25) c = mix(c, vec3(.85, .2, .1), b * .4 + .2); if (dentro) c = mix(c, cor_alvo, .5); }
	ALBEDO = enevoa(c, w.xz); ROUGHNESS = 1.0; SPECULAR = .05;
}
