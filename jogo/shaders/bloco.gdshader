shader_type spatial;
#include "bloco.gdshaderinc"
uniform sampler2D img : filter_linear, repeat_disable;
instance uniform vec3 time : source_color = vec3(-1.0);
uniform bool cenario_fixo = false;
varying vec2 ponto;
varying flat float tipo;
void vertex(){ tipo = UV2.x; ponto = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz; }
void fragment(){
	vec4 t = pinta(img, UV); vec3 c = t.rgb; float ao = t.a;
	if (time.r >= 0.0 && do_time(c)) { float l = c.b; float k = min(c.r, c.g) / c.b; c = mix(vec3(l * .92, l * .10, l * .07), vec3(l), k * .55); }
	c = aviva(c);
	if (cenario_fixo) c = enevoa(c, ponto);
	ALBEDO = c * mix(.45, 1.0, ao); AO = ao; AO_LIGHT_AFFECT = .35; ROUGHNESS = .82; SPECULAR = .35;
	if (tipo > .5 && tipo < 1.5) { METALLIC = .55; ROUGHNESS = .36; }
	if (tipo > 1.5 && tipo < 2.5) EMISSION = c * 1.9;
	if (tipo > 2.5) { EMISSION = c * (tipo > 5.5 ? .45 : tipo > 4.5 ? 1.68 : tipo > 3.5 ? 2.3 : .9); ROUGHNESS = .15; }
}
