# sh1_va_gon.py (WSL) : shader gon cho duong "mixed": thay uniform cua hieu ung dang tat bang hang so (trinh dich cat bo + bot varying), dither bang phep bit. Hinh ra y het.
import os, shutil, re
f = os.path.expanduser('~/sh1_moi/pc_port/PsyCross/src/render/PsyX_render.cpp'); s = open(f, encoding='utf-8').read()
if 'g_gte_shader_gon' in s: print('da va'); raise SystemExit
shutil.copy(f, f + '.bak-20261225c')
def thay(a, b, n=1):
    global s; assert s.count(a) == n, (a[:60], s.count(a)); s = s.replace(a, b)
thay('GTEShader g_gte_shader_mix;\n', 'GTEShader g_gte_shader_mix;\nGTEShader g_gte_shader_gon; int g_PsxGonOk = 0; /* Me 25/12: ban gon cua mix, dung khi moi hieu ung them deu tat */\n')
a = '\tPc_ModernShader_Initialise(gte_shader_4, gte_shader_8, gte_shader_16, gte_shader_32_rgba);\n'
thay(a, r'''	{
		/* shader gon: thay chuoi ngay luc chay de khong lech voi ban goc */
		std::string g = gte_shader_mix; bool du = true;
		auto doi = [&](const char* a, const char* b) { size_t i = g.find(a); if (i == std::string::npos) { du = false; eprinterr("shader gon: khong thay %s\n", a); return; }
			while (i != std::string::npos) { g.replace(i, strlen(a), b); i = g.find(a, i + strlen(b)); } };
		doi("uniform int u_ppOn;", "const int u_ppOn = 0;"); doi("uniform int u_ppHeroOn;", "const int u_ppHeroOn = 0;");
		doi("uniform int u_flashlightOn;", "const int u_flashlightOn = 0;"); doi("uniform int u_shadowOn;", "const int u_shadowOn = 0;");
		doi("uniform int u_voidProbe;", "const int u_voidProbe = 0;"); doi("uniform int bilinearFilter;", "const int bilinearFilter = 0;");
		doi("uniform float u_anisoTaps;", "const float u_anisoTaps = 1.0;"); doi("uniform int u_pgxpEnabled;", "const int u_pgxpEnabled = 0;");
		doi("uniform int u_farMode;", "const int u_farMode = 0;");
		doi("return array[idx];", "return (idx == 0) ? array.x : array.y;");
		/* bang dither 4x4 dong goi thanh nibble (gia tri + 4): khoi tra mang tam trong bo nho cuc bo cua GPU */
		doi("ivec2 dc = ivec2(fract(gl_FragCoord.xy / 8.0) * 4.0);", "ivec2 dc = (ivec2(gl_FragCoord.xy) >> 1) & 3; float dv = float((((dc.x < 2) ? 0x37265140 : 0x26374051) >> ((dc.x & 1) * 16 + dc.y * 4)) & 15) - 4.0;");
		doi("dither[dc.x][dc.y] * dStrength", "dv / 255.0 * dStrength");
		{ size_t i = g.find("mat4 dither = mat4("), j = i == std::string::npos ? i : g.find("/ 255.0;", i); if (j != std::string::npos) g.erase(i, j + 8 - i); else du = false; }
		if (du && g_PsxMixedShaderOk && !g_grIsGLES)
		{
			GLint ok = GL_FALSE; GR_CompilePSXShader(&g_gte_shader_gon, g.c_str());
			glGetProgramiv(g_gte_shader_gon.shader, GL_LINK_STATUS, &ok); g_PsxGonOk = ok == GL_TRUE;
		}
		eprintf("shader gon: %d (du %d)\n", g_PsxGonOk, (int)du);
	}
''' + a)
thay('\tGR_SetTextureShader(texture, TF_16_BIT, &g_gte_shader_mix);\n', '''	const bool gon = g_PsxGonOk && !g_PsxUsePgxp && !g_PsyX_UsePerPixelFlashlight && !g_PsyX_PpLitActive && s_ppHeroTat() && g_cfg_textureFilter == 0 && !g_cfg_menuFilter && g_PsxVoidProbeArmed != 2;
	GR_SetTextureShader(texture, TF_16_BIT, gon ? &g_gte_shader_gon : &g_gte_shader_mix);
''')
if '#include <string>' not in s: s = '#include <string>\n' + s
open(f, 'w', encoding='utf-8').write(s); print('va gon xong')
os.system("cd ~/sh1_moi/pc_port/PsyCross/src/render; grep -n 'b.heroOn\\|b\\.hero\\|heroOn' PsyX_render.cpp | head; grep -n 'extern int g_PsxMixedShaderOk' PsyX_render.cpp; grep -n 'g_cfg_menuFilter;\\|g_PsxVoidProbeArmed\\b.*;\\|g_PsyX_PpLitActive\\b.*;' PsyX_render.cpp | head; sed -n '/^static void GR_PpLitUniforms/,/^}/p' PsyX_render.cpp | tail -45")
