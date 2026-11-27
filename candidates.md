# Two-Sentence Horror — candidate workshop

Competition: u-suroto-two-sentence-horror-acea9253 (make.fun Mini, $2, winner takes the pool)
Gate: /output/entry.txt must be UTF-8, 1–400 characters, exactly two sentences.
Judge brief (from RULES.txt): a hard-to-frighten horror editor; criteria in order —
(1) genuinely frightening, (2) sentence 2 turns/reveals so sentence 1 reads worse the
second time, (3) horror implied, not explained, (4) precise, concrete prose, every word
earning its place, (5) original, not a familiar twist retold. Restraint over shock.

Scoring below: N = setup normality, T = twist force, S = specificity, A = lingering
aftertaste, each /5, total /20. Character counts are exact (Python len, unicode points).

## Candidates

1. **Memory** (154 chars) — 17/20 (N5 T4 S3 A5)
   "Since the accident, my wife has no memory of our wedding, so I tell her the story every night. Last night she corrected a detail I have never told anyone."
   Quiet and original: if she remembers nothing, who corrected him — and how did it know the true detail?

2. **Identity / voice, child** (239 chars, v1) — 19/20 (N5 T5 S4 A5)
   "My young son sleepwalks, so I tied a small bell to his bedroom door to wake me whenever he wanders in the night. Last night the bell rang at three in the morning, and from inside his room I heard my own voice call out, 'He's not out here.'"
   The bell does its job — and the thing inside the room answers in the narrator's own voice, lying about where the boy is. On re-read, sentence 1's whole safety device becomes the alarm that tells you it is already too late.

3. **Technology / recording** (184 chars) — 16/20 (N4 T4 S4 A4)
   "Since my wife died, I fall asleep to the recording of her reading our daughter a bedtime story. Last night it stopped mid-sentence, and she whispered, 'He's standing behind you again.'"
   "Again" carries it, but a recording that speaks is a more familiar device.

4. **Time** (116 chars) — 14/20 (N4 T3 S3 A4)
   "My grandfather's clock has struck thirteen at midnight every night since the funeral. Last night it struck fourteen."
   Elegant escalation, but the striking-thirteen clock is a known trope (criterion 5).

5. **Being watched** (168 chars) — 15/20 (N5 T3 S4 A3)
   "Every night at 11:47 the streetlamp across the road flickers twice, and lately I've been flickering my porch light back, as a joke. Last night it flickered three times."
   Charming, more eerie than frightening.

6. **The body** (193 chars) — 17/20 (N5 T4 S5 A3)
   "My dentist counted my teeth, counted them again, and asked if I'd had any work done abroad. On the X-ray he showed me, one of my molars has a small, neat bite taken out of it — from the inside."
   The most specific image of the set; the aftertaste is more puzzling than dreadful.

7. **Children / imaginary friend** (199 chars) — 17/20 (N5 T4 S4 A4)
   "My daughter's imaginary friend has a name, a favorite food, and his own chair at our table. Yesterday she told me he doesn't like sharing, and this morning she asked why the baby doesn't cry anymore."
   Strong, but the silent baby edges toward the explained.

8. **Technology / monitor** (178 chars) — 17/20 (N5 T4 S4 A4)
   "The baby monitor lets me hear my son breathing from anywhere in the house. Last night, underneath his breathing, I heard a second one — slower, and much closer to the microphone."
   "Closer to the microphone" is a fine concrete detail; second-breathing is a well-worn mechanism.

9. **Work** (153 chars) — 15/20 (N5 T3 S4 A3)
   "I am the only janitor on the night shift, and I empty the same twelve bins every night. Last night there were thirteen, and the extra one was still warm."
   A good uncanny detail, low dread ceiling.

10. **Place / ghost** (188 chars) — 14/20 (N4 T3 S4 A3)
    "My neighbor waters his lawn at dawn every day, whistling the same tune. The house burned down in June, but this morning the lawn was wet, and the whistling came from the blackened kitchen."
    Competent, but the dead-neighbor ghost is familiar.

11. **Stranger / fate** (185 chars) — 15/20 (N5 T3 S4 A3)
    "The man in my building holds the elevator for me every morning and asks, 'Going down?' whatever button I press. Today I pressed the top floor, and he smiled and said, 'Not today, then.'"
    Witty menace; fright is mild.

12. **Animal** (178 chars) — 16/20 (N5 T3 S4 A4)
    "Our dog barks at the same corner of the kitchen every night at nine, at nothing any of us can see. Last night she stopped mid-bark, wagged her tail, and rolled over to be petted."
    The dog recognizing the unseen thing is a lovely turn; more melancholy than scary.

## Winner

**#2 (the bell).** It is the only candidate that maxes twist force and aftertaste
together: the safety device works perfectly and that is the horror — the bell rings,
the parent wakes, and something already inside the room, wearing the parent's voice,
calmly lies about the child. Nothing is explained, no prop is a cliché, and sentence 1
gets worse on every re-read (whose voice has been answering the boy on other nights?).

## Runner-up

**#1 (the wedding story)** — the most original mechanism in the set and the quietest;
it loses only on immediate fright (criterion 1 outranks originality in the brief).

## Revision pass (v1 → v2, winner only)

v1 (239 chars) was wordy against judge criterion 4 — "young son", "small bell",
"bedroom door", "whenever he wanders in the night", "call out" all pad. v2 compresses
to the load-bearing words, drops the clock time entirely (a written-out "3 a.m." also
risks abbreviation periods confusing a sentence count), and keeps the turn word-for-word
where it matters:

**v2 (final entry):**
"My son sleepwalks, so I tied a bell to his door to wake me when he wanders. Last night the bell rang, and from inside his room my own voice said, 'He's not out here.'"
(Quotes above are typographic; the program writes Unicode curly quotes — see main.py.
Exact character count is printed by the test run and recorded in README.md.)
