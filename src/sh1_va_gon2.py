import os
f = os.path.expanduser('~/sh1_moi/pc_port/PsyCross/src/render/PsyX_render.cpp'); s = open(f, encoding='utf-8').read()
s = s.replace('s_ppHeroTat()', '!(g_PsyX_HeroLight[3] > 0.0f)').replace('\t\tstd::string g = gte_shader_mix; bool du = true;\n', '\t\textern int g_PsxMixedShaderOk; std::string g = gte_shader_mix; bool du = true;\n')
open(f, 'w', encoding='utf-8').write(s)
