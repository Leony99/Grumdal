shader_type spatial;
render_mode unshaded, depth_draw_never, shadows_disabled, blend_mix, fog_disabled;
// Marcas no chão. COLOR = cor; CUSTOM = miolo do anel (0: disco cheio), força, quadrado
varying flat vec4 d; varying flat vec3 cor;
void vertex(){ d = INSTANCE_CUSTOM; cor = COLOR.rgb; }
void fragment(){ vec2 p = UV * 2.0 - 1.0; float r = d.b > .5 ? max(abs(p.x), abs(p.y)) : length(p); if (r > 1.0 || r < d.r) discard; ALBEDO = cor * cor; ALPHA = d.g; }
