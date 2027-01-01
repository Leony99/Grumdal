shader_type spatial;
render_mode unshaded, shadows_disabled, fog_disabled, depth_draw_opaque;
// A parte cheia das auras (fogo, pedras, folhas...). A parte transparente usa o aura_clara.gdshader.
#include "aura.gdshaderinc"
void fragment(){ if (some < .02) discard; ALBEDO = cor.rgb * cor.rgb * luz; }
