"""Hindi Short ③ (approved by the main session, 10 Nov 2026). NEW = recorded here (dub voice: Chatterbox
Multilingual "hi", hm_psi reference, pilot-B settings, dub_hi/full/common.py). REUSE = cut from the episode's Hindi
dub dialogue stem (same voice, same wording as dub_hi/lines_hi.py)."""
from pathlib import Path
TAKES = Path("/data/gpfs/projects/punim0406/da_shorts/ep02/voice_hi/takes")
STEM = Path("/data/gpfs/projects/punim0406/da_dub_hi/ep02/ep02_dialog_hi.flac")
SEEDS = [7, 1007, 2007, 3007, 4007, 5007, 6007, 7007]
NEW = {
    "n3a": "इस पहाड़ पर, एक ही दिन, दो लोगों की जान गई।",
    "n3b": "बहुत लोग सोचते हैं कि दोनों एक ही एवलांच में मारे गए। ऐसा नहीं है।",
    "n3c": "एक दुनिया भर में मशहूर थीं। दूसरे को महीने के क़रीब तीन सौ पैंतालीस डॉलर मिलते थे।",
}
REUSE = ["h02", "a04", "a05", "a07", "a11", "a13"]
