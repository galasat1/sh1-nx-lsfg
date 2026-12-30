# sh1_va_dogpu.py (WSL) : do that GPU: co /config/lay_mau/do_gpu.txt luc mo -> glFinish truoc khi doi buffer, moi 5 s ghi gpu.txt: CPU dung khung / cho GPU ve xong / doi buffer + cho o trong
import os
f = os.path.expanduser('~/sh1_moi/pc_port/PsyCross/src/render/PsyX_render.cpp'); s = open(f, encoding='utf-8').read()
if 'NxDoGpu' in s: print('da va'); raise SystemExit
s = s.replace('void GR_SwapWindow()\n{\n', '''#if defined(__SWITCH__)
#include <switch.h>
static void NxDoGpu(int buoc) /* 0 = truoc khi doi buffer, 1 = sau khi doi va da lay duoc buffer moi */
{
	static int bat = -1, n; static u64 t0, t1, tong[3], max2, dau; static FILE* f;
	if (bat < 0) { f = fopen("sdmc:/config/lay_mau/do_gpu.txt", "r"); bat = f != NULL; if (f) fclose(f); f = NULL; }
	if (!bat) return;
	const u64 a = armGetSystemTick();
	if (buoc == 0) { glFinish(); t1 = armGetSystemTick(); if (t0) { tong[0] += a - t0; tong[1] += t1 - a; if (t1 - a > max2) max2 = t1 - a; } if (!dau) dau = a; return; }
	{ GLint v; glBindFramebuffer(GL_FRAMEBUFFER, 0); glClear(GL_STENCIL_BUFFER_BIT); glFlush(); glGetIntegerv(GL_VIEWPORT, &v); (void)v; }
	t0 = armGetSystemTick(); if (t1) { tong[2] += t0 - t1; n++; }
	if (t0 - dau > armNsToTicks(5000000000ULL) && n) {
		f = fopen("sdmc:/config/lay_mau/gpu.txt", "a");
		if (f) { fprintf(f, "%d khung | CPU dung khung (gom cho nhip) %.2f | GPU con lai %.2f (max %.2f) | doi buffer %.2f ms\\n", n, armTicksToNs(tong[0]) / 1e6 / n, armTicksToNs(tong[1]) / 1e6 / n, armTicksToNs(max2) / 1e6, armTicksToNs(tong[2]) / 1e6 / n); fclose(f); }
		n = 0; tong[0] = tong[1] = tong[2] = max2 = 0; dau = t0;
	}
}
#endif
void GR_SwapWindow()
{
''', 1)
a = '\t\tsh12_swap(g_window, g_presentWidth > 0 ? g_presentWidth : g_windowWidth, g_presentHeight > 0 ? g_presentHeight : g_windowHeight, g_ShLsfgWant);\n'
assert s.count(a) == 1; s = s.replace(a, '\t\tNxDoGpu(0);\n' + a + '\t\tNxDoGpu(1);\n'); open(f, 'w', encoding='utf-8').write(s); print('do gpu xong')
