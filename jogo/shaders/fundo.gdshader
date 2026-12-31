shader_type spatial;
// a imagem de fundo, sempre atrás de tudo, cobrindo a tela sem esticar
render_mode unshaded, cull_disabled, shadows_disabled, fog_disabled;
uniform sampler2D img : source_color, filter_linear, repeat_disable;
uniform float asp = 1.7778;
void vertex(){ POSITION = vec4(VERTEX.xy, 0.0, 1.0); }
void fragment(){
	vec2 t = vec2(textureSize(img, 0)); float a = asp / (t.x / t.y); vec2 u = SCREEN_UV - .5; u *= a > 1.0 ? vec2(1.0, 1.0 / a) : vec2(a, 1.0);
	vec3 c = texture(img, u + .5).rgb; ALBEDO = c * 1.12;
}
