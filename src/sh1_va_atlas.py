# sh1_va_atlas.py : SH1 moi - gop cac texture rieng (resident_textures, co goc PSX) vao 1 tam 4096x4096 de khong phai tach lenh ve (Me 25/12/2026)
#  Chay SAU sh1_va_ve.py. Hinh giu nguyen tung diem anh: chi nhan texture dung co goc, lay mau gan nhat. Het cho / khac dieu kien -> duong cu.
#  Tat de so sanh: tao /config/lay_mau/khong_atlas.txt
import os, shutil
C = os.path.expanduser('~/sh1_moi/pc_port/'); P = C + 'PsyCross/src/'; R = P + 'render/PsyX_render.cpp'; G = P + 'gpu/PsyX_GPU.cpp'; H = C + 'src/hires_override.c'
def doc(f): return open(f, encoding='utf-8').read()
def ghi(f, s):
    if not os.path.exists(f + '.bak-20261225b'): shutil.copy(f, f + '.bak-20261225b')
    open(f, 'w', encoding='utf-8').write(s)
def thay(s, a, b, n=1): assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
s = doc(R)
if 's_atlas' not in s:
    # shader dinh: page/32 = 5 -> clut mang goc o trong tam lon (don vi 16 diem)
    s = thay(s, '\t"\t\tv_page_clut.zw += c_UVFudge;\\n"\\\n', '\t"\t\tv_page_clut.zw += c_UVFudge;\\n"\\\n\t"\t\tif (v_texfmt > 4.5) { float ac = a_position.w < 0.0 ? a_position.w + 65536.0 : a_position.w; v_page_clut.xy = vec2(mod(ac, 256.0), floor(ac / 256.0)) * 16.0; }\\n"\\\n')
    s = thay(s, '"\tint u_untextured;\\n" GPU_LIT_UNIFORMS_COMMON)', '"\tint u_untextured;\\n\tuniform sampler2D s_atlas;\\n" GPU_LIT_UNIFORMS_COMMON)')
    s = thay(s, '\t"\t\tu_untextured = (v_texfmt > 3.5) ? 1 : 0;\\n"\\\n\t"\t\tif (u_untextured > 0)\\n"\\\n', '''\t"\t\tu_untextured = (v_texfmt > 3.5 && v_texfmt < 4.5) ? 1 : 0;\\n"\\
	"		if (v_texfmt > 4.5) {\\n"\\
	"			ivec2 ta = ivec2(mod(floor(v_page_clut.xy + 0.5) + floor(v_texcoord.xy), 4096.0));\\n"\\
	"			fragColor = texelFetch(s_atlas, ta, 0);\\n"\\
	"			if (fragColor.a < 0.5) discard;\\n"\\
	"			fragColor.a *= v_color.a;\\n"\\
	"		} else if (u_untextured > 0)\\n"\\
''')
    s = thay(s, 'if (u_fogToBlack > 0) fragColor.a = (fragColor.a < 0.75) ? 1.0 : 0.0;', 'if (u_fogToBlack > 0) fragColor.a = (v_texfmt > 4.5) ? 1.0 : ((fragColor.a < 0.75) ? 1.0 : 0.0);')
    s = thay(s, '\t\t\tglUniform1i(sloc, 1);\n\t\t\tglUseProgram(prevProg);\n\t\t}\n', '\t\t\tglUniform1i(sloc, 1);\n\t\t\tglUseProgram(prevProg);\n\t\t}\n\t\tsloc = glGetUniformLocation(sh->shader, "s_atlas");\n\t\tif (sloc != -1)\n\t\t{\n\t\t\tglUseProgram(sh->shader);\n\t\t\tglUniform1i(sloc, 7);\n\t\t\tglUseProgram(prevProg);\n\t\t}\n')
    s = thay(s, 'void GR_UpdateVertexBuffer(const GrVertex* vertices, int num_vertices)\n{', '''/* ---- Me 25/12: tam texture chung. 16x16 o 256x256, thay o lau khong dung nhat. ---- */
static GLuint s_atlasTex = 0; static int s_atlasTt = 0; static unsigned s_atlasKhung = 1;
static struct { GLuint tex; unsigned dung; bool moi; } s_atlasO[256];
static short s_atlasTheoTex[65536]; /* ten texture GL -> o + 1 */
extern "C" { unsigned g_atlasChep = 0, g_atlasHet = 0; }
extern "C" void PsyX_AtlasKhung(void) { s_atlasKhung++; }
extern "C" void PsyX_AtlasQuen(unsigned tex) /* noi dung doi hoac bi xoa */
{
	if (tex && tex < 65536 && s_atlasTheoTex[tex]) s_atlasO[s_atlasTheoTex[tex] - 1].moi = false;
}
extern "C" int PsyX_AtlasO(unsigned tex, int w, int h) /* tra ve so o, -1 = dung duong cu */
{
	if (s_atlasTt < 0 || !tex || tex >= 65536 || w <= 0 || h <= 0 || w > 256 || h > 256) return -1;
	if (s_atlasTt == 0)
	{
		s_atlasTt = -1;
#ifdef __SWITCH__
		if (FILE* f = fopen("sdmc:/config/lay_mau/khong_atlas.txt", "r")) { fclose(f); return -1; }
#endif
		if (!g_PsxMixedShaderOk || !glCopyImageSubData) return -1;
		GLint cu = 0; glGetIntegerv(GL_TEXTURE_BINDING_2D, &cu); while (glGetError() != GL_NO_ERROR) {}
		glGenTextures(1, &s_atlasTex); glBindTexture(GL_TEXTURE_2D, s_atlasTex);
		glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, 4096, 4096, 0, GL_RGBA, GL_UNSIGNED_BYTE, NULL);
		glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
		glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAX_LEVEL, 0);
		const bool tot = glGetError() == GL_NO_ERROR; glBindTexture(GL_TEXTURE_2D, (GLuint)cu);
		if (!tot) return -1;
		s_atlasTt = 1;
	}
	int o = s_atlasTheoTex[tex] - 1;
	if (o < 0)
	{
		unsigned lau = 0; int chon = -1;
		for (int i = 0; i < 256; i++)
		{
			if (!s_atlasO[i].tex) { chon = i; break; }
			const unsigned tuoi = s_atlasKhung - s_atlasO[i].dung;
			if (tuoi > 3 && tuoi > lau) { lau = tuoi; chon = i; }
		}
		if (chon < 0) { g_atlasHet++; return -1; }
		if (s_atlasO[chon].tex) s_atlasTheoTex[s_atlasO[chon].tex] = 0;
		o = chon; s_atlasO[o].tex = tex; s_atlasO[o].moi = false; s_atlasTheoTex[tex] = (short)(o + 1);
	}
	if (!s_atlasO[o].moi)
	{
		glCopyImageSubData(tex, GL_TEXTURE_2D, 0, 0, 0, 0, s_atlasTex, GL_TEXTURE_2D, 0, (o & 15) * 256, (o >> 4) * 256, 0, w, h, 1);
		if (glGetError() != GL_NO_ERROR) { s_atlasTheoTex[tex] = 0; s_atlasO[o].tex = 0; return -1; }
		s_atlasO[o].moi = true; g_atlasChep++;
	}
	s_atlasO[o].dung = s_atlasKhung;
	return o;
}
static void GR_AtlasBind()
{
	if (s_atlasTt != 1) return;
	glActiveTexture(GL_TEXTURE7); glBindTexture(GL_TEXTURE_2D, s_atlasTex); glActiveTexture(GL_TEXTURE0);
}

void GR_UpdateVertexBuffer(const GrVertex* vertices, int num_vertices)
{
	GR_AtlasBind();''')
    if 'g_PsxMixedShaderOk' in s and 'extern int g_PsxMixedShaderOk;\n/* Me' not in s:
        s = s.replace('/* ---- Me 25/12: tam texture chung.', 'extern int g_PsxMixedShaderOk;\\n/* ---- Me 25/12: tam texture chung.', 1)
    ghi(R, s); print('render xong')
s = doc(G)
if 's_curAtlas' not in s:
    s = thay(s, 'static inline void ApplyHiresOverride(int tpage, int clut)\n{', '''/* Me 25/12: goc (don vi 16 diem) cua texture dang dung trong tam chung, -1 = khong */
static int s_curAtlas = -1, s_atlasTatTam = 0;
extern "C" int PsyX_AtlasO(unsigned tex, int w, int h);
extern "C" void PsyX_AtlasKhung(void);
extern "C" { extern int g_PsxMixedShader, g_PsxMixedShaderOk; extern unsigned g_atlasChep, g_atlasHet; }
extern int g_cfg_bilinearFiltering;
static inline void ApplyHiresOverrideGoc(int tpage, int clut);
static inline void ApplyHiresOverride(int tpage, int clut)
{
	s_curAtlas = -1;
	ApplyHiresOverrideGoc(tpage, clut);
	if (!overrideTexture || s_atlasTatTam || !g_PsxMixedShader || !g_PsxMixedShaderOk || g_cfg_bilinearFiltering || overrideNormalTexture ||
	    ((tpage >> 7) & 3) == 3 || overrideTextureHiresW != overrideTextureWidth || overrideTextureHiresH != overrideTextureHeight ||
	    ((overrideTextureOffsetX | overrideTextureOffsetY) & 15))
		return;
	const int o = PsyX_AtlasO(overrideTexture, overrideTextureWidth, overrideTextureHeight);
	if (o < 0) return;
	s_curAtlas = ((((o & 15) * 256 + overrideTextureOffsetX) & 4095) >> 4) | (((((o >> 4) * 256 + overrideTextureOffsetY) & 4095) >> 4) << 8);
	overrideTexture = 0; overrideTextureWidth = overrideTextureHeight = 0; overrideTextureOffsetX = overrideTextureOffsetY = 0;
	overrideTextureHiresW = overrideTextureHiresH = 0;
}
static inline void ApplyHiresOverrideGoc(int tpage, int clut)
{''')
    s = thay(s, '\tshort pageCoord = TexcoordPage(page);\n', '\tshort pageCoord = TexcoordPage(page);\n\tif (s_curAtlas >= 0) { pageCoord = 160; clut = (short)s_curAtlas; }\n', 3)
    s = thay(s, '\tApplyHiresOverride(q->tpage, q->clut);\n', '\ts_atlasTatTam = 1; ApplyHiresOverride(q->tpage, q->clut); s_atlasTatTam = 0;\n')
    s = thay(s, '\t\t\tApplyHiresOverride(tpage, clut);\n\t\t\tm->special', '\t\t\ts_atlasTatTam = 1; ApplyHiresOverride(tpage, clut); s_atlasTatTam = 0;\n\t\t\tm->special')
    s = thay(s, '\ts_curPrimR0         = polyTag->pad0; /* r0 in every prim struct */\n', '\ts_curPrimR0         = polyTag->pad0; /* r0 in every prim struct */\n\ts_curAtlas          = -1;\n')
    s = thay(s, 'extern "C" void PsyX_DemKhung(void)\n{\n\tstatic unsigned khung = 0; khung++;\n', 'extern "C" void PsyX_DemKhung(void)\n{\n\tstatic unsigned khung = 0; khung++; PsyX_AtlasKhung();\n')
    s = thay(s, 'khac %.0f | mixok %d\\n"', 'khac %.0f | mixok %d | tam chung: chep %u het cho %u\\n"'); s = thay(s, 's_dem.ld[10] * k, g_PsxMixedShaderOk);', 's_dem.ld[10] * k, g_PsxMixedShaderOk, g_atlasChep, g_atlasHet); g_atlasChep = g_atlasHet = 0;')
    ghi(G, s); print('gpu xong')
s = doc(H)
if 'PsyX_AtlasQuen' not in s:
    k = s.index('static int upload_rgba(GLuint* tex, const unsigned char* rgba, int w, int h, int nearest);')
    s = s[:k] + '''/* Me 25/12: bao tam texture chung (PsyX_render.cpp) khi noi dung doi hoac bi xoa */
extern void PsyX_AtlasQuen(unsigned tex);
static void XoaTex(int n, const GLuint* t) { int i; for (i = 0; i < n; i++) PsyX_AtlasQuen(t[i]); glDeleteTextures(n, t); }
''' + s[k:]
    d = s.index('glDeleteTextures(n, t); }') + 30; dau, sau = s[:d], s[d:]; sau = sau.replace('glDeleteTextures(1,', 'XoaTex(1,')
    s = dau + sau
    s = thay(s, '    glBindTexture(GL_TEXTURE_2D, *tex);\n    while (glGetError() != GL_NO_ERROR) { } /* drain stale errors */\n', '    PsyX_AtlasQuen(*tex);\n    glBindTexture(GL_TEXTURE_2D, *tex);\n    while (glGetError() != GL_NO_ERROR) { } /* drain stale errors */\n')
    ghi(H, s); print('hires xong')
