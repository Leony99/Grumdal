shader_type particles;
// Cubinhos: tudo vem de quem pede. CUSTOM = tamanho, peso, quanto dura, idade
void start() { CUSTOM.w = 0.0; }
void process() { CUSTOM.w += DELTA; VELOCITY.y -= CUSTOM.y * DELTA; float k = CUSTOM.w / max(CUSTOM.z, .01); if (k >= 1.0) ACTIVE = false; float s = CUSTOM.x * (1.0 - k * k); vec3 p = TRANSFORM[3].xyz; if (p.y < .05 && CUSTOM.y > 1.0) { VELOCITY *= .8; } TRANSFORM[0].xyz = vec3(s, 0.0, 0.0); TRANSFORM[1].xyz = vec3(0.0, s, 0.0); TRANSFORM[2].xyz = vec3(0.0, 0.0, s); }
