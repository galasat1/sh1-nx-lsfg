# LSFG x2 cho Silent Hill 1 (SilentHillPC) + Silent Hill 2 (sh2-nx 1.03) - Me 22/12/2026

- Dung chung 1 file `lsfg_sh12.c`: goi `sh12_swap(win, w, h, want)` thay `SDL_GL_SwapWindow`; tu luu/tra trang thai GL -> ghep duoc vao port OpenGL bat ky.
- Build: chep `build_sh12.sh` vao WSL (bo \r) roi `bash ~/build_sh12.sh sh1|sh2|ca2` -> `du_an\sh12_lsfg\`. SH1 can khoi phuc `pc_port/CMakeLists.txt.truoc_lsfg` truoc khi va lai CMake. SH2 va lai tu goc moi lan.
- Day/tra/log: `python day.py sh1|sh2 day|tra|log` (ban truoc tren the = `<nro>.bak-20261222a`).
- ini: SH1 `/config/lsfg/sh1.ini` (goc 640x480, flow 1/2), SH2 `/switch/sh2-nx/lsfg.ini` (960x540, flow 1/4). `enabled = 0` de tat.
- Tu bam nut: `choi.py <ten> buoc...` (icon tren Home doi cho theo game mo gan nhat -> chup truoc khi bam).
  - SH1: PLUS = xac nhan/bo qua phim. SH2: A = xac nhan (PLUS, B khong an o menu chinh).

## Bai hoc
1. PsyCross (SH1) tao context GLES 3.0 -> khong co compute. Doi sang GL 4.3 core; shader `#version 300 es` van chay.
2. GL core khong co `GL_LUMINANCE_ALPHA` -> texture VRAM thanh mau xanh dac. Doi VRAM_FORMAT sang GL_RG / GL_RG8.
3. PsyCross dinh nghia de `read()/open()` cua he thong -> `std::ifstream` doc vo tan -> bad_alloc. `gl_backend.cpp` da doi sang fopen (goc `.bak-20261222a`).
4. LSFG flow 1/4 khong chay duoc o 640x480 ("rounds away to nothing") -> flow 1/2.
5. SH1 tron nhip: dang choi 25 fps, menu/hoi thoai 50 fps. Chi chen khung khi `g_ShLsfgWant` = 1 (game_main.c), neu khong menu bi keo cham.
6. `src/` cua SH1 bi CMake GLOB -> file them phai de ngoai (`lsfg_nx/`).
7. GL loi 0x502 cua SH1 la glReadPixels qua co PBO cua port (co san), khong lien quan LSFG. Do ten ham loi: them `LSFG_GLDBG=1`.

## So do (22/12, khong OC, giu nguyen hinh)
- SH1: phim 15/30; dang choi 25/50; menu, hoi thoai trong game 50 that (khong chen).
- SH2: menu 30/60; ngoai duong rung (save cua Van) 30/60, GL loi 0.
- Goc SH1 la 25 chu khong phai 30: `g_vmode` khong duoc dat -> chay nhip PAL 50 Hz (suy tu ma nguon). Chua sua, doi Van quyet.
