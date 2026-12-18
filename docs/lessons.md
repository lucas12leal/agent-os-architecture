# Lessons from failures

Most of the design came from things that broke. These failures changed how I run the system; each section ends with the change.

## 1. A missed weekly run leaves two weeks of stale context

The session feeder ran once a week. One failed Sunday meant two weeks of stale context.

**Now:** it checks every day and imports only when the last import is 6+ days old. A failure retries the next morning.

## 2. A green light that watched the wrong thing

An early health check read a log file and reported green while the feeder was down.

**Now:** the feeder is measured by a marker that only moves when an import finishes clean. The health check reads the marker, not the log.

## 3. A backup that nobody watched

Project memory gets a nightly encrypted copy. For about four weeks it failed every night: once the memory folders got their own git, the copy step hit read-only git object files and crashed with a permission error. The job that runs the copy still exited 0, so nothing flagged it.

**Now:** the copy skips git objects it already has, one failing folder no longer stops the others, and the systems panel checks the date of the newest encrypted copy. I also opened a recent copy and compared it with the source file by file, because "the job exited 0" is not proof of a backup.

## 4. Written questions and real questions picked different winners

I wrote 36 test questions for the vault search, and pure embeddings won clearly. Then I mined 79 real questions from my session transcripts (each one paired with the page the session opened next), and the ranking flipped: a hybrid with keyword search and a boost for the named person or company won. In real use I ask about people and companies by name, and keyword search holds on to names that embeddings blur.

**Now:** the live recipe is the one that won on real questions. The written set stays as a regression test.

## 5. A search trigger that added unrelated pages

The first search hook injected pages on 11.8% of my messages, mostly because they contained the word "link". In a labeled sample of 40 of those messages, only 9 were real lookups; the rest put unrelated pages in front of the model.

**Now:** a narrower trigger, checked on the same labeled sample for both missed lookups and false positives before it went live. The hook logs that it fired, never the question.

## 6. Generated sandbox profiles grew past a macOS limit

Each night the agents' permission policies become Codex sandbox profiles. The translator expanded file-name patterns into the list of matching files, and the list grew every day. On 2026-12-16 one profile crossed the macOS sandbox limit (518 rules for that profile) and most profiles failed validation. The log only said the test got no answer.

**Now:** patterns stay patterns inside the profile, so the size no longer grows with my files. A compile failure gets a clear error, and if validation fails the last validated profile is restored. Before the change went live, a parity test checked that every path denied before was still denied.

## The pattern

Almost every fix above has the same shape: measure the real thing (the marker, the restored file, the real question, the compiled profile), fail loudly, and keep the last good state when something breaks.
