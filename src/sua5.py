p = r'C:\port\tools\lsfg\ports\sh12\lsfg_sh12.c'
t = open(p, encoding='utf-8').read()
if 'LSFG_GLDBG' not in t:
    t = t.replace('static void start(int w, int h)\n{', '''#ifdef LSFG_GLDBG   /* do loi GL cua port: in ten ham gay loi (toi da 12 dong) */
static void dbg_cb(U s, U ty, U id, U sev, I len, const char* m, const void* u) { static int n; (void)s; (void)id; (void)sev; (void)len; (void)u; if (ty == 0x824C && n++ < 12) say("[gl] %s", m); }
static void dbg_on(void)
{
    void (*cb)(void*, const void*) = (void (*)(void*, const void*))eglGetProcAddress("glDebugMessageCallback");
    if (cb) { p_en(0x92E0); p_en(0x8242); cb((void*)dbg_cb, 0); }
}
#endif
static void start(int w, int h)
{''', 1)
    t = t.replace('    if (!load()) { state = -1; say("LSFG TAT: thieu ham GL"); return; }\n', '    if (!load()) { state = -1; say("LSFG TAT: thieu ham GL"); return; }\n#ifdef LSFG_GLDBG\n    dbg_on();\n#endif\n', 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('ok', t.count('LSFG_GLDBG'))
