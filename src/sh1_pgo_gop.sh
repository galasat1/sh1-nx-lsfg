B=~/sh1_moi/pc_port/build_pgo; T=/opt/devkitpro/devkitA64/bin/aarch64-none-elf-gcov-tool
find $B -name '*.gcda' -delete
for f in /mnt/c/port/work_x360/lay_mau/pgo/*.stream; do echo "gop $(basename $f) $(stat -c %s $f)"; $T merge-stream "$f"; done
echo "gcda: $(find $B -name '*.gcda' | wc -l)"
bash /mnt/c/port/AI_Workspace/work/sh1_pgo.sh use
grep -c 'Wcoverage-mismatch\|profile count data file not found' /tmp/pgo_nj.log
