# Independent assessment of the steps classification

The standalone reviewer packet is [worksheet.md](steps/worksheet.md). Hand off only that file. It has the definitions, primary-source links and empty fields and can be completed without this repository. Do not send the article, source records or [author key](steps-author-key.md) before the completed worksheet is returned. The packet has been prepared, not sent.

After return, retain the original independent worksheet and compare it with the key by case ID. Record disagreements on the unit of observation, stage, evidence and missing measurement instead of treating agreement as a requirement. Check that both article SHA-256 values match the assembled article (UTF-8 with LF line endings). Preserve the reviewer's original four answers. For every disagreement record the case ID, field, two readings, source location, author decision and resulting article change. Record explicitly if no text changes. The [candidate list](reviewer-candidates.md) is for the compiling author.

Regenerate both after editing the article's Q-036 case table or its review inputs.

```text
python life.py grader --steps --write
python tools/test_grader.py
```

`python life.py grader --steps` prints only the worksheet. Adding `--key` prints only the authors' key. Omitting `--steps` retains the separate register-grading workflow.
