shader_type spatial;
render_mode unshaded, shadows_disabled, fog_disabled, depth_draw_never;
// A parte transparente das auras (luz, almas, fumaça, bolhas)
#include "aura.gdshaderinc"
void fragment(){ ALBEDO = cor.rgb * cor.rgb * luz; ALPHA = cor.a * some; }
