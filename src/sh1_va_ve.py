# sh1_va_ve.py : SH1 moi, toi uu duong ve (Me 25/12/2026). Chay trong WSL, chay lai khong sao.
#  1) buffer dinh: vong anh xa san (nx_gl_vong.h) thay glBufferData(NULL) moi luot ve -> het cho GPU luc tra khoi nho (12% luong chinh)
#  2) bo dem: so split/khung + ly do tach, chi ghi khi co /config/lay_mau/bat.txt -> /config/lay_mau/dem.txt
import os, shutil
P = os.path.expanduser('~/sh1_moi/pc_port/PsyCross/src/'); R = P + 'render/PsyX_render.cpp'; G = P + 'gpu/PsyX_GPU.cpp'
def doc(f): return open(f, encoding='utf-8').read()
def ghi(f, s):
    if not os.path.exists(f + '.bak-20261225a'): shutil.copy(f, f + '.bak-20261225a')
    open(f, 'w', encoding='utf-8').write(s)
def thay(s, a, b, n=1): assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = doc(R)
if 'nx_gl_vong.h' not in s:
    s = thay(s, 'void GR_BindVertexBuffer()\n{\n#if USE_OPENGL\n\tglBindVertexArray(g_glVertexArray[g_curVertexBuffer]);\n', '''#ifdef __SWITCH__
#include "/mnt/c/port/tools/mau_ma_switch/nx_gl_vong.h"
static NxVong s_vong; static GLuint s_vongVao = 0; static int s_vongTt = 0; /* 0 chua thu, 1 dung duoc, -1 khong */
extern "C" { int g_vbGoc = 0; }  /* dinh dau tien cua luot ve nay trong buffer vong */
static bool s_vongDung = false;  /* luot ve hien tai dung buffer vong */
#else
extern "C" { int g_vbGoc = 0; }
#endif
/* bind lai VAO + VBO cua khung sau khi ve xong luoi rieng */
static void GR_BindFrameAgain()
{
#ifdef __SWITCH__
	if (s_vongDung) { glBindVertexArray(s_vongVao); glBindBuffer(GL_ARRAY_BUFFER, s_vong.buf); return; }
#endif
	glBindVertexArray(g_glVertexArray[g_curVertexBuffer ^ 1]);
	glBindBuffer(GL_ARRAY_BUFFER, g_glVertexBuffer[g_curVertexBuffer ^ 1]);
}

static void GR_VertexLayout();
void GR_BindVertexBuffer()
{
#if USE_OPENGL
	glBindVertexArray(g_glVertexArray[g_curVertexBuffer]);
	GR_VertexLayout();
	g_curVertexBuffer++;
	g_curVertexBuffer &= 1;
#endif
}
static void GR_VertexLayout()
{
#if USE_OPENGL
''')
    s = thay(s, 'glEnableVertexAttribArray(a_uvlim);\n\n\tg_curVertexBuffer++;\n\tg_curVertexBuffer &= 1;\n', 'glEnableVertexAttribArray(a_uvlim);\n')
    s = thay(s, '\tglBindVertexArray(g_glVertexArray[g_curVertexBuffer ^ 1]);\n\tglBindBuffer(GL_ARRAY_BUFFER, g_glVertexBuffer[g_curVertexBuffer ^ 1]);\n', '\tGR_BindFrameAgain();\n', 3)
    i = s.index('static void GR_BindFrameAgain()'); s = s[:i] + s[i:].replace('#endif\n\tGR_BindFrameAgain();\n}', '#endif\n\tglBindVertexArray(g_glVertexArray[g_curVertexBuffer ^ 1]);\n\tglBindBuffer(GL_ARRAY_BUFFER, g_glVertexBuffer[g_curVertexBuffer ^ 1]);\n}', 1)
    s = thay(s, '\t//assert(num_vertices <= MAX_VERTEX_BUFFER_SIZE);\n\tGR_BindVertexBuffer();\n', '''\t//assert(num_vertices <= MAX_VERTEX_BUFFER_SIZE);
#ifdef __SWITCH__
	s_vongDung = false; g_vbGoc = 0;
	if (s_vongTt == 0)
	{
		s_vongTt = -1;
		if (nx_vong_nap([](const char* t) -> void* { return SDL_GL_GetProcAddress(t); }))
		{
			glGenVertexArrays(1, &s_vongVao); glBindVertexArray(s_vongVao);
			if (nx_vong_tao(&s_vong, GL_ARRAY_BUFFER, 8u << 20)) { GR_VertexLayout(); s_vongTt = 1; }
		}
	}
	if (s_vongTt == 1 && num_vertices > 0 && !g_PsyX_PpLitActive)
	{
		void* p = NULL; const long off = nx_vong_xin(&s_vong, (size_t)num_vertices * sizeof(GrVertex), sizeof(GrVertex), &p);
		if (off >= 0)
		{
			memcpy(p, vertices, (size_t)num_vertices * sizeof(GrVertex));
			glBindVertexArray(s_vongVao); glBindBuffer(GL_ARRAY_BUFFER, s_vong.buf);
			g_vbGoc = (int)(off / (long)sizeof(GrVertex)); s_vongDung = true; s_lutUnitBound = 0;
			return;
		}
	}
#endif
	GR_BindVertexBuffer();
''')
    s = thay(s, 'glDrawArrays(GL_TRIANGLES, startVertex, numVerts);', 'glDrawArrays(GL_TRIANGLES, startVertex + g_vbGoc, numVerts);')
    k = s.index('glDrawArrays(GL_TRIANGLES, startVertex + g_vbGoc'); h = s.rfind('\nvoid ', 0, k); s = s[:h] + '\nextern "C" int g_vbGoc;' + s[h:]
    if 'SDL.h' not in s[:6000]: s = s.replace('#include <', '#include <SDL.h>\n#include <', 1)
    ghi(R, s); print('render xong')
s = doc(G)
if 'g_vbGoc' not in s:
    s = thay(s, '\tGR_DrawTriangles(split.startVertex, split.numVerts / 3);\n', '\tGR_DrawTriangles((int)split.startVertex + g_vbGoc, split.numVerts / 3);\n')
    s = thay(s, 'void DrawSplit(const GPUDrawSplit& split)\n{', 'extern "C" int g_vbGoc;\nvoid DrawSplit(const GPUDrawSplit& split)\n{')
    s = thay(s, '\tcurSplit.numVerts = g_vertexIndex - curSplit.startVertex;\n\n\tif (g_splitIndex + 1 >= MAX_DRAW_SPLITS)', '''\tif (s_dem.bat) { /* Me: dem ly do tach */
		s_dem.tach++;
		if (curSplit.kind != GPU_SPLIT_LEGACY) s_dem.ld[0]++; else if (curSplit.blendMode != blendMode) s_dem.ld[1]++;
		else if (curSplit.texFormat != texFormat || curSplit.textureId != textureId) s_dem.ld[2]++; else if (curSplit.depthMode != depthMode) s_dem.ld[3]++;
		else if (curSplit.drawenv.tw.x != overrideTextureOffsetX || curSplit.drawenv.tw.y != overrideTextureOffsetY) s_dem.ld[4]++;
		else if (curSplit.drawPrimMode != g_DrawPrimMode) s_dem.ld[5]++; else if (curSplit.drawenv.dfe != activeDrawEnv.dfe) s_dem.ld[6]++;
		else if (curSplit.isGlyph != (textured ? s_curPrimIsGlyph : 0)) s_dem.ld[7]++; else if (curSplit.mixed != mixed) s_dem.ld[8]++;
		else if (curSplit.debugText != currentSplitDebugText) s_dem.ld[9]++; else s_dem.ld[10]++;
		if (mixed) s_dem.mix++;
	}
	curSplit.numVerts = g_vertexIndex - curSplit.startVertex;

	if (g_splitIndex + 1 >= MAX_DRAW_SPLITS)''')
    s = thay(s, 'static void AddSplit(bool semiTrans, bool textured, int depthMode = SPLIT_DEPTH_DISABLED)\n{', '''/* Me 25/12: bo dem duong ve, chi chay khi co /config/lay_mau/bat.txt */
static struct { int hoi, bat; unsigned luot, tach, dinh, mix, ld[11]; Uint32 t; } s_dem;
extern "C" void PsyX_DemKhung(void)
{
	static unsigned khung = 0; khung++;
#ifdef __SWITCH__
	if (!s_dem.hoi) { s_dem.hoi = 1; FILE* f = fopen("sdmc:/config/lay_mau/bat.txt", "r"); if (f) { fclose(f); s_dem.bat = 1; s_dem.t = SDL_GetTicks(); remove("sdmc:/config/lay_mau/dem.txt"); } }
	if (!s_dem.bat || SDL_GetTicks() - s_dem.t < 5000) return;
	FILE* f = fopen("sdmc:/config/lay_mau/dem.txt", "a"); const float k = khung ? 1.0f / khung : 0;
	if (f) { fprintf(f, "%us khung %u | moi khung: luot %.1f tach %.0f dinh %.0f mix %.0f | ly do: loai %.0f tron %.0f tex %.0f sau %.0f tw %.0f prim %.0f dfe %.0f chu %.0f mixed %.0f nhan %.0f khac %.0f | mixok %d\\n", SDL_GetTicks() / 1000, khung, s_dem.luot * k, s_dem.tach * k, s_dem.dinh * k, s_dem.mix * k,
		s_dem.ld[0] * k, s_dem.ld[1] * k, s_dem.ld[2] * k, s_dem.ld[3] * k, s_dem.ld[4] * k, s_dem.ld[5] * k, s_dem.ld[6] * k, s_dem.ld[7] * k, s_dem.ld[8] * k, s_dem.ld[9] * k, s_dem.ld[10] * k, g_PsxMixedShaderOk); fclose(f); }
	khung = 0; s_dem.luot = s_dem.tach = s_dem.dinh = s_dem.mix = 0; memset(s_dem.ld, 0, sizeof s_dem.ld); s_dem.t = SDL_GetTicks();
#endif
}

static void AddSplit(bool semiTrans, bool textured, int depthMode = SPLIT_DEPTH_DISABLED)
{''')
    s = thay(s, '\tGR_UpdateVertexBuffer(g_vertexBuffer, g_vertexIndex);\n', '\ts_dem.luot++; s_dem.dinh += g_vertexIndex;\n\tGR_UpdateVertexBuffer(g_vertexBuffer, g_vertexIndex);\n')
    if 'SDL.h' not in s[:4000]: s = s.replace('#include ', '#include <SDL.h>\n#include ', 1)
    ghi(G, s); print('gpu xong')
M = P + 'PsyX_main.cpp'; s = doc(M)
if 'PsyX_DemKhung' not in s:
    i = s.index('GR_SwapWindow('); j = s.rfind('\n', 0, i) + 1
    s = s[:j] + '\t{ extern void PsyX_DemKhung(void); PsyX_DemKhung(); }\n' + s[j:]
    s = s.replace('{ extern void PsyX_DemKhung(void); PsyX_DemKhung(); }', 'PsyX_DemKhung();'); s = 'extern "C" void PsyX_DemKhung(void);\n' + s
    ghi(M, s); print('main xong')
