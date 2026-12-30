"""va_phim.py (WSL): phim 15 fps cua SH1/SH2: bo SDL_Delay (do may that: khung sinh lech 16,5 ms), dung chung bo tinh nhip"""
import os, shutil
H = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(H, 'lsfg_sh12.c'); s = open(p, encoding='utf-8', newline='').read()
a = 'if (want == 1) lsw_nhip_tinh(&p);   /* phim 15 fps (want 2) da co gian cach rieng */'
b = '                if (want == 2 && ema > 0.045) SDL_Delay((Uint32)((ema * 0.5 - 0.0167) * 1000));\n'
if a in s:
    assert s.count(b) == 1; s = s.replace(a, 'lsw_nhip_tinh(&p);').replace(b, ''); open(p, 'w', encoding='utf-8', newline='').write(s); print('ok')
shutil.copy(p, os.path.expanduser('~/sh1_vi/pc_port/lsfg_nx/lsfg_sh12.c'))
