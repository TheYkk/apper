shader_type spatial;
// Layered "smart material" for the bridges. Every layer is driven by masks baked from the model itself:
//   UV2.x   ambient occlusion      UV2.y  rain-leak mask (surface sits below a ledge)
//   CUSTOM0 distance to the real face edges in metres (x of y, z of w)      COLOR  tone per block
render_mode diffuse_burley, specular_schlick_ggx;

group_uniforms base;
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D normal_tex : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D orm_tex : filter_linear_mipmap_anisotropic, repeat_enable;
uniform vec3 tint : source_color = vec3(1.0);
uniform float normal_strength = 1.0;
uniform float roughness_scale = 1.0;
uniform float macro_variation = 0.16;
uniform float tile_break = 0.0;       // 1: shift the tile sideways in large noisy regions to hide repetition
group_uniforms masks;
uniform sampler2D grunge_tex : filter_linear_mipmap_anisotropic, repeat_enable; // R clouds, G vertical runs, B spots
group_uniforms edge_wear;
uniform float edge_width = 0.05;      // metres
uniform float edge_amount = 0.6;
uniform vec3 edge_color : source_color = vec3(0.6);
uniform float edge_is_rust = 0.0;     // 1: chipped paint shows rust, 0: worn lighter edge
group_uniforms rust;
uniform sampler2D rust_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform float rust_amount = 0.0;      // rust growing out of corners and joints
group_uniforms leaks;
uniform float leak_amount = 0.6;
uniform vec3 leak_color : source_color = vec3(0.12, 0.10, 0.08);
group_uniforms dirt;
uniform float dirt_amount = 0.6;
uniform vec3 dirt_color : source_color = vec3(0.13, 0.115, 0.095);
uniform float dust_on_top = 0.25;
group_uniforms growth;
uniform float lichen_amount = 0.0;
uniform vec3 lichen_color : source_color = vec3(0.42, 0.42, 0.26);
uniform float tide_top = -1000.0;     // metres above the origin; -1000 turns the waterline off
uniform vec3 algae_color : source_color = vec3(0.07, 0.085, 0.035);
group_uniforms paint;
uniform float repaint_patches = 0.0;

varying vec3 mp;
varying vec3 mn;
varying vec4 ed;

void vertex() { mp = VERTEX; mn = NORMAL; ed = CUSTOM0; }

float sharp(float v, float t, float s) { return smoothstep(t - s, t + s, v); }
float hash(vec2 p) { return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5); }

void fragment() {
	vec3 n = normalize(mn);
	float wall = 1.0 - smoothstep(0.55, 0.85, abs(n.y));
	vec3 h = wall > 0.0 ? normalize(cross(vec3(0.0, 1.0, 0.0), n) + vec3(1e-5)) : vec3(1.0, 0.0, 0.0);
	vec2 w = wall > 0.0 ? vec2(dot(mp, h), mp.y) : mp.xz;      // metres on the surface, y is always "up" on walls
	vec3 g1 = texture(grunge_tex, w / 6.3).rgb;
	vec3 g2 = texture(grunge_tex, w / 29.0 + 0.31).rgb;
	vec3 g3 = texture(grunge_tex, w / 131.0 + 0.77).rgb;
	float run = texture(grunge_tex, vec2(w.x / 7.0, w.y / 46.0)).g * 0.65 + texture(grunge_tex, vec2(w.x / 2.3, w.y / 21.0)).g * 0.35;
	float ao = UV2.x;
	float leak = UV2.y;

	// base coat
	vec2 uv = UV + vec2(0.43, 0.0) * tile_break * step(0.5, g2.r) + vec2(0.29, 0.0) * tile_break * step(0.5, g3.r);
	vec2 dx = dFdx(UV); vec2 dy = dFdy(UV);
	vec3 a = textureGrad(albedo_tex, uv, dx, dy).rgb * tint * COLOR.rgb;
	vec3 orm = textureGrad(orm_tex, uv, dx, dy).rgb;
	float rough = orm.g * roughness_scale;
	a *= 1.0 + macro_variation * ((g2.r - 0.5) * 1.3 + (g3.r - 0.5) * 1.7);
	if (repaint_patches > 0.0) {      // touch-up paint: big rectangles in a slightly different batch and gloss
		vec2 c = floor(w / vec2(5.2, 3.4) + vec2(hash(vec2(floor(w.y / 3.4), 3.0)), 0.0));
		float p = step(0.80, hash(c)) * (hash(c + 7.0) - 0.45) * repaint_patches;
		a *= 1.0 + p; rough = clamp(rough - p * 0.6, 0.05, 1.0);
	}

	// dirt collecting where the model is occluded
	float d = clamp((1.0 - ao) * 1.5 - 0.12, 0.0, 1.0) * dirt_amount;
	d *= 0.45 + 1.1 * g1.r;
	d = clamp(d, 0.0, 0.92);
	a = mix(a, dirt_color * (0.7 + 0.6 * g1.r), d);
	rough = mix(rough, 0.92, d);

	// rain runs below ledges, strongest right under them
	float l = sharp(run + 0.30 * leak, 0.72, 0.13) * clamp(leak * 1.5, 0.0, 1.0) * wall * leak_amount;
	l += sharp(run, 0.70, 0.10) * 0.22 * leak_amount * wall;
	l = clamp(l, 0.0, 0.88);
	a = mix(a, leak_color * (0.6 + 0.8 * g1.r), l);
	rough = mix(rough, 0.8, l * 0.7);

	// pale dust and bird lime on upward faces
	float top = smoothstep(0.75, 0.98, n.y) * dust_on_top * (0.35 + 0.9 * g1.r);
	a = mix(a, vec3(0.36, 0.34, 0.30), top); rough = mix(rough, 0.95, top);

	// edge wear, exact to the centimetre because it uses the distance to the face edge
	float e = min(min(ed.x, ed.y - ed.x), min(ed.z, ed.w - ed.z));
	float px = max(fwidth(e), 1e-4);
	float width = edge_width * (0.25 + 1.9 * smoothstep(0.35, 0.85, g1.r) + 1.2 * g1.b);
	width = min(width, 0.10 * min(ed.y, ed.w));      // ed.y / ed.w = face size; thin rails must not turn into solid rust
	float em = (1.0 - smoothstep(width - px * 0.7, width + px * 0.7, e)) * min(1.0, width / px * 1.4);
	em *= edge_amount * smoothstep(0.25, 0.6, ao) * smoothstep(0.30, 0.55, g1.r * 0.6 + g2.r * 0.5);

	// rust: chipped edges, joints and random blisters with a stained halo around them
	float rs = (1.0 - ao) * 0.55 + g1.b * 0.34 + (g1.r - 0.5) * 0.65 + (g2.r - 0.5) * 0.55 + leak * 0.10;
	float rm = sharp(rs, 0.98 - 1.15 * rust_amount, 0.035) * step(0.001, rust_amount);
	float halo = sharp(rs, 0.90 - 1.15 * rust_amount, 0.12) * step(0.001, rust_amount);
	rm = max(rm, em * edge_is_rust);
	float shade = smoothstep(0.0, 0.5, rm);
	vec3 rust = texture(rust_tex, w / 2.1).rgb * (0.55 + 0.9 * g1.g);
	a = mix(a, a * vec3(0.72, 0.50, 0.36), clamp(halo - rm, 0.0, 1.0) * 0.6);
	a = mix(a, rust, shade); rough = mix(rough, 0.93, shade);
	a = mix(a, edge_color * (0.8 + 0.4 * g1.r), em * (1.0 - edge_is_rust) * 0.75);

	// lichen on stone, then the waterline
	float li = sharp(g1.b * 0.7 + g2.r * 0.5 + max(n.y, 0.0) * 0.25, 1.04 - 0.55 * lichen_amount, 0.05) * step(0.001, lichen_amount);
	a = mix(a, lichen_color * (0.6 + 0.8 * g1.g), li * 0.75); rough = mix(rough, 0.97, li);
	float ty = mp.y - tide_top + (run - 0.5) * 1.6;
	float wet = 1.0 - smoothstep(-0.5, 0.35, ty);
	float salt = smoothstep(-0.4, 0.2, ty) * (1.0 - smoothstep(0.2, 1.7, ty));
	a = mix(a, vec3(0.50, 0.49, 0.44), salt * 0.35 * g1.r);
	a = mix(a, algae_color * (0.5 + 1.1 * g1.r), wet * 0.88);
	rough = mix(rough, 0.35, wet * 0.8);

	ALBEDO = a;
	ROUGHNESS = clamp(rough, 0.05, 1.0);
	METALLIC = 0.0;
	SPECULAR = 0.45;
	NORMAL_MAP = textureGrad(normal_tex, uv, dx, dy).rgb;
	NORMAL_MAP_DEPTH = normal_strength * (1.0 - 0.5 * d);
	AO = orm.r * mix(1.0, ao, 0.75);
	AO_LIGHT_AFFECT = 0.35;
}
