shader_type spatial;
render_mode unshaded, cull_disabled, depth_test_disabled, shadows_disabled, fog_disabled;
// Barra de vida em pé, de frente para a câmera. CUSTOM = quanto resta, largura, de quem é
varying flat vec4 d; const float A = .2;
void vertex(){ d = INSTANCE_CUSTOM; vec3 o = MODEL_MATRIX[3].xyz; o += INV_VIEW_MATRIX[0].xyz * VERTEX.x * (d.g + .1) + INV_VIEW_MATRIX[1].xyz * VERTEX.y * (A + .1); POSITION = PROJECTION_MATRIX * (VIEW_MATRIX * vec4(o, 1.0)); }
void fragment(){
	vec2 t = vec2(d.g + .1, A + .1); vec2 p = UV * t; vec3 c = vec3(.02, .015, .01);
	if (p.x > .05 && p.x < t.x - .05 && p.y > .05 && p.y < t.y - .05) { float k = (p.x - .05) / d.g; vec3 v = d.b < .5 ? vec3(.16, .78, .12) : d.b < 1.5 ? vec3(.86, .07, .04) : d.b < 2.5 ? vec3(1.0, .62, .06) : vec3(.12, .5, .95); c = k < d.r ? v * (p.y < A * .55 ? 1.25 : .8) : vec3(.09, .06, .05); }
	ALBEDO = c;
}
