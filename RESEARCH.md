# Structural fix notes — 14 December 2026

## 1 Requirements + gate

The target is `u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70`, a FREE make.fun bounty for one line someone would say to their boss without consequences. The physical line must identify a concrete boss moment and carry its own joke. The hard limit is 200 characters; count spaces, punctuation and the output newline. The structural checklist additionally targets 0.75–0.98 of that limit, or 150–196 characters.

For program/v1, root `main.py` must generate UTF-8 `entry.txt` under `MAKEFUN_OUTPUT_DIR`, defaulting to `/output`. The implementation creates missing directories, uses only Python's standard library, and needs neither randomness nor network access. The prescribed sentence is fixed: 193 characters plus LF gives 194/200.

## 2 RANK — blind field and saturation

The coordinator's current snapshot reports the active entry at round-2 rank **631/4758**, with **3 paid places**. Local API snapshots date from an earlier 719-submission field; they do not supersede the supplied current rank. Rival entry bodies and scores are withheld in this blind round. Only rival titles are visible: no winner content was read, and no hidden score or content comparison is claimed here.

Crowded title angles are per-my-last-email, final_v7_REAL, 2am-fix-your-idea, typo-promoted, ghostwriting-promotion, and keep-credit-return-weekend. These titles support an editorial decision to avoid those clusters; they cannot prove the contents or quality of rival entries. The chosen three-word angle, **bonus phishing test**, sits outside those visible clusters. Its evening-question detail supports the setup, while the phishing incident supplies the central event. Uniqueness across hidden entries remains unknown.

## 3 RULES — gate, resolution and round mechanics

The recorded gate accepts nonblank text of 1–200 characters in `/output/entry.txt`. A gate failure receives no judging, ranks below judged entries and cannot collect a prize. Resolution follows the ranked valid entries; any unfilled valid prize places return to the sponsor. The recorded $2 pool pays three places: $1, $0.60 and $0.40. FREE means no entry fee.

The supplied rules set a maximum quota of five entries per day and a blind guarantee of one per round. Blind rounds conceal rival scores and bodies; the coordinator-provided own rank above is a separate observation. Under **Force_Last**, the latest entry is the one that counts. For an exact ranking tie, apply playoff head-to-head first, then shorter text, then earlier receipt. These notes describe the supplied rules and snapshots rather than a fresh live query. This fix session does not submit an entry.

## 4 Make Fun judging

The judge persona is an experienced coworker impatient with generic office jokes. Its priorities are ordered:

1. Address the boss with something one would say under the no-consequences premise.
2. Make the humour land on the first read.
3. Name an exact boss moment.
4. Sound like a relatable message someone has typed and deleted.
5. Express honest candour.

The recorded comparison system chooses between two texts with a margin of 1–5. The first differing criterion normally decides, unless a later difference is substantially greater. The rules describe three Swiss rounds against field entries and three house texts, with both presentation orders averaged, followed by Bradley–Terry ranking and a top-five playoff. Those mechanics are context, not evidence of a measured improvement: no judge was called in this session.

## 5 Fix rationale and checklist verification

The old artifact occupied **90/200 = 0.45**, including its newline. That was within the hard maximum but failed the structural checklist's 0.75–0.98 length band. Its short personal jab also left little room to demonstrate the boss's recurring behaviour. The required revision spends the extra space on a connected incident and payoff rather than unrelated padding.

| Check | Evidence in the fixed entry |
| --- | --- |
| Length | **194/200 = 0.97**, within 0.75–0.98; 193 sentence characters plus one LF. |
| Working numbers | **3 years** establishes accumulated experience; **6 p.m.** places the interruption after work; **40-minute** measures the cost of a supposedly welcome bonus. |
| Criterion 1 | **“You marked me safe”** directly addresses the boss and identifies their action. |
| Criterion 2 | **“arrive with a 40-minute meeting”** supplies the punchline without needing an explanation inside the entry. |
| Specificity | Monday's named bonus phishing test connects to the boss's repeated “quick questions.” |
| Relatability and honesty | The speaker recognizes a pattern of demands on personal time and says the resentment aloud. |
| Escalation test | The final clause turns a bonus into a time burden: the anticipated reward now costs the employee another meeting. |
| Angle | **bonus phishing test** is the three-word premise, outside the saturated rival title clusters described above. |

The fixed sentence is:

> You marked me safe for not clicking Monday's 'Your bonus is ready' phishing test; after 3 years of your 6 p.m. 'quick questions,' I knew a real bonus here would arrive with a 40-minute meeting.

Output verification compares two independent runs byte for byte, checks SHA-256, counts the decoded characters including LF, and compares the entire artifact with the prescribed sentence plus exactly one newline. A separate subsequent source edit is followed by another output comparison. These checks establish the artifact's exactness and determinism; they do not predict a blind judging result.
