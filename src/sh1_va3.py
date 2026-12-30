# sh1_va3.py : luot ve rong khong roi vao duong cu khi buffer vong dang gan (loi GL 0x502); duong cu tu gan dung VBO cua no
import os
f = os.path.expanduser('~/sh1_moi/pc_port/PsyCross/src/render/PsyX_render.cpp'); s = open(f, encoding='utf-8').read()
a = '\t\t\tg_vbGoc = (int)(off / (long)sizeof(GrVertex)); s_vongDung = true; s_lutUnitBound = 0;\n\t\t\treturn;\n\t\t}\n\t}\n#endif\n\tGR_BindVertexBuffer();\n'
if a in s:
    s = s.replace(a, a.replace('#endif\n\tGR_BindVertexBuffer();\n', '\tif (s_vongTt == 1 && num_vertices <= 0) { glBindVertexArray(s_vongVao); glBindBuffer(GL_ARRAY_BUFFER, s_vong.buf); s_vongDung = true; return; }\n#endif\n\tglBindBuffer(GL_ARRAY_BUFFER, g_glVertexBuffer[g_curVertexBuffer]);\n\tGR_BindVertexBuffer();\n'))
    open(f, 'w', encoding='utf-8').write(s); print('va3 xong')
else: print('khong thay / da va')
