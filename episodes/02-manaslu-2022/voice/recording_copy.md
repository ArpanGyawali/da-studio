# Recording copy: Manaslu 2022 (episode 02), English narration

From `../script.md` **draft v5.3 (READY TO RECORD; v5.2 + the four approved tweaks: promise split, rope-fixing team, climbing writer, Camp 4 split)**: cold open Option A, promise, beats 2–7, both lenses, both
subscribe lines and the memorial, in order. Source IDs, HTML comments, on-screen text, options B/C and production
notes are left out. **Wording is the script's; nothing is reworded.** Only the spoken forms of numbers and times
are written out (below), one comma is added inside two long quotes for breath (marked †), and the quote marks stay
so the narrator knows where a quote starts.

Voice: Chatterbox voice transfer from the synthetic Kokoro voice **am_onyx** (`refs/ref_am_onyx.wav` of episode 01,
the same reference as episode 01). Never the creator's clone, never the Chatterbox default voice.

## How to read this file

- One table row = one TTS call (one sentence, or one phrase of a long sentence). The build scripts
  (`lines.py`) parse these tables; keep the four columns.
- **cue** = delivery tag for that line: `SLOW` (~125–135 wpm), `LOW` (quieter, slower; once per chapter),
  `LIFT` (more energy), `QUESTION` (open question, falling-then-open end, then a 2 s beat), `QUOTE` (a written
  quote: attribution already spoken, read a touch softer), `FLAT` (no colour at all), `NAME` (a name in a roll),
  `WEF` (her real voice from the WEF talk, not TTS), `TENSE` (switches the line to the section's tension mood).
- **after** = the quiet after the line (the timing sheet, `timing_sheet.csv`, gives seconds per variant):
  blank = phrase gap inside a paragraph · `¶` = paragraph gap · `PAUSE` = paragraph gap + 0.5 s ·
  `BEAT n` = exactly n s of quiet · `HOLD n` = n s of picture with no words, plus 0.5 s either side ·
  `NAME` = gap inside a name roll · `~` = a comma join inside one sentence (0.25–0.35 s) ·
  `MIDROLL` = chapter end (2 s in the narration file; the ad slot is in the edit) · `END` = end of the file.
- Music cues ([DROP MUSIC], [MUSIC IN], [ROOM], [STING]) are listed in the timing sheet for the edit; they are
  never spoken and never in the TTS text.

## Spoken forms (what the model is given)

| Script | Said as |
| --- | --- |
| 2022, 2018, 2013, 2014, 2020, 2021, 2023, 2019, 2024, 2025, 2026, 1976 | twenty twenty-two, twenty eighteen, twenty thirteen, twenty fourteen, twenty twenty, twenty twenty-one, twenty twenty-three, twenty nineteen, twenty twenty-four, twenty twenty-five, twenty twenty-six, nineteen seventy-six |
| 10:42 · 11:30 · 8:28 at night · 4:32 that afternoon | ten forty-two · eleven thirty · eight twenty-eight at night · four thirty-two that afternoon |
| Camp 3 / Camp 4 / Camp 1 / Camp 2 · C3 to C4 (her quote) | Camp Three / Camp Four / Camp One / Camp Two · C three to C four |
| 8,000 feet · 404 · 171 · 715 · 407 · 77 · 493 · 345 · 34-year-old | eight thousand feet · four hundred and four · one hundred and seventy-one · seven hundred and fifteen · four hundred and seven · seventy-seven · four hundred and ninety-three · three hundred and forty-five · thirty-four-year-old |
| "15 days" (Yukta Gurung quote) | fifteen days |

## Pronunciation list (Nepali, Sherpa and other names)

"TTS input" is the respelling handed to the model (the script spelling stays everywhere else). Stressed syllable in
capitals. Whisper cannot judge any of these: **every name needs a human listen.**

| Name | Say | TTS input | Notes |
| --- | --- | --- | --- |
| Hilaree (Nelson) | HIL-uh-ree | Hillary | same sound as "Hillary"; avoids "hi-LAR-ee" |
| Manaslu | muh-NAHS-loo | Manaslu | episode 01 v7: some takes said "Manus Lue"; pick takes by ear |
| Laprak | LAHP-ruk | Laprak | |
| Gorkha | GOR-kah | Gorkha | |
| Sankhuwasabha | SUN-khoo-wah-suh-bhah, one flowing word | Sunkhuwasabha | v2 (5 Nov): the hyphenated "Sankhuwa-sabha" split it in two; names_check_v2 option 3 |
| Yukta | YOOK-tuh | Yookta | |
| Pur Bahadur Gurung | POOR buh-HAH-door goo-RUNG | Poor Bahadur Gurung | |
| Palden Namgye | PAHL-den NAHM-gyay | Palden Namgyay | |
| Yulha Nurbu | YOOL-hah NOOR-boo | Yoolha Noorboo | |
| Pemba Sharwa | PEM-bah SHAR-wah | Pemba Sharwa | |
| Dawa Chhiring | DAH-wah CHEE-ring | Dahwa Chiring | |
| Kantipur | KAHN-tee-poor | Kantipoor | Nepali daily newspaper |
| Swayambhunath | swah-YUM-bhoo-naht | Swayambhoo-nath | |
| Pam Dorjee | PAHM DOR-jee | Pahm Dorjee | |
| Karma Gelje | KAR-mah GEL-jay | Karma Geljay | |
| Pasang Nima | PAH-sung NEE-mah (Nepali पासाङ) | Passung Neema | "Pasang" came out "paxang"; creator picked names_check_v2 option 3 (6 Nov) |
| Dawa Chettar | DAH-wah CHET-tar | Dahwa Chettar | |
| Elite Exped | ay-LEET EKS-ped | Elite Ex-ped | the company name; "Exped" short for expeditions |
| Hkakabo Razi | kah-KAH-boh RAH-zee | Kakahbo Rahzee | the H is silent (Burmese) |
| Papsura | PAHP-soo-rah | Pahpsoora | |
| Lhotse | LOHT-say | Lohtsay | the h is silent |
| Anup Rai | uh-NOOP RYE | Anoop Rye | "Rai" rhymes with "eye", not "ray"; v2 alternatives "Uh-noop"/"Unoop" lost the first vowel, so kept |
| Lalita Rai | LUH-li-taa RYE | Lalita Rye | creator picked names_check_v2 option 1, the plain spelling (6 Nov; the creator's ear decides, although Whisper heard "Lolita") |
| Jost Kobusch | YOST KOH-bush | Yost Kobush | German |
| Chamonix | shah-moh-NEE (French, silent x) | Shamonee | v2: kept (heard "chamony"; "Sha-mo-nee" split into three words) |
| Dhruba Jyoti Guha · Fursemba Sherpa | DROO-bah JYOH-tee GOO-hah · FOOR-sem-bah | Drooba Jyotee Gooha · Foorsemba Sherpa | |
| Nirmal Purja | NEER-mul POOR-jah | Neermal Poorja | |
| Ian McCammon · Alan Arnette · Kristin Harila | as written | as written | Harila: HAH-ri-lah |

---

## 1. Cold open (Option A) · mood: cold

| id | cue | text | after |
| --- | --- | --- | --- |
| c00 | WEF | [WEF CLIP 00:24.8–00:29.05] "Failure in my line of work can often mean life or death." | PAUSE |
| c01 |  | On the twenty-second of September, twenty twenty-two, high on Manaslu, Hilaree Nelson made the hard call. |  |
| c02 |  | She stopped. |  |
| c03 |  | And she turned back. |  |
| c04 |  | The slope above her, she wrote, was "too dangerous." | BEAT 1 |
| c05 |  | Four days later, she climbed that same slope again. |  |
| c06 |  | At ten forty-two in the morning, by her partner's account, she stood on the true summit, more than eight thousand metres up. |  |
| c07 |  | And then, she clicked into her skis. | PAUSE |
| c08 |  | So what changed in four days? | ¶ |

## 1b. Promise line · mood: promise

| id | cue | text | after |
| --- | --- | --- | --- |
| p01a |  | And why, at about the same time, did a second slope break, a thousand metres below her? |  |
| p01b |  | And why did it take a life the global headlines barely mentioned? |  |
| p02 | LOW | Before this morning is over, you will stand where she stood at Camp Three, and decide if you would have gone back up. | END |

## 2. Setup · mood: setup

| id | cue | text | after |
| --- | --- | --- | --- |
| s01 |  | Hilaree Nelson was forty-nine, and she lived in Telluride, Colorado. |  |
| s02 |  | She studied biology, then went to Chamonix in France for one ski season, and stayed six years. |  |
| s03 |  | In twenty eighteen, she and her partner, Jim Morrison, made the first ski descent of Lhotse, the world's fourth-highest mountain. | ¶ |
| s04 |  | But her summits are only half of her story, and the other half is failure. |  |
| s05 |  | Papsura in twenty thirteen, Hkakabo Razi in twenty fourteen and Mount Tyree in twenty twenty all ended without a summit. |  |
| s06 |  | After one run of failed trips, she stopped going on big expeditions for two years. |  |
| s07 |  | Of Hkakabo Razi, a remote peak in Myanmar, she later said this. |  |
| s08 | WEF | [WEF CLIP 12:59.6–13:07.6] "It was pretty much the closest I'd ever come to quitting climbing. Yet somehow I never wished that we hadn't tried." | PAUSE |
| s09 |  | So in twenty twenty-two she was trying again, and she and Morrison had their biggest plan yet. |  |
| s10 |  | They wanted to ski down Everest's North Face in twenty twenty-three, and Manaslu came first. | ¶ |

## 2b. Re-hook and the true summit · mood: intrigue

| id | cue | text | after |
| --- | --- | --- | --- |
| r01 |  | But she was not the only one who came to Manaslu that autumn with something to prove. |  |
| r02 |  | Its name means "Mountain of the Spirit," and avalanches cause nearly half of all deaths on it. |  |
| r03 |  | Its summit is a thin ridge of snow, and for decades almost everyone stopped at a lower point on it. |  |
| r04 |  | The real top, the true summit, is about six or seven metres higher, with room for about two people. |  |
| r05 |  | In autumn, for forty-five years, after nineteen seventy-six, nobody stood on it at all. |  |
| r06 |  | Until September twenty twenty-one. |  |
| r07 |  | In October twenty twenty-one, the Himalayan Database, the main record of climbs in Nepal, changed its rule: from twenty twenty-two, only the true summit would count. |  |
| r08 |  | That autumn, Nepal gave out a record four hundred and four permits for Manaslu, against one hundred and seventy-one the year before. | ¶ |
| r09 |  | But four hundred people cannot climb a knife-edge without a rope. |  |
| r10 |  | That job went to eight rope fixers, led by Pur Bahadur Gurung, known as Yukta, from the village of Laprak in Gorkha. |  |
| r11 |  | On the fifteenth of September, at eight twenty-eight at night, his team reached the true summit in "terrible weather and waist-deep snow." |  |
| r12 |  | Now a rope ran all the way to the top. | BEAT 2 |
| r13 |  | But the snow did not stop. | END |

## 3. Decision point 1 · mood: dp1 (intimate; `TENSE` lines switch to tension)

| id | cue | text | after |
| --- | --- | --- | --- |
| d01 |  | By the twentieth of September, up to three feet of new snow lay on the upper mountain. |  |
| d02 |  | The next day, about a hundred and twenty people turned back because of the avalanche danger. |  |
| d03 |  | On the twenty-second, Kristin Harila's team pushed through to the true summit after nineteen hours. |  |
| d04 |  | That same day, Hilaree Nelson and Jim Morrison were on the slope between Camp Three and Camp Four. |  |
| d05 |  | And they stopped. | PAUSE |
| d06 |  | The next day, safe at base camp, she explained why they quit: | ~ |
| d07 | QUOTE | "Yesterday we ended our summit bid when we decided it was too dangerous to move from C three to C four." |  |
| d08 |  | Her partner, Jim Morrison, put it in four words: "the mountain said no." |  |
| d09 |  | She did not feel right on this mountain. |  |
| d10 | QUOTE | She wrote: "I haven't felt as sure-footed on Manaslu as I have on past adventure into the thin atmosphere of the high Himalaya." |  |
| d11 |  | But the same post had joy in it. |  |
| d12 |  | Skiing down the lower slopes, they raced with their Sherpa team: Palden Namgye, Yulha Nurbu and Pemba Sharwa. |  |
| d13 |  | They reached base camp soaking wet. |  |
| d14 | QUOTE | "Smiling and laughing," she wrote, "felt amazing!" | PAUSE |
| d15 |  | The careful veteran had made the hard call. |  |
| d16 |  | She had listened to the mountain, and she was alive. |  |
| d17 | TENSE | But at base camp, you don't stop looking up. |  |
| d18 | TENSE | A weather forecaster had already said the upper mountain was "finally drying out." |  |
| d19 | TENSE | Now the teams around her were getting ready for a summit window. |  |
| d20 | TENSE | A fixed rope already runs all the way to the true summit. |  |
| d21 | TENSE | Another team has already stood on top. | BEAT 2 |
| d22 | LIFT | And she goes back up. |  |
| d23 |  | She left no public words about why. | ¶ |
| d24 | TENSE | Four days after she called that slope too dangerous, she is climbing it again. |  |
| d25 | TENSE | And when she looks around, who else is on it with her? | MIDROLL |
| m01 |  | Almost everyone. |  |
| m02 |  | By the twenty-sixth, one guide said, most other teams had gone up to Camp Four, or were already there. | ¶ |

## 3b. Lens break 1 · mood: lens

| id | cue | text | after |
| --- | --- | --- | --- |
| l01 |  | So why would a careful expert go back to a slope she had called too dangerous? |  |
| l02 |  | The American avalanche researcher Ian McCammon studied seven hundred and fifteen avalanche accidents in the United States. |  |
| l03 |  | He looked at what was around the victims just before the snow moved, and two things kept coming up. |  |
| l04 |  | A slope they knew. |  |
| l05 |  | And other people nearby. |  |
| l06 |  | The best-trained victims, on a slope they knew and with other people near, walked past more warning signs. |  |
| l07 |  | On average, they walked into three to four more clear danger signs than when those things were missing. |  |
| l08 |  | Most days, this shortcut works, and busy slopes can be a little safer. |  |
| l09 |  | But it tells you about people. |  |
| l10 |  | It does not tell you about the snow. |  |
| l11 |  | And on Manaslu, the signs of people were everywhere: a rope to the top, a team that had stood there, a crowd moving up. |  |
| l12 |  | None of this tells us what was in her mind. |  |
| l13 |  | It tells us what pulls on all of us. | ¶ |
| u01 |  | Every episode on this channel breaks down one life-or-death decision. |  |
| u02 |  | Subscribe so you don't miss the next one. | BEAT 1 |
| u03 | TENSE | Now, back to Camp Three. | END |

## 4. The turn: the morning of the 26th · mood: turn (present tense; air between lines)

| id | cue | text | after |
| --- | --- | --- | --- |
| t01 |  | The twenty-sixth of September. | ¶ |
| t02 |  | The rope-fixing team is climbing to the top again. |  |
| t03 |  | Their company, Elite Exped, says it plainly: the snow "had buried the rope and made it dangerous." |  |
| t04 |  | So four of them go back up. |  |
| t05 | NAME | Pam Dorjee. | NAME |
| t06 | NAME | Karma Gelje. | NAME |
| t07 | NAME | Pasang Nima. | NAME |
| t08 | NAME | Dawa Chettar. | ¶ |
| t09 |  | They climb to the top again. |  |
| t10 |  | They fix new ropes. |  |
| t11 |  | One line for going up. |  |
| t12 |  | One line for coming down. |  |
| t13 |  | On a summit day, the people who know these ropes best are rebuilding them. | BEAT 2 |
| t14 |  | Lower down, at Camp Three, one guide looks at the snow and keeps his team at Camp Three. | ¶ |
| t15 |  | But higher up, Nelson and Morrison keep climbing, with their Sherpa team. |  |
| t16 |  | At ten forty-two, by Morrison's account, they reach the true summit of Manaslu. |  |
| t17 |  | Their operator gave the time as eleven thirty. |  |
| t18 |  | Morrison called it "tough conditions." |  |
| t19 |  | Cold. Wind. |  |
| t20 |  | One experienced guide described this top as "a knife-edge corniced ridge with eight thousand feet of air below." | ¶ |
| t21 |  | She has the prize of the season under her boots. |  |
| t22 |  | Now she has to get down. |  |
| t23 |  | But how? | ¶ |

## 5. Decision point 2 · mood: dp2

| id | cue | text | after |
| --- | --- | --- | --- |
| k01 |  | There are only two ways off this peak. |  |
| k02 |  | They can clip into the brand-new ropes with their Sherpa team, walk down the ridge, and put their skis on lower down. |  |
| k03 |  | Or they can click into their skis right here, on the true summit. |  |
| k04 |  | Skiing from the very top is the whole point of this expedition. |  |
| k05 |  | And they have done it before. |  |
| k06 | QUOTE | Four years earlier, after skiing Lhotse, she said: "We put our skis on right on the summit. I was really nervous." |  |
| k07 |  | That same year, she spoke about what the fixed ropes on Everest take away from a climber. |  |
| k08 | WEF | [WEF CLIP 09:22.96–09:29.9] "…there are ropes the entire way. And those ropes eliminate that need and that reliance on a partner. You can do it all by yourself." | PAUSE |
| k09 |  | Today, those ropes are right at her boots. |  |
| k10 |  | Freshly laid. |  |
| k11 |  | Anchored in the snow. |  |
| k12 |  | Unclipping from them means trading a lifeline for two metal edges, on that same knife-edge ridge. | ¶ |
| k13 |  | Morrison later wrote down what happened next: | ~ |
| k14 | QUOTE | "We quickly transitioned from climbing to skiing in cold and wind, † with a plan to ski around the corner and regroup with our Sherpa team." |  |
| k15 | SLOW | He wrote: "I skied first, † and after a few turns Hilaree followed…" | HOLD 3 |

## 5b. The fall · mood: fall (slow, hushed; music out, room tone only)

| id | cue | text | after |
| --- | --- | --- | --- |
| f01 | SLOW | Morrison said she triggered a small avalanche as she followed him down. |  |
| f02 | SLOW | In his words: "She was swept off her feet and carried down a narrow snow slope down the south side… of the mountain." | PAUSE |
| f03 |  | He wrote that she fell over five thousand feet. | BEAT 2 |
| f04 | LOW | Hilaree Nelson does not survive the fall. | HOLD 2 |
| f05 |  | Only Morrison has given a full first-hand account. |  |
| f06 |  | And the first reports will not agree with him. | END |

## 6. Aftermath: the same hour · mood: samehour

| id | cue | text | after |
| --- | --- | --- | --- |
| h01 |  | But hers is not the only slope moving on Manaslu this morning. |  |
| h02 |  | At about the same time, more than a thousand metres below her, another slope breaks. |  |
| h03 |  | Here, between Camp Three and Camp Four, Sherpas and climbers are carrying loads up the mountain. |  |
| h04 |  | Most reports put the avalanche at about eleven thirty, but the police said eight in the morning, and one operator said afternoon. |  |
| h05 |  | More than thirteen people are swept away. |  |
| h06 |  | The climbers nearby start digging. |  |
| h07 |  | One of them digs out the Sherpa who climbs with him. | ¶ |
| h08 |  | At base camp, the Kathmandu Post finds an icefall doctor named Yukta Gurung. |  |
| h09 |  | He does not talk about bad luck. |  |
| h10 |  | He talks about weight. |  |
| h11 | QUOTE | He says: "It had snowed unceasingly for fifteen days." | ~ |
| h12 | QUOTE | "The area was covered in at least five to six feet of snow; the piled-up snow ultimately gave way." | ¶ |

## 6b. Anup Rai · mood: anup (plain, steady, weighted)

| id | cue | text | after |
| --- | --- | --- | --- |
| a01 |  | One of the people under the snow is Anup Rai. |  |
| a02 |  | He is thirty-four, from Sankhuwasabha, in eastern Nepal. |  |
| a03 |  | That May, he stood on top of Everest, for the fourth time. |  |
| a04 | QUOTE | A climber who knew him, Jost Kobusch, said: "We called him 'the smiling Buddha'… because nothing could make him sad." | ¶ |
| a05 |  | Helicopters are close. |  |
| a06 |  | Three of them, around base camp. |  |
| a07 |  | But the weather will not clear. |  |
| a08 |  | One helicopter tries to land at base camp. |  |
| a09 |  | It cannot. | ¶ |
| a10 |  | At four thirty-two that afternoon, the newspaper Kantipur publishes the words of the man who runs his company. |  |
| a11 | FLAT | "Anup is unconscious." | BEAT 2 |
| a12 | QUOTE | "We are preparing to rescue the injured as soon as the weather clears." | PAUSE |
| a13 |  | Anup Rai dies on the mountain. |  |
| a14 |  | The Everest Chronicle later reported that a flight permit had delayed the helicopters, and that he "died due to lack of timely rescue." |  |
| a15 |  | That is a newspaper's report, not an official finding. |  |
| a16 |  | For this work, he earned about three hundred and forty-five dollars a month. | ¶ |
| a17 |  | So two people died on Manaslu that day, in two separate accidents, probably within about an hour. |  |
| a18 |  | And one of them was nearly forgotten. |  |
| a19 | QUOTE | The climbing journalist Alan Arnette wrote: "Lost in the press is the death of thirty-four-year-old Anup Rai." | ¶ |
| z01 |  | Many people who hear this story ask one question first. |  |
| z02 |  | Why would an expert ski a slope like that at all? | MIDROLL |

## 6c. Lens break 2 · mood: lens

| id | cue | text | after |
| --- | --- | --- | --- |
| n01 |  | Part of the answer is simple: she was one of the best in the world at it. |  |
| n02 |  | But does skill keep you safe? |  |
| n03 |  | Researchers in the United States studied the Himalayan Database, almost twenty-four thousand climbers over forty years. |  |
| n04 |  | Experience helped climbers reach the top. |  |
| n05 |  | But a veteran of many climbs was no more and no less likely to die than someone on a first expedition. |  |
| n06 |  | The researchers suggest one reason: as climbers learn, they may choose harder goals. |  |
| n07 | QUOTE | In twenty nineteen, Nelson said something close to this: learning to control fear "allowed me to push myself deeper into adventures and deeper into harder objectives." |  |
| n08 |  | And one group is missing from that study: it left out the hired high-altitude workers, many of them Sherpas. |  |
| n09 |  | Their risk is not in those numbers. |  |
| n10 |  | Skill is real, and it makes hard things possible. |  |
| n11 |  | So the line of "too much" keeps moving. | END |

## 6d. The search · mood: sober

| id | cue | text | after |
| --- | --- | --- | --- |
| q01 |  | High on the mountain, Jim Morrison could not go down the face where she had fallen. |  |
| q02 | QUOTE | He wrote: "I did everything I could to locate her, but was unable to go down the face as I hoped to find her alive." |  |
| q03a |  | He skied down to base camp. |  |
| q03b |  | Their Sherpa team radioed the news, then waited at Camp Four, stuck above the broken slope. |  |
| q04 |  | And the first reports did not agree. |  |
| q05 |  | A crevasse, said one. |  |
| q06 |  | A ski that "skidded off," said her operator. |  |
| q07 |  | A small avalanche, said Morrison. |  |
| q08 |  | On the twenty-eighth, a pilot flew Morrison and a Sherpa search team high onto the mountain. |  |
| q09 |  | They found her. | PAUSE |
| q10 |  | She was cremated at Swayambhunath, here in Kathmandu. | END |

## 6e. What changed, and what didn't · mood: sober

| id | cue | text | after |
| --- | --- | --- | --- |
| w01 |  | But the mountain was not finished: on the second of October, another avalanche killed Dawa Chhiring Sherpa, between Camp One and Camp Two. |  |
| w02 |  | Of the four hundred and seven foreign climbers with permits that autumn, only seventy-seven reached the top. |  |
| w03 |  | Months later, Anup Rai's widow, Lalita Rai, told the Thomson Reuters Foundation: | ~ |
| w04 | QUOTE | "I don't have any income… my life is broken." | PAUSE |
| w05 |  | Later, a Nepali guide named Pur Bahadur "Yukta" Gurung, from Laprak, joined Jim Morrison's Everest project, | ~ |
| w06 |  | the North Face line Morrison finally skied in twenty twenty-five. |  |
| w07 |  | In twenty twenty-four, an avalanche broke his leg. |  |
| w08 | QUOTE | He said: "I thought I was dead. I survived luckily." |  |
| w09 |  | In July twenty twenty-six, he died in an avalanche on Broad Peak in Pakistan, with Nirmal Purja and eight others. |  |
| w10 |  | He was thirty-seven. | ¶ |
| w11 |  | And Manaslu? |  |
| w12 |  | In September twenty twenty-six, it was crowded again, and two climbers, Dhruba Jyoti Guha and Fursemba Sherpa, died in an avalanche at Camp Three. |  |
| w13 |  | This time, the outfitters closed the season, and four hundred and ninety-three permit holders went home. |  |
| w14 |  | Four years earlier, the season had gone on. | END |

## 7. Close: what would you have done? · mood: close (close-mic, slow, direct to the viewer)

| id | cue | text | after |
| --- | --- | --- | --- |
| x01 |  | Hilaree Nelson knew how to walk away from a mountain. |  |
| x02 |  | She had done it for years. |  |
| x03 |  | She did it on Manaslu on the twenty-second of September. |  |
| x04 |  | She once said that if you don't go up for the right reasons, the dangers multiply. | PAUSE |
| x05 |  | So forget how you know this morning ends. |  |
| x06 |  | Put yourself at Camp Three on the twenty-sixth of September. |  |
| x07 |  | Four days ago, your instincts told you this slope was too dangerous. |  |
| x08 |  | Today, the forecast looks better. |  |
| x09 |  | Fresh ropes are fixed to the top. |  |
| x10 |  | Almost every other team is climbing. |  |
| x11 |  | Your skis are strapped to your pack. |  |
| x12 |  | You can walk away. |  |
| x13 |  | Or you can go back up. | BEAT 2 |
| x14 | QUESTION | What would you have done? | HOLD 3 |
| e01 |  | Next on Decision Altitude: a flood, a school, and one decision. |  |
| e02 |  | Subscribe, so you're there for the next decision. | ¶ |

## 7b. Memorial · mood: memorial

| id | cue | text | after |
| --- | --- | --- | --- |
| o01 |  | Before we leave Manaslu, there is one last thing worth remembering. |  |
| o02 |  | Three people lost their lives on this mountain in the autumn of twenty twenty-two. | ¶ |
| o03 | NAME | Hilaree Nelson. | NAME |
| o04 | NAME | Anup Rai. | NAME |
| o05 | NAME | Dawa Chhiring Sherpa. | ¶ |
| o06 |  | Alongside them were the Nepali workers who carried the loads and fixed the lines twice in deep snow, | ~ |
| o07 |  | the climbers who dug others out of the avalanche, | ~ |
| o08 |  | and the pilots who flew in to bring people home. | PAUSE |
| o09 | WEF | [WEF CLIP 14:17.8–14:20.2 + 14:23.7–14:28.2] "There's a very, very, very fine line… between life and death, success and failure, risk and complacency." | HOLD 4 |

---

† comma added inside a long quote for breath only (the words are unchanged; the on-screen quote keeps the source punctuation).
