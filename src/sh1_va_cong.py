# sh1_va_cong.py (WSL) : cong nhip doan phim trong game: dem tu lan qua cong truoc cua CHINH no, khong ep cho them 1 nhip khi khung da tre
import os
m = os.path.expanduser('~/sh1_moi/src/bodyprog/sys/game_main.c'); s = open(m, encoding='utf-8', newline='').read(); cr = '\r\n' in s; s = s.replace('\r\n', '\n')
a = '                        const s32    target   = g_PrevVBlanks + 1;\n'
b = '''                        while (VSync(SyncMode_Count) < target && SDL_GetTicks() < deadline)
                        {
                            VSync(SyncMode_Wait);
                        }
'''
if 's_congCuoi' in s: print('da va'); raise SystemExit
assert s.count(a) == 1 and s.count(b) == 1
s = s.replace(a, '''#ifdef __SWITCH__
                        static s32 s_congCuoi; /* Me 25/12: khung tre 1 ms khong phai doi tron nhip sau (52 -> 60 fps) */
                        const s32    target   = s_congCuoi + 1;
#else
''' + a + '#endif\n').replace(b, b + '#ifdef __SWITCH__\n                        s_congCuoi = VSync(SyncMode_Count);\n#endif\n')
open(m, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if cr else s); print('va cong xong')
