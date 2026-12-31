shader_type spatial;
// mancha de sombra macia embaixo do modelo
render_mode unshaded, shadows_disabled, depth_draw_never, cull_disabled;
void fragment(){ float d = length(UV - vec2(.5)) * 2.0; ALBEDO = vec3(.02, .07, .03); ALPHA = clamp((1.0 - d) * 1.5, 0.0, 1.0) * .75; }
