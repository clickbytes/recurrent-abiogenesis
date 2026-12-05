---
id: "12.2"
kind: clue
thread: T-12
certainty: A
discriminates: 1
strength: S2
status: recorded
statement: found in part
introduced: v1.7-or-earlier
cites: [zheludev2024, obeliskhotspring2026]
sources:
  - "Zheludev et al. 2024"
  - "Urayama et al. 2026"
---

## What was observed

A subset of obelisks encodes specific variants of the type-III hammerhead ribozyme, ~~in both polarities, while sharing no detectable similarity with viroids or any other known agent.~~ **Corrected in version 5.202 (task T-0337), against the full text:** `zheludev2024` finds that "some Obelisks appear to include a bidirectional pair" of these ribozymes; the hot-spring paper says most lie on the strand complementary to the Oblin-1 strand and only a few on the sense strand. That the subset shares no similarity with viroids is stated of obelisks as a class (no detectable similarity to known biological agents), not of this subset in a sentence.

## How it reads under the hypothesis

The same motif appears in unrelated replicator classes, which is what repeated independent acquisition would look like (`independent:detection`: no link found, none excluded).

## The standard explanation

Convergent acquisition of a simple motif, or inheritance from a shared subviral ancestor too distant to detect.

**[Added under task T-0362.]** *Sense note (task T-0362): "inheritance" here is ambiguous between `heredity:sequence` and `heredity:composition`; see [VOCABULARY.md](../docs/VOCABULARY.md).*

## Grade

Certainty **A**: undisputed in the literature. Discriminating power **1**: both views predict it but predict different further consequences.

## Against the source

Compared in version 5.24 with the abstract of `zheludev2024`, retrieved for this comparison. Found: "A subset of obelisks includes a variant hammerhead self-cleaving ribozyme", and no detectable similarity to known agents. Not in the abstract: that the variants are of type III, and that they occur in both polarities. **Version 5.169:** read in the author's manuscript of the Cell article (PMC11949080). Of type III: found, as hits to the Rfam model RF00008 that "slightly differed" from it, so that the authors built a model of their own. Of both polarities: found for some obelisks only, "a bidirectional pair". The statement is therefore still *found in part*.

## What would end it

It ends if the hammerheads of obelisks and of viroids are shown related by descent, by a likeness that is nested (question Q-038). Otherwise it stays as convergence on a motif small enough to be found twice.

**Version 5.165:** the test of question Q-038, a second method, found the likeness inside eight of ten self-cleaving ribozyme families nested at the level read. It reads each family by itself, so it does not meet the ender above, which asks about the hammerheads of obelisks and of viroids together. Whether the type III hammerhead family holds the sequences of both has not been looked at. **Version 5.166:** it was looked at. The seed of that family holds 82 members from old GenBank accessions, from before obelisks were reported, and three of unknown origin; by the accessions it holds no obelisk, so the test of version 5.165 is not a test of this clue's pair.

**[Added under task T-0362.]** *Sense note (task T-0362): "origin" here is ambiguous between `origin:provenance` and `origin:lineage`; see [VOCABULARY.md](../docs/VOCABULARY.md).*

**Read in full on 3 December 2026 (task T-0209; a marking pass that does not correct).** `zheludev2024` and the hot-spring paper read in full: a type III hammerhead ribozyme variant (ObV-HHR3) in 339 obelisks, a bidirectional pair in some; the hot-spring paper says most sit on the strand complementary to the Oblin-1 strand and 'only a few' are on the sense strand, so **'both polarities' holds for some obelisks only,** and that the subset has no similarity to viroids or any known agent is not stated in a sentence (the nearest: elements 'might have been overlooked due to a lack of detectable similarity to known viroids'). The mark stays *found in part*.
