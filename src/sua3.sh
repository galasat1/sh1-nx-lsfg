cd ~/sh1_vi/pc_port
export PATH=/opt/devkitpro/devkitA64/bin:/opt/devkitpro/tools/bin:$PATH DEVKITPRO=/opt/devkitpro DEVKITA64=/opt/devkitpro/devkitA64
aarch64-none-elf-nm build_switch/SilentHillPC | grep -E " (malloc|free|realloc|memalign|calloc|_malloc_r|open|read|strtoul|snprintf|rand|abs|exit)$"
sed -n '/GLuint Compile/,/^};/p' /mnt/c/port/tools/lsfg/lsfg_switch/src/gl_backend.cpp
cat > lsfg_nx/do_new.c <<'E'
#include <stdio.h>
#include <stdlib.h>
#include <malloc.h>
#include <switch.h>
void* __real__Znwm(size_t n);
void* __wrap__Znwm(size_t n)
{
    void* p = malloc(n ? n : 1);
    if (p) return p;
    u64 tot = 0, used = 0; struct mallinfo m = mallinfo();
    svcGetInfo(&tot, InfoType_TotalMemorySize, CUR_PROCESS_HANDLE, 0); svcGetInfo(&used, InfoType_UsedMemorySize, CUR_PROCESS_HANDLE, 0);
    FILE* f = fopen("sdmc:/config/lsfg/sh1-new.log", "a");
    if (f) { fprintf(f, "new %zu HONG tu %p; proc %llu/%llu MB; arena %zu used %zu free %zu; base %p\n", n, __builtin_return_address(0),
        (unsigned long long)used >> 20, (unsigned long long)tot >> 20, (size_t)m.arena, (size_t)m.uordblks, (size_t)m.fordblks, (void*)&__wrap__Znwm); fclose(f); }
    return __real__Znwm(n);
}
E
cp CMakeLists.txt /tmp/cm.bak
grep -q do_new CMakeLists.txt || sed -i 's#  add_library(sh12lsfg STATIC "${CMAKE_SOURCE_DIR}/lsfg_nx/lsfg_sh12.c")#  add_library(sh12lsfg STATIC "${CMAKE_SOURCE_DIR}/lsfg_nx/lsfg_sh12.c" "${CMAKE_SOURCE_DIR}/lsfg_nx/do_new.c")\n  target_include_directories(sh12lsfg PRIVATE /opt/devkitpro/libnx/include)\n  target_link_options(${EXECUTABLE_NAME} PRIVATE -Wl,--wrap=_Znwm)#' CMakeLists.txt
grep -n do_new CMakeLists.txt
bash build_switch.sh build > ~/sh1_build.log 2>&1; grep -nE ' error[: ]|undefined ref|FAILED' ~/sh1_build.log | head
cp build_switch/SilentHillPC.nro /mnt/c/port/du_an/sh12_lsfg/sh1_moi.nro; aarch64-none-elf-nm build_switch/SilentHillPC | grep -E "__wrap__Znwm"
