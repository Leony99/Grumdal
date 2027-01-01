// Auras dos heróis (auras.gd). Cada cubo sabe o próprio meio e como se mexe:
// CUSTOM0 = meio do cubo, jeito; CUSTOM1 = sorte (0 a 1), dois números do jeito. Por herói: CUSTOM = fase, altura de quem voa
varying vec4 cor; varying float some; varying float luz;
float sorte(float n){ return fract(sin(n * 78.233 + 4.1) * 43758.5453); }
vec3 vira(vec3 v, float a){ float s = sin(a), c = cos(a); return vec3(v.x * c - v.z * s, v.y, v.x * s + v.z * c); }
void vertex(){
	vec3 c = CUSTOM0.xyz; vec3 o = VERTEX - c; vec3 n = NORMAL; int jeito = int(CUSTOM0.w + .5); float q = CUSTOM1.x; float a = CUSTOM1.y; float b = CUSTOM1.z;
	float t = TIME + INSTANCE_CUSTOM.r * 20.0; bool chao = c.y < .16; some = 1.0;
	if (jeito == 1) { c = vira(c, t * a); o = vira(o, t * a); n = vira(n, t * a); c.y += sin(t * 2.0 + q * 6.283) * b; }                          // gira em volta
	else if (jeito == 2) { float k = fract(t * b + q); c.y += k * a; o *= min(1.0, min(k, 1.0 - k) * 6.0); c.x += sin(t * 2.0 + q * 30.0) * .08; }   // sobe e some
	else if (jeito == 3) { float s = .8 + .3 * sin(t * (6.0 + 4.0 * q) + q * 40.0); float h = c.y - a; c.y = a + h * s; o.y *= s; c.x += sin(t * 7.0 + q * 50.0 + h * 4.0) * .07 * h; }   // chama
	else if (jeito == 4) { float k = floor(t * 8.0) + floor(q * 97.0); o *= step(.38, sorte(k)); c.xz += vec2(sorte(k + c.y) - .5, sorte(k + c.y * 1.7) - .5) * .2; }   // raio que pisca
	else if (jeito == 5) { float k = fract(t * b + q); float g = t * .7 + k * 3.0; c = vira(c, g) * vec3(1.0 - k * .35, 1.0, 1.0 - k * .35); o = vira(o, g * 2.0) * min(1.0, min(k, 1.0 - k) * 6.0); c.y += k * a; }   // sobe em espiral
	else if (jeito == 6) some = .7 + .3 * sin(t * 2.2 + q * 30.0);                                                                            // luz que pulsa
	else if (jeito == 7) { float k = fract(t * b + q); c.y += k * a; c.x += sin(t * 1.8 + q * 30.0) * .12; some = min(1.0, min(k, 1.0 - k) * 5.0); }   // alma: sobe inteira
	if (!chao) c.y += INSTANCE_CUSTOM.g;
	VERTEX = c + o; cor = COLOR; luz = .78 + .34 * max(n.y, 0.0) + .14 * max(n.z, 0.0);
}
