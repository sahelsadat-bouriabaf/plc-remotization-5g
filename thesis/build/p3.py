from common import *
c="# Results\n\n"
c+="""This chapter reports what the experiments measured. Section 5.1 lists the experiments. Section 5.2 describes the delay of the emulated 5G link. Section 5.3 compares the classification with and without 5G. Section 5.4 evaluates the static classification during the run. Sections 5.5 and 5.6 evaluate the run-time monitor, and Section 5.7 summarizes the results and their limits.

## Experiments and data

All runs use five PLCs on the same machine, a calibration of 200 requests per task for each PLC in its own 60 s slot, and a run phase of 60 s in which all PLCs work at the same time. The channel controller changes the emulated path loss by at most 1 dB per second (Section 3.6). {T:exps} lists the experiments used in this chapter.

@table exps | Experiments evaluated in this chapter.
| Experiment | Setting | Runs | Purpose |
| E6 | No 5G, plain container network | 3 | Baseline |
| E7 (off) | 5G, static classification, no monitor | 10 | Misses of the static classification |
| F | 5G, static classification, 2, 3 and 5 PLCs | 6, 4, 2 | Number of PLCs |
| E7 (on) | 5G, monitor on, normal conditions | 2 | Monitor without an outage |
| E8 | 5G, 6 s outage in every run, monitor off and on | 2 + 2 | Monitor under an outage |

The miss rate of a run is the number of Class B requests that missed their deadline, divided by the number of Class B requests sent through the network. A request counts as missed when its answer arrives after the deadline or not at all. Test requests of the monitor are not counted. Earlier exploratory runs made while the testbed was being debugged, and two runs in which the monitor was off because of a stale software image (Section 4.9), are not used.

## Delay on the emulated 5G link

The classification depends on the delay of each task, so the delay is described first. {F:cal_p50_p99} shows the median and the 99th percentile of the round trip, from the calibration of every PLC in three runs on 5G. The median is between 145 and 535 ms. The 99th percentile is between about 0.7 and 2.5 s in most calibrations, and it is 5.6 s in one case. The distance between the two is large: the 99th percentile is three to twenty times the median. The round trip is therefore a heavy-tailed quantity, and the median is not a useful basis for a decision.

@fig cal_p50_p99 | Median and 99th percentile of the round-trip time in the calibration of each PLC, for three runs on 5G (logarithmic axis).

The round trip can be split into its parts with the timestamps of Section 4.2. {F:delay_split} shows the median uplink and downlink delay. The uplink is the larger part, with a median of 95 to 340 ms, and the downlink median is 32 to 155 ms. The remote PLC itself needs less than 0.2 ms per request, so the delay is almost entirely the radio link. The differences between the runs, for example the higher delay of run 2, are of the same order as the differences between path-loss values in {F:delay_vs_pl}, which suggests that they follow the position of the robot in the data set at the time of the calibration.

@fig delay_split | Median uplink and downlink delay in the calibration of each PLC, for the same three runs.

## The cost of 5G

The five emergency-stop tasks stay local because they are forced to Class A. Without 5G, 19 or 20 of the 25 tasks were classified as Class B in each of the three runs of E6, and the miss rate was 0.05% on average. With 5G, only 3 to 6 tasks per run qualified ({F:e6_vs_5g}, {T:e6table}).

@table e6table | Classification and misses without 5G (E6) and with 5G without a monitor (E7, off).
| Setting | Runs | Class B tasks per run | Class B requests per run | Miss rate |
| No 5G (E6) | 3 | 19, 20, 20 | 17,099 to 20,099 | 0.07%, 0.05%, 0.04% |
| 5G, no monitor (E7, off) | 10 | 3 to 6 | 540 to 1,558 | mean 7.3%, median 3.2% |

@fig e6_vs_5g | Left: tasks classified as Class B, out of 25, without 5G and with 5G. Right: share of Class B requests that missed their deadline.

The difference comes from the delay. A task is classified as Class B only if 1.2 times its p99 fits the deadline. With the deadlines of the five PLC profiles, this was true for the supervision tasks of plc4 and plc5 and for some slower tasks of plc2 and plc5. It was never true for plc1 and plc3, whose longest deadlines are 800 ms and 400 ms. Without 5G the round trip is far shorter. In the calibrations of the three E6 runs (75 task calibrations), the median round trip was 2.5 to 2.9 ms, of which the uplink took about 1.3 ms, the downlink about 1.2 ms and the remote PLC 0.04 to 0.05 ms. The p99 was between 6.5 and 12 ms in 65 of the 75 calibrations, with a median of 8.3 ms, and it was 35 to 57 ms in the five calibrations of plc1 in run 1 and 31 to 45 ms in those of plc2 in run 2, probably a short disturbance of the machine during these two slots. One of these values made motor_speed of plc1 Class A in run 1 (1.2 x 45.5 ms is above its deadline of 40 ms). The round trip on 5G is therefore about 50 to 200 times larger at the median, and the shortest deadline that still qualifies without 5G, 20 ms, is far below any deadline that qualifies on 5G.

The remote runs without 5G have a much larger number of requests, 17,099 to 20,099 per run against 540 to 1,558, because the Class B tasks include the fast tasks with periods of 10 to 100 ms. A miss rate of 0.05% in E6 therefore corresponds to 9 to 12 missed requests in about 20,000, and these few misses are not related to a link failure. They show the level of noise of the platform itself.

## Static classification on 5G

The classification gives few remote tasks on 5G, but even those are not safe. Ten runs with the same code and no monitor gave a mean miss rate of 7.3% (standard deviation 9.1%, median 3.2%). Six runs stayed at or below 3.6%, with a mean of 1.5%. Four runs were above 5%, up to 28.6% ({F:miss_per_run}, {T:static10}).

@fig miss_per_run | Miss rate of each of the ten runs of the static classification on 5G.

@table static10 | Ten runs of the static classification on 5G, without monitor.
| Run | Class B tasks | Class B requests | Missed | Miss rate |
| 1 | 4 | 660 | 0 | 0.0% |
| 2 | 4 | 840 | 102 | 12.1% |
| 3 | 4 | 1,140 | 168 | 14.7% |
| 4 | 4 | 1,139 | 92 | 8.1% |
| 5 | 4 | 660 | 18 | 2.7% |
| 6 | 3 | 1,014 | 21 | 2.1% |
| 7 | 5 | 960 | 35 | 3.6% |
| 8 | 6 | 1,558 | 445 | 28.6% |
| 9 | 3 | 540 | 0 | 0.0% |
| 10 | 3 | 540 | 3 | 0.6% |
| All | | 9,051 | 884 | 9.8% |

The runs with high miss rates had a short stall of the link inside the run phase. In run 8, one task missed 47% of its requests and another 37%. A stall can also fall inside a calibration: in one run the p99 of plc4 was 5.5 s, so all its tasks were classified as Class A, and in another the p99 of plc5 was 3.8 s. The classification of a task therefore depends on the moment of the calibration. A task that passed the calibration has no guarantee during the run, and a task that failed it may have been unlucky.

The runs with 2, 3 and 5 PLCs show the same behavior ({F:scaling}, {T:scalingtab}). The number of PLCs has no visible effect on the mean, because the stalls dominate the result and occur in a quarter or more of the runs. The runs with five PLCs, 12.0% on average, contain one stall run (24%) and one calm run (0%).

@table scalingtab | Miss rate by number of PLCs on 5G, static classification.
| PLCs | Runs | Mean miss rate | Runs above 5% |
| 2 | 6 | 4.9% | 1 |
| 3 | 4 | 1.4% | 0 |
| 5 | 2 | 12.0% | 1 |

@fig scaling | Miss rate of each run for 2, 3 and 5 PLCs. The orange line is the mean.

The calibration measures each PLC alone in its own slot, so it cannot show the effect of the other PLCs sending at the same time. [[A scaling test at a fixed path loss with 1, 2, 3 and 5 PLCs would separate this effect from the stalls; it was not done.]] The data of this chapter cannot exclude a small load effect, but they show that it is smaller than the effect of the stalls.

## The run-time monitor under an outage

Stalls are too rare and too irregular to compare the monitor on natural runs, so every E8 run cuts the link for 6 s, 20 s after the start of the run phase (Section 4.7). The cut is the same in every run. Each setting was run twice. {T:e8table} gives the result.

@table e8table | Effect of a 6 s outage with the monitor off and on (E8).
| Monitor | Run | Class B requests | Missed | Miss rate | Worst task | Switches to local |
| Off | 1 | 659 | 167 | 25.3% | 34.2% | 0 |
| Off | 2 | 960 | 285 | 29.7% | 50.3% | 0 |
| On | 1 | 344 | 0 | 0.0% | 0.0% | 6 |
| On | 2 | 258 | 17 | 6.6% | 8.6% | 10 |

Without the monitor the mean miss rate was 27.5%, with it 3.3%, a reduction of 88% ({F:e8_effect}). Summing the requests of the two runs gives the same picture: 452 misses in 1,619 requests (27.9%) without the monitor, and 17 misses in 602 requests (2.8%) with it. The two groups do not overlap.

@fig e8_effect | Left: miss rate in the four E8 runs. Right: number of Class B requests sent through 5G. The monitor lowers the misses and the number of requests sent.

The monitor is paid for with remote execution. With the monitor on, the Class B tasks of plc4 and plc5 ran locally for 32% to 39% of their activations in run 1 and 50% to 56% in run 2, which is 19 to 34 s of the 60 s run phase. The number of requests sent through 5G fell from 659 and 960 to 344 and 258.

The event logs show why the local time is longer than the outage ({F:e8_timeline}). In run 1 the monitor detected the stall 1.5 s after the last answer. It took the tasks back to remote execution after two good tests about 6 s later, and had to move them to local again 7 s after that, because the link stalled a second time. The tasks were finally remote again about 31 s after the first detection, although the cut lasted 6 s. In run 2 the same happened three times within about 50 s. The most likely cause is the recovery of the connections and queues after the dropped packets, but this was not measured. The 6.6% misses in run 2 happened in a run with three stall episodes, where the monitor returned to remote execution twice before the link was stable. A longer hold time or more test requests before returning would reduce this, at the price of more local execution.

@fig e8_timeline | State of the monitored tasks over time in the two E8 runs with the monitor, relative to the first detection of the outage. The tasks switch several times before the link is stable.

## The monitor under normal conditions

Without an outage (E7, on), the monitor is not distinguishable from the static classification. In two runs the miss rates were 2.4% (11 of 462) and 1.7% (8 of 476), with 3 switches per run, against a mean of 1.5% for the six calm runs without the monitor. Both are within the range of the calm runs (0% to 3.6%), so the data give no evidence of a benefit or of a harm in calm conditions.

## Summary and limits

@table summary | Answers of the experiments to the main questions.
| Question | Result |
| How much can be remote without 5G? | 19 to 20 of 25 tasks, 0.05% misses |
| How much can be remote on 5G? | 3 to 6 tasks per run, only the slow supervision and counting tasks |
| Does the calibration guarantee the deadlines? | No: 4 of 10 runs above 5% misses, up to 28.6% |
| What does the monitor do under a 6 s outage? | Misses fall from 27.5% to 3.3% |
| What does the monitor cost? | 32% to 56% of the activations of the Class B tasks ran locally in the outage runs |

The results have limits that the discussion in Chapter 6 takes into account.
"""
c+="\n".join(l for l in S('5.5').split("\n") if l.startswith("- "))
c+="\n"
out('05_ch5',c)
