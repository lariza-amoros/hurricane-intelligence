# Experimental Evaluation — Hurricane Fiona (2022)

The comparison scores the [baseline report](outputs/fiona_2022/baseline_report.md) and the [generated multi-agent report](outputs/fiona_2022/report_generated.md). The [final reviewed report](outputs/fiona_2022/report.md) includes manual corrections and was not used to calculate the experimental scores.

## Experimental Results

| Evaluation metric | Single agent | Multi-agent |
|---|---:|---:|
| LLM-driven execution time (seconds) | 12.92 | 62.40 |
| Number of agents | 1 | 3 |
| Agentic method calls | 1 | 4 |
| Incorrect numerical claims | 0 | 0 |
| Unsupported scientific claims | 6 | 3 |
| Report completeness (1–5) | 5 | 5 |
| Scientific accuracy (1–5) | 3 | 4 |

The table compares the reports in `outputs/fiona_2022`. The existing baseline was retained after verifying that the regenerated observations and metrics match its inputs. The baseline time measures report generation. The multi-agent time is the sum for the four LLM-driven methods. The complete multi-agent workflow took 62.72 seconds. Method counts describe the architecture. They do not measure provider requests.

I assessed distinct claims manually against the metrics, observations, and data assessment. Both reports contain all six required sections. Both agree with the recorded metrics and describe 324 hours as the time the system persisted. The multi-agent report's 5/5 self-assessment is distinct from the manual 4/5 in the table.

- **Single agent.** Six unsupported claims concerned a well-defined eye, major-hurricane intensity for about 50% of the track, comparisons with seasonal patterns and averages, widespread impacts, a correlation within an expected range, and agreement with post-storm impact assessments. The 16 major-hurricane observations do not establish the share of elapsed time at that intensity.
- **Multi-agent.** Three claims went beyond the evidence. The report characterized 931 hPa as typical of major hurricanes, suggested multiple coastal impacts from the landfall and intensity counts, and described intense periods as highly frequent without giving a comparison standard.

## Experimental Discussion

**1. Which architecture produced the more accurate report?**

The multi-agent report scored 4/5 versus 3/5 for the baseline. Both matched the supplied numerical metrics, and the multi-agent report made fewer unsupported claims.

**2. Which architecture executed faster?**

The single agent took 12.92 seconds. The four multi-agent methods took 62.40 seconds in total.

**3. Did the Review Agent provide measurable benefits?**

The multi-agent pipeline produced a more accurate report in this comparison. The review did not flag the three unsupported claims, which also appear in the final report. These results do not isolate the reviewer's contribution to the overall score.

**4. Did the multi-agent architecture introduce additional inaccuracies?**

The multi-agent report did not add numerical errors. It did add unsupported interpretations about central pressure and the frequency of intense periods. Its inference about coastal impacts was similar to one in the baseline report.

**5. Was the additional complexity justified?**

The multi-agent pipeline improved the manual score by one point and took about 49.48 seconds longer in its LLM-driven methods. That trade-off depends on the priority given to speed and on whether the report will receive an independent check.

**6. Would you recommend a single-agent or multi-agent architecture for this application?**

For this report, I would use the single agent with a human evidence check when speed is the priority. The multi-agent version produced fewer unsupported claims, but its review still required verification.

**7. How could you improve the reliability of the system?**

Compare numerical claims with the Python metrics and require direct evidence for interpretations involving impacts, climatology, or elapsed time at a given intensity.

**8. What are the limitations of drawing conclusions from a single hurricane investigation?**

A single investigation cannot establish consistent performance across different hurricanes. Additional experiments and repeated executions are necessary to evaluate reliability, accuracy, and scalability.
