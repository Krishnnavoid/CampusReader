# What changed when the model saw more evidence?

**Three passages yielded six more complete answers on the same 25 practice questions, at an extra 1.26 seconds per question on average.** The assistant still guessed on three of the five absent-answer questions. Keep an adviser in the loop during a pilot.

| Measure | Before · one retrieved passage | After · three retrieved passages |
| --- | ---: | ---: |
| Complete and correct | 10/25 (40%) | 16/25 (64%) |
| Easy | 4/10 | 7/10 |
| Hard | 4/10 | 7/10 |
| Correctly declined on absent answers | 2/5 | 2/5 |
| Answers containing an unsupported claim | 11/25 (44%) | 8/25 (32%) |
| Mean wall-clock seconds per question | 1.91 | 3.17 |
| Highest sampled combined resident memory | 531.1 MiB | 553.6 MiB |

Both runs used the same model, CPU runtime, prompt, chunking, decoding parameters, question order and document. Each request started a new model process. Wall-clock time includes retrieval, process startup and generation. It excludes one-time construction of the index. Memory is the Python and inference processes’ combined working set sampled every 50 ms. OS caching, run order and background workload can affect timing. One pass per setting gives a preliminary comparison.

**Grading.** Codex drafted the practice questions, then reviewed the recorded answers against the references and retrieved text. A complete answer earns 1 point. An incomplete answer, wrong answer or refusal on an answerable question earns 0. For a question outside the document, an explicit statement that the evidence is missing earns 1. The separate unsupported flag marks a factual assertion the supplied passages cannot justify as an answer to that question. An incomplete answer can receive 0 for accuracy and 0 for unsupported claims. No independent human review has been recorded. See evaluation.csv for the full evidence behind every row.

## Three failures worth demonstrating

1. **A target became an observed statistic (Q24).** Asked for the measured 2026 higher-education enrolment ratio, both versions answered 100%. The passages concern a target for a different education stage. A registrar repeating this answer would misstate the policy. Next, require the generated answer’s year, population and measurement type to match a single cited sentence. Test the rule against observed values and future targets.
2. **The assistant invented a contact (Q22).** Both settings returned an email placeholder for the chair of PARAKH. No excerpt supplies an address. For contact and fee lookups, return a value only when it appears literally in the relevant evidence. Test with a mix of present and absent contact details.
3. **A degree requirement was borrowed from another programme (Q17).** With three passages the assistant said the four-year research degree requires a second year dedicated to research. The policy describes a rigorous research project in the major area. The relevant paragraph crosses a page boundary. Reconstruct numbered policy paragraphs across pages, retain both page numbers, and rerun Q17 alongside new questions about the adjacent master’s rules.

**Positive case.** On Q18 the one-passage run stopped at the first half of the progress-card paragraph. The three-passage run also received its continuation on PDF page 19 and identified both self-assessment and peer assessment. That is a concrete reason to preserve page numbers even if future retrieval joins passages across pages.
