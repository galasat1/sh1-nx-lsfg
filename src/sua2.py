p = r'C:\port\tools\lsfg\ports\sh12\va_lsfg_sh12.py'
t = open(p, encoding='utf-8').read()
a = "    sua(P + '/src/fmv/fmv_player.cpp', ["
b = '''    # GL core bo GL_LUMINANCE_ALPHA -> VRAM dung RG8 (shader tu doi .ra -> .rg)
    sua(P + '/PsyCross/include/PsyX/PsyX_render.h', [('#elif defined(RENDERER_OGLES)\\n#\\tdefine VRAM_FORMAT            GL_LUMINANCE_ALPHA\\n',
      '#elif defined(RENDERER_OGLES) && defined(__SWITCH__)\\n#\\tdefine VRAM_FORMAT            GL_RG\\n#\\tdefine VRAM_INTERNAL_FORMAT   GL_RG8\\n#elif defined(RENDERER_OGLES)\\n#\\tdefine VRAM_FORMAT            GL_LUMINANCE_ALPHA\\n')])
'''
assert t.count(a) == 1
if 'GL_RG8' not in t: t = t.replace(a, b + a)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
p = r'C:\port\tools\lsfg\ports\sh12\day.py'
t = open(p, encoding='utf-8').read()
t = t.replace("'height_handheld = 540\\nheight_docked = 0\\nfolder = sdmc:/config/lsfg\\n').encode()", "'height_handheld = 540\\nheight_docked = 0\\nfolder = sdmc:/config/lsfg\\n')\n    # SH1 ve 640x480: chay LSFG dung co goc (khong thu/phong -> khong nhap nhay net), flow 1/2 vi 1/4 qua nho\n    if g == 'sh1': t = t.replace('flow = 4', 'flow = 2').replace('height_handheld = 540', 'height_handheld = 0')\n    t = t.encode()")
t = t.replace("if co(INI) is None:", "if not co(INI):")
open(p, 'w', encoding='utf-8', newline='\n').write(t); print('ok', t.count('flow = 2'))
