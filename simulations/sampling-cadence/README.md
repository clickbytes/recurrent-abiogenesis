# Sampling cadence and a recurring signal

With one observation on each of seven days, how does the hour of observation affect the chance of seeing a recurring signal once or seeing it twice?

## Run

```sh
python simulations/sampling-cadence/run.py
```

The script uses Python 3 and the standard library. The default [scenario](scenario.json) contains synthetic inputs. Pass another JSON file as a positional argument to change them. Time is measured in whole hours from the start of day one. Each schedule lists the elapsed hours of instantaneous observations.

## Assumptions

The signal recurs every 24 hours, with the same onset phase throughout the week. Within each period it is visible for two hours, including the onset and excluding the endpoint. All 24 integer onset phases are equally likely. Every observation during a visible hour detects the signal. The program enumerates the phases exactly. A second sighting is a second positive visit to the recurring signal.

## Expected output

| Synthetic schedule | Phases seen at least once (out of 24) | Phases seen at least twice (out of 24) | Total positive visits across all phases |
| --- | ---: | ---: | ---: |
| Same hour each day | 2 | 2 | 14 |
| One hour later each day | 8 | 6 | 14 |
| Three hours later each day | 14 | 0 | 14 |

Each visit can detect exactly two onset phases, so all schedules must give 7 × 2 = 14 positive visits summed across the 24 possibilities. Seven visits at the same hour repeatedly cover the same two phases. Advancing by three hours each day covers seven disjoint two-hour windows. That schedule gives the best chance of a first sighting among these three and no chance of a second within the week.

To apply this comparison to a field record, one would need time-stamped visits, an estimate of how long the observable signal lasts, evidence that its phase recurs, and a measure of how often the instrument detects it when present. The synthetic probabilities describe that observation schedule under the stated assumptions. They provide no field estimate of how frequently a signal arises or persists.
