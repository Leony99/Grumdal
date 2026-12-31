// O desenho dos blocos: cor pixelada (nítida, com borda suave de um pixel) e sombra de canto vêm da mesma imagem; tipo: 0 fosco, 1 metal, 2 luz, 3 cristal
global uniform sampler2D neblina : filter_linear, repeat_disable;
global uniform vec4 neblina_tam;   // largura e fundo do mapa; z: ligada
vec4 pinta(sampler2D img, vec2 uv) {
	vec2 tam = vec2(textureSize(img, 0)); vec2 f = max(fwidth(uv), vec2(1e-4)); vec2 s = floor(uv + .5); vec2 p = s + clamp((uv - s) / f, -.5, .5);
	return vec4(texture(img, p / tam).rgb, texture(img, (uv - .5) / tam).a);
}
bool do_time(vec3 c) { return c.b > c.r * 1.5 && c.b > c.g * 1.22; }
vec3 aviva(vec3 c) {
	c = mix(c / 12.92, pow((c + .055) / 1.055, vec3(2.4)), step(.04045, c));
	float lu = dot(c, vec3(.2126, .7152, .0722)); float q = step(c.g, c.r) * step(c.b, c.g) * smoothstep(.12, .3, c.g / max(c.r, .001)); c = max(mix(vec3(lu), c, mix(mix(1.32, 1.07, q), 1.02, step(max(c.r, c.b) * 1.08, c.g))), vec3(0.0)); return mix(c, c * c * 1.75, .34);
}
// o que nunca foi visto fica quase preto; o que já foi, azulado
vec3 enevoa(vec3 c, vec2 p) { if (neblina_tam.z < .5) return c; vec2 n = texture(neblina, p / neblina_tam.xy).rg; return c * mix(vec3(.05, .06, .08), mix(vec3(.4, .46, .56), vec3(1.0), n.r), n.g); }
