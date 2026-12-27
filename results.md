# One-passage accuracy on NEP 2020

The original one-passage assistant answered 10 of 25 questions correctly. Increasing the local Qwen2.5 model from 0.5B to 1.5B raised the score to 16. Keeping that model and increasing the maximum passage length from 110 to 256 words raised the score to 18. The last row below evaluates Phi using the same 256-word retrieval setting.

| Model | Max words per passage | Passages | Correct | Easy | Hard | Correctly declined | Unsupported | Mean seconds | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-0.5B-Instruct | 110 | 1 | 10/25 | 8/10 | 1/10 | 1/5 | 10/25 | 1.98 | 533.2 |
| Qwen2.5-0.5B-Instruct | 110 | 3 | 12/25 | 9/10 | 2/10 | 1/5 | 9/25 | 3.34 | 553.7 |
| | Qwen2.5-1.5B-Instruct | 110 | 1 | 16/25 | 8/10 | 4/10 | 4/5 | 6/25 | 3.90 | 1709.6 |
 | 110 | 1 | 16/25 | 8/10 | 4/10 | 4/5 | 6/25 | 3.90 | 1709.6 |
| | Qwen2.5-1.5B-Instruct | 110 | 1 | 16/25 | 8/10 | 4/10 | 4/5 | 6/25 | 3.90 | 1709.6 |
 | 256 | 1 | 18/25 | 8/10 | 6/10 | 4/5 | 5/25 | 4.58 | 1732.1 |
| Phi-3.5 Mini (3.8B) | 256 | 1 | 19/25 | 8/10 | 6/10 | 5/5 | 4/25 | 13.27 | 4349.9 |

The first two rows preserve the original passage-count comparison. Comparing rows one and three isolates model size with identical retrieved text on all 25 questions. Comparing rows three and four isolates the passage length limit. Longer passages can change both the BM25 ranking and which sentences reach the model. All one-passage runs passed exactly one contiguous excerpt to the model. The prompt, decoding settings, CPU thread count, document, questions and references stayed fixed.

## Phi-3.5 Mini versus Qwen2.5-1.5B

Phi answered 19 of 25 questions correctly with one passage, compared with 18 for Qwen. Both models received the identical excerpt for each question. Each used its own chat template. All other evaluation settings were shared. Phi is the default for this accuracy-focused version. Its 3.8 billion parameters fit the assignment limit. [Microsoft model card](https://huggingface.co/microsoft/Phi-3.5-mini-instruct)

Phi gained credit on Q14 (the type and location of the institution) and Q25 (the missing exam date). It lost credit on Q16 for omitting nearby lower-grade schools. Both models scored 6/10 on the hard questions. Phi declined all five unanswerable questions. The 19/25 result is a development-set measurement; the one-answer margin needs checking on fresh questions.

**Three issues in the selected model.** On Q8 it still confuses a planning date with a completion target. On Q11 it misapplies a numerical threshold. On Q17 it identifies the correct assessment skills and then wrongly says the excerpt fails to specify them. A next test could require an exact action and date pair, independently verify numeric comparisons, and check answers for contradictory caveats.

## Where the Qwen gains came from

The larger model correctly declined four of the five unavailable facts. The original model declined one. It also correctly mapped the three open-school levels to their corresponding grades (Q20). Raising the passage limit helped with two multipart questions. For Q13, the longer excerpt contained both the test frequency and who decides whether a university uses the assessment. For Q15, the longer-passage index retrieved the paragraph connecting breakfast to classroom learning and naming alternative foods.

## Three failures from the Qwen 1.5B run

- **Q8, institutional deadline.** The assistant chose the 2030 planning milestone even though its passage gave 2040 for the institutional goal. A follow-up test could require the answer to quote the action attached to each candidate year.
- **Q11, pupil–teacher ratio.** It found both thresholds but incorrectly concluded that 28 fails the general limit of under 30. An explicit numeric comparison would address this error. Test it on ratios just below, at and just above each boundary.
- **Q25, examination date.** The answer repeated the premise of a nationwide 2027 examination. The document gives the school grades assessed and supplies no such calendar. Test a date-verification step on a mix of stated dates and missing dates.

## Measurement and grading

Each row in evaluation.csv includes the recorded answer, the text the model saw, the expected answer, elapsed time, sampled memory, scores and a grading note. Codex applied the original rubric. A complete and substantively correct answer earns one point; missing a material part earns zero. For an absent answer, the response must acknowledge that the requested information is unavailable. A separate flag records a material factual assertion that the excerpt cannot justify in context.

Timings include retrieval, CPU model launch and generation for each question. Memory is the maximum combined resident memory observed for the Python process and its inference child at approximately 50 ms intervals. Each configuration was timed once. These 25 AI-assisted questions were used during development. Accuracy on fresh questions remains unmeasured.
