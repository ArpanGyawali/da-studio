# Episode 07: 3D scenes on Spartan

28 scenes, 5850 frames. Two steps: first two still pictures of every scene, then, only when Claude has looked at them, the whole animation.

**Copy the kit.** In PowerShell on the laptop:

    ssh gagan-spartan "mkdir -p /data/projects/punim0406/std/da/da_render/ep07"
    scp -r "E:\Arpan_yt_extra\Decision Altitude\spartan_3d_ep07" gagan-spartan:/data/projects/punim0406/std/da/da_render/ep07/

**Step 1, the test.** On Spartan (`ssh gagan-spartan`):

    cd /data/projects/punim0406/std/da/da_render/ep07/spartan_3d_ep07
    sed -i 's/\r$//' *.sh *.slurm *.txt ; mkdir -p logs ; bash setup_blender.sh
    sbatch test_3d.slurm

When `squeue --me` is empty:

    bash pack.sh stills

It must say `28 of 28 scenes ready`. Copy back, on the laptop:

    scp gagan-spartan:/data/gpfs/projects/punim0406/da_render/ep07_3d/ep07_3d_stills.tar "E:\Arpan_yt_extra\Decision Altitude"

**Step 2, the whole animation. Wait for Claude's yes: some scenes will change after the test, and the kit is copied again.**

    sbatch render_3d.slurm
    bash pack.sh movies

    scp gagan-spartan:/data/gpfs/projects/punim0406/da_render/ep07_3d/ep07_3d_mp4.tar "E:\Arpan_yt_extra\Decision Altitude"
