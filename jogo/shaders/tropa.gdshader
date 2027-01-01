shader_type spatial;
// Muitos bonecos iguais de uma vez: a posição de cada peça em cada quadro vem gravada na imagem "ossos".
// Por boneco: COLOR = cor do time; CUSTOM = quadro, efeito, usa a cor do time, mexe sozinho
#include "bloco.gdshaderinc"
uniform sampler2D img : filter_linear, repeat_disable;
uniform sampler2D ossos : filter_nearest, repeat_disable;
varying flat float tipo; varying flat vec4 cor; varying flat float efeito; varying vec2 chao;
void vertex(){
	int k = int(CUSTOM0.r + .5) * 3; float qd = INSTANCE_CUSTOM.a > .5 ? fract(TIME / 5.98 + INSTANCE_CUSTOM.r) * 32.0 : INSTANCE_CUSTOM.r; int a = int(qd); float f = fract(qd); int b = min(a + 1, textureSize(ossos, 0).y - 1);
	vec4 x = mix(texelFetch(ossos, ivec2(k, a), 0), texelFetch(ossos, ivec2(k, b), 0), f); vec4 y = mix(texelFetch(ossos, ivec2(k + 1, a), 0), texelFetch(ossos, ivec2(k + 1, b), 0), f); vec4 z = mix(texelFetch(ossos, ivec2(k + 2, a), 0), texelFetch(ossos, ivec2(k + 2, b), 0), f);
	vec4 v = vec4(VERTEX, 1.0); VERTEX = vec3(dot(x, v), dot(y, v), dot(z, v)); vec3 n = NORMAL; NORMAL = normalize(vec3(dot(x.xyz, n), dot(y.xyz, n), dot(z.xyz, n)) + vec3(0.0, 1e-5, 0.0));
	tipo = UV2.x; cor = vec4(COLOR.rgb, step(.5, INSTANCE_CUSTOM.b)); efeito = INSTANCE_CUSTOM.g; chao = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}
void fragment(){
	vec4 t = pinta(img, UV); vec3 c = t.rgb; float ao = t.a;
	if (cor.a > .5 && do_time(c)) { float l = c.b; float k = min(c.r, c.g) / c.b; c = mix(cor.rgb * (.25 + l * .72) * .92, vec3(l), k * .5); }
	c = aviva(c); vec3 e = vec3(0.0); bool xadrez = mod(floor(FRAGCOORD.x) + floor(FRAGCOORD.y), 2.0) < 1.0;
	if (efeito > .5 && efeito < 1.5) e = vec3(.55, .42, .32);
	else if (efeito > 1.5 && efeito < 2.5) c = vec3(dot(c, vec3(.4)));
	else if (efeito > 2.5 && efeito < 3.5) { c = mix(c, vec3(.25, .85, .62), .4); e = c * .25; }
	else if (efeito > 3.5 && efeito < 4.5) { if (xadrez) discard; }
	else if (efeito > 4.5) { if (xadrez) discard; c = mix(c, efeito < 5.5 ? vec3(.2, .9, .25) : vec3(.95, .12, .08), .55); e = c * .4; }
	c = enevoa(c, chao); e = enevoa(e, chao); ALBEDO = c * mix(.45, 1.0, ao); AO = ao; AO_LIGHT_AFFECT = .35; ROUGHNESS = .82; SPECULAR = .35; EMISSION = e;
	if (tipo > .5 && tipo < 1.5) { METALLIC = .55; ROUGHNESS = .36; }
	if (tipo > 1.5 && tipo < 2.5) EMISSION += c * 1.9;
	if (tipo > 2.5) { EMISSION += c * (tipo > 5.5 ? .45 : tipo > 4.5 ? 1.68 : tipo > 3.5 ? 2.3 : .9); ROUGHNESS = .15; }
}
