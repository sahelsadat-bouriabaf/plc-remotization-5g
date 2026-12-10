# Appendices

## Appendix A: Tasks and deadlines

@table tasks | Deadlines in milliseconds of the 25 tasks. The emergency stop is always Class A.
| PLC | Scale | emergency_stop | motor_speed | conveyor_seq | batch_counter | supervision |
| plc1 | 1 | 10 | 40 | 150 | 300 | 800 |
| plc2 | 2 | 20 | 80 | 300 | 600 | 1,600 |
| plc3 | 0.5 | 5 | 20 | 75 | 150 | 400 |
| plc4 | 4 | 40 | 160 | 600 | 1,200 | 3,200 |
| plc5 | 8 | 80 | 320 | 1,200 | 2,400 | 6,400 |

## Appendix B: Configuration of the experiments

@table env | Switches and parameters of an experiment.
| Name | Meaning | Value used |
| MONITOR | Run-time monitor on (1) or off (0) | 0 or 1 |
| NO5G | Use the plain container network without the tunnel | 1 in E6 only |
| INJECT_S | Duration of the artificial outage in seconds | 6 in E8 |
| MON_K | Consecutive misses before going local | 3 |
| MON_STALL_S | Seconds without any answer before going local | 1.5 |
| MON_PROBE_S | Seconds between test requests in local state | 3 |
| MON_PROBE_OK | On-time test requests before returning | 2 |
| RATE_LIMIT | Maximum path-loss change in dB per second | 1 |

The experiments were started with the commands below. The script builds the container images, calibrates the PLCs in separate slots, runs the common phase, collects the files and writes a configuration file. The infrastructure script starts the gNB, the UE, the tunnel, the route to the broker and the channel controller.

@code
# 5G side, in its own terminal
RATE_LIMIT=1 bash ~/infra.sh

# E7, static classification, 10 runs of 5 PLCs
bash run_experiments.sh E7_off 10 5

# E7, monitor on
MONITOR=1 bash run_experiments.sh E7_on 2 5

# E8, 6 s outage, monitor off and on
INJECT_S=6 bash run_experiments.sh E8_off 2 5
INJECT_S=6 MONITOR=1 bash run_experiments.sh E8_on 2 5

# E6, baseline, only with the 5G side switched off
NO5G=1 bash run_experiments.sh E6_no5g 3 5

# summary of all runs and the table of the thesis
python3 thesis_summary.py results_all
@end

## Appendix C: Decision rules

@code
classify(task):
    if task.forced_class is set:
        return task.forced_class
    answered = calibration requests with an answer
    if 1 - len(answered) / calibration_requests > 0.05:
        return A            # too many losses
    p99 = percentile(round trips of answered, 99)
    if 1.2 * p99 <= task.deadline:
        return B
    return A                # p99 too high
@end

@code
# monitor for one Class B task, evaluated at every tick
state REMOTE:
    on answer:      if late: misses += 1 else: misses = 0
    on tick:        if misses >= K:                      go LOCAL
                    if requests are waiting and
                       now - last_answer >= T_stall:     go LOCAL
state LOCAL:
    every activation:  execute the task on the local PLC
    every T_probe:     send one test request through 5G
    on test answer:    if on time: ok += 1 else: ok = 0
                       if ok >= P:                       go REMOTE
@end

## Appendix D: Result files

For every run the experiment script writes the following files in a separate folder, which also holds the configuration file of the run.
- calibration file of each PLC: for every task the deadline, the median, the p99 and the jitter of the round trip, the medians of uplink, remote time and downlink, the loss, the class and the reason of the class;
- file of the raw calibration samples of each PLC;
- run file of each PLC: one row per Class B request with the timestamps, the round trip, the split of the delay, the deadline and the outcome;
- monitor file of each PLC, with the changes of state of every task and their reason (only when the monitor is on);
- configuration file with the values of MONITOR, NO5G, INJECT_S and the list of PLCs;
- log of the channel controller with the applied path loss.

The script thesis_summary.py reads all run folders and writes a table with one row per run and the mean and standard deviation per experiment, and the file thesis_table.csv from which the tables of Chapter 5 were taken.

## Appendix E: Message formats

A request and an answer are JSON messages. The following examples show the fields. The values are illustrative and are not taken from a run.

@code
request (local PLC -> shared queue plc_B_requests):
{
  "plc": "plc4",
  "task": "supervision",
  "seq": 1042,
  "t1": 1764931200.123456,
  "calibration": false,
  "inputs": { "temperature": 66.2 }
}

answer (remote PLC -> queue plc_B_responses.plc4):
{
  "plc": "plc4",
  "task": "supervision",
  "seq": 1042,
  "t1": 1764931200.123456,
  "t2": 1764931200.412210,
  "t4": 1764931200.412260,
  "t5": 1764931200.412301,
  "outputs": { "alarm": false }
}
@end

The time t8 is not part of the answer. It is taken by the receive thread of the local PLC when the answer arrives. The test requests of the monitor have the same format as normal requests and are recognized by the local PLC through the sequence number that it keeps in its list of open requests.

## Appendix F: Details of the monitor events in the outage runs

The monitor writes one line per change of state with the time, the PLC, the task, the new state and the reason. Two reasons are used for a change to the local state: three consecutive misses and no answer for 1.5 s while requests are waiting. One reason is used for a change back to remote execution: two on-time test requests. The outage runs of Chapter 5 gave the following picture.
- In run 1 the first change to local state was caused by the stall rule 1.5 s after the last answer. The monitored tasks returned to remote execution about 6 s later and went local again about 7 s after that. The tasks were remote again 31 s after the first detection.
- In run 2 the cycle of leaving and returning was repeated three times within about 50 s.
- The share of activations executed locally was 32% to 39% in run 1 and 50% to 56% in run 2 for the Class B tasks of plc4 and plc5.

The main limit of this analysis is that the monitor file shows what the monitor decided and not why the link behaved as it did. The recovery of the connections of the broker after the cut was not measured separately.
