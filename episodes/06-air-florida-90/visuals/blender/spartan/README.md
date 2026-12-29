# Episode 06: 3D shots on Spartan

70 shots, 13974 frames (the last four, the new ending, were added on 29 Dec 2026) at 1920x1080. Do step 1 and 2 first and send Claude the test output before starting the full render.

**1. Copy the kit and get Blender (once).** In PowerShell on the laptop:

    ssh gagan-spartan "mkdir -p /data/projects/punim0406/std/da/da_render/ep06"
    scp -r "E:\Arpan_yt_extra\Decision Altitude\spartan_3d_ep06" gagan-spartan:/data/projects/punim0406/std/da/da_render/ep06/

Then on Spartan (`ssh gagan-spartan`):

    cd /data/projects/punim0406/std/da/da_render/ep06/spartan_3d_ep06
    sed -i 's/\r$//' *.sh *.slurm *.txt ; mkdir -p logs
    bash setup_blender.sh

**2. Test (a few minutes once it starts).**

    sbatch test_3d.slurm
    cat logs/ep06_3d_test_*.out

It must say `GPU REALLY USED`, `ENCODED` and `TEST FINISHED`. If it lists missing libraries, send that list to Claude.

**3. Full render, only after the test is good.**

    sbatch render_3d.slurm

**4. When the queue is empty:**

    bash check_and_pack.sh

It must say `70 of 70 shots ready`. If not, it prints the exact command to run again.

**5. Copy back, on the laptop:**

    scp gagan-spartan:/data/gpfs/projects/punim0406/da_render/ep06_3d/ep06_3d_mp4.tar "E:\Arpan_yt_extra\da-studio\episodes\06-air-florida-90\visuals"
