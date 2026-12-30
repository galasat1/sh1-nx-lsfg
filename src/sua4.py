p = r'C:\port\tools\lsfg\lsfg_switch\src\gl_backend.cpp'
t = open(p, encoding='utf-8').read()
a = '''  std::ifstream f(path);
  if (!f) Fail("thieu " + path + " (chay tools/gl_prep tren PC)");
  std::stringstream ss; ss << f.rdbuf(); return ss.str();
'''
b = '''  // fopen, khong dung ifstream: PsyCross (port PS1) dinh nghia de ham read()/open() -> ifstream doc vo tan
  FILE *f = std::fopen(path.c_str(), "rb");
  if (!f) Fail("thieu " + path + " (chay tools/gl_prep tren PC)");
  std::string s; char buf[4096]; size_t n;
  while ((n = std::fread(buf, 1, sizeof buf, f)) > 0) s.append(buf, n);
  std::fclose(f);
  return s;
'''
assert t.count(a) == 1
open(p + '.bak-20261222a', 'w', encoding='utf-8', newline='\n').write(t)
open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(a, b)); print('ok')
