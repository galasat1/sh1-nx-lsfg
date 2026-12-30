# sh1_va_gon3.py (WSL) : shader gon buoc 2: doc VRAM + bang mau bang so nguyen (2 lan doc thay vi 3, khong nhan chia float); ket qua giong tung bit
import os
f = os.path.expanduser('~/sh1_moi/pc_port/PsyCross/src/render/PsyX_render.cpp'); s = open(f, encoding='utf-8').read()
if 'NTS_cu' in s: print('da va'); raise SystemExit
a = '\t\tif (du && g_PsxMixedShaderOk)\n'; assert s.count(a) == 1
s = s.replace(a, r'''		doi("vec4 NearestTextureSample(vec2 P) {",
			"int VramI(ivec2 p) { vec2 v = texelFetch(s_texture, ivec2(p.x & 1023, p.y & 511), 0).rg; return int(v.x * 255.0 + 0.5) | (int(v.y * 255.0 + 0.5) << 8); }\n"
			"vec4 NearestTextureSample(vec2 P) {\n"
			"	ivec2 uv = ivec2(floor(P + vec2(0.0004, 0.00025))); ivec2 pg = ivec2(floor(v_page_clut.xy + 0.5)); ivec2 cl = ivec2(floor(v_page_clut.zw * vec2(1024.0, 512.0) - vec2(0.256, 0.128) + 0.5));\n"
			"	int v;\n"
			"	if (v_texfmt < 0.5) v = VramI(cl + ivec2((VramI(pg + ivec2(uv.x >> 2, uv.y)) >> ((uv.x & 3) * 4)) & 15, 0));\n"
			"	else if (v_texfmt < 1.5) v = VramI(cl + ivec2((VramI(pg + ivec2(uv.x >> 1, uv.y)) >> ((uv.x & 1) * 8)) & 255, 0));\n"
			"	else v = VramI(pg + uv);\n"
			"	if (v == 0) discard;\n"
			"	return vec4(vec3(float(v & 31), float((v >> 5) & 31), float((v >> 10) & 31)) / 32.0, v >= 32768 ? 0.5 : 1.0);\n"
			"}\n"
			"vec4 NTS_cu(vec2 P) {");
		doi("fragColor = lut(vec2(1.0));", "fragColor = vec4(1.0, 1.0, 1.0, 0.5);");
		doi("ivec2 ta = ivec2(mod(floor(v_page_clut.xy + 0.5) + floor(v_texcoord.xy), 4096.0));", "ivec2 ta = (ivec2(floor(v_page_clut.xy + 0.5)) + ivec2(floor(v_texcoord.xy))) & 4095;");
''' + a); open(f, 'w', encoding='utf-8').write(s); print('va gon3 xong')
