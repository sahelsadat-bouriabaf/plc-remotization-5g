from common import *
c="# Discussion\n\n"
c+="""This chapter interprets the results of Chapter 5. It answers the research questions, explains why a start-up calibration is not enough, discusses the monitor and its cost, draws conclusions for the design of a remote PLC, and states the limits of the findings.

## Answers to the research questions

**RQ1: How large and how variable is the round-trip delay of small control messages over an emulated 5G link?** In the calibrations the median round trip was 145 to 535 ms and the 99th percentile was between 0.7 and 2.5 s, and 5.6 s in the worst case. The uplink contributed most of the delay (median 95 to 340 ms), the downlink 32 to 155 ms, and the remote processing less than 0.2 ms. The delay also depends on the position of the robot through the path loss: at a constant path loss the median was 165 ms at 14 dB and 705 ms at 36 dB. These values are much higher than the 1 ms to few ms that URLLC targets, because the emulated radio runs in software on a shared machine and without any low-latency configuration. They should be read as the delay of this testbed, not of a 5G network.

**RQ2: Which tasks can be executed remotely, and is a measurement at start-up enough to decide?** Without 5G, 19 or 20 of 25 tasks could be remote. With 5G, only 3 to 6 qualified, the slow supervision and counting tasks. The start-up measurement is enough to exclude tasks that are clearly too fast for the link, but it is not enough to protect the tasks that it admits. In four of ten runs the admitted tasks missed more than 5% of their deadlines, up to 28.6%, because of stalls of the link that fell outside the calibration.

**RQ3: How do delay, losses and classification change when several PLCs share the link?** In the runs with two, three and five PLCs, the mean miss rate was 4.9%, 1.4% and 12.0%. These means are dominated by one stall run in two of the three groups, and they do not show a trend with the number of PLCs. The calibration in separate slots cannot show a load effect, and the experiment of Chapter 5 does not separate the effect of the load from the effect of the stalls. The question is therefore only partly answered: within the range of five PLCs with small messages, the stalls are the main source of misses, and a load effect, if any, is smaller.

**RQ4: Can a run-time monitor limit the misses, and at what cost?** Under a 6 s outage, the monitor reduced the miss rate from 27.5% to 3.3%. The cost was that the affected tasks ran locally for 32% to 56% of their activations, and that the number of requests sent through 5G fell from 659 and 960 to 344 and 258. Under normal conditions the monitor made no visible difference.

## Why a start-up calibration is not enough

The classification rule is built on a sound statistical idea: use a high percentile, add a margin and require that the loss is small. It fails in this testbed because the assumption behind it, that the delay distribution at start-up describes the delay during the run, does not hold. Two features of the link break it.

The first is that the tail is dominated by rare events. A calibration of 200 requests per task contains 200 samples, and its p99 is determined by the two or three largest. A stall of a few seconds that occurs in only some of the runs is likely to be absent from a given calibration and present in some run. Whether a stall falls into a calibration or into a run is a matter of chance, so a classification can be too pessimistic as well as too optimistic. This was observed: in two calibrations a stall made the p99 of a PLC 3.8 and 5.5 s, so that all its tasks were classified as local.

The second feature is that a stall affects all tasks of all PLCs at the same time, because they share one link. A deadline margin of 20% on the p99 protects against normal variation. It does not protect against an event whose size is several times the p99. A larger margin does not help much: to cover a stall of 6 s, a task would need a deadline of 7 s or more, and then almost no task would qualify.

The conclusion is that a classification at start-up is a necessary filter, not a guarantee. It answers the question which tasks are possible candidates for remote execution, and a second mechanism has to deal with what the first cannot predict.

## What the monitor does and what it costs

The monitor addresses the weakness of the static classification at run time and does not try to predict the stall. Its effect is large in the outage experiment. Several observations qualify this effect.

First, the monitor reduces misses, but it does not remove them. In E8, run 2, it still missed 6.6%. The detection takes time: the stall rule needs 1.5 s without answers, and in these 1.5 s the requests that were already sent are lost or late. For a task with a short deadline, the first few requests of a stall are always lost. The monitor limits the damage to the detection time and to the flapping phase, and it cannot reduce it to zero.

Second, the monitor flaps. After a 6 s cut the tasks were remote again only about 31 s after the first detection in run 1, and in run 2 the monitor made three attempts within 50 s. The reason is that the recovery of the link after a cut is not immediate: queues are filled with old requests, and test requests that are answered on time do not prove that the link can carry the full load again. With P = 2 and T_probe = 3 s, the hold time is only 6 s. A longer hold time, or an exponential back-off for repeated failures, as TCP uses for its retransmission timer, would reduce the flapping at the price of longer local execution. The parameters were not optimized in this thesis, and the experiment cannot say what the best values are.

Third, the monitor works only if local execution is possible. In the testbed, a Class B task can run on the local PLC with the same code, and the local execution is fast. On a real PLC, the local CPU has a limited capacity, and the tasks that were moved to the edge may have been moved because the PLC could not run them. In this case the fallback must be a reduced version of the task, or the safe behavior of holding the last output, and the monitor would be the trigger of this fallback.

Fourth, the cost is real. In the outage runs the Class B tasks ran locally for a third to a half of their activations. This is a bound on the benefit of remote execution under unreliable links: a remote PLC is useful only to the extent that the link is available.

## Implications for the design of a remote PLC

The results lead to four recommendations, within the limits of the testbed.
- Use the measurement to decide which tasks are candidates, and use the deadline as the main filter. Tasks with deadlines of the order of the median delay or lower should not be remote.
- Do not treat the result of the measurement as a guarantee. Plan for a fallback for every remote task.
- Detect link failure by the absence of answers, not only by late answers. The stall rule of the monitor reacts after 1.5 s, while three misses of a task with a long deadline may take many seconds.
- Probe the link before returning to remote execution, and require more than one good probe. The cost of a second failure is larger than the cost of staying local for a few seconds more.

## Validity and limitations

The limits of Section 4.9 and Section 5.7 apply. Two of them deserve emphasis. First, all components share one virtual machine, and the radio is simulated in software. The stalls may be partly artifacts of the emulation, for example of the processor being busy. If so, a real 5G network would show fewer stalls of this type, and perhaps others. The qualitative result, that a one-time measurement does not describe a link with rare stalls, does not depend on the cause of the stalls. The quantitative result, the number of tasks and the miss rate, does.

Second, the number of runs is small. The reduction from 27.5% to 3.3% rests on two runs per setting. The result is consistent with the mechanism, and the separation of the two groups is large, but the size of the effect is uncertain. The result that 4 of 10 runs of the static classification exceed 5% misses rests on ten runs and has a wide range of uncertainty, from a few runs to half of the runs.

## Relation to related work

The related work of Chapter 2 shows that control over 5G and edge cloud is feasible under favorable conditions and that the tail of the delay is decisive [2, 3, 5, 8]. The results of this thesis agree with this: the median delay is not a basis for a decision, and the tail is. They add an observation for the case in which the placement is decided by a measurement: the measurement itself is exposed to the same tail, so that its result cannot be treated as a bound. The monitor is in line with the common practice to give a remote function a local fallback, and its evaluation shows the cost of this fallback in the share of local execution.
"""
out('06_ch6',c)

c="# Conclusions and future work\n\n"
c+="""## Conclusions

This thesis asked how to decide, from measurements, which tasks of a PLC may be executed remotely over a 5G link, and how far the decision can be trusted. A testbed with a local and a remote PLC runtime on an emulated 5G network was built. A calibration at start-up classifies each task from the 99th percentile of its round trip, with a 20% margin. A run-time monitor was added to deal with the failures that the calibration does not predict.

The main results are the following.
- Without 5G, 19 or 20 of the 25 tasks of the five PLCs qualify for remote execution, and 0.05% of the requests miss their deadline.
- On the emulated 5G link, only 3 to 6 tasks qualify. The median round trip is 145 to 535 ms, and the 99th percentile is usually 0.7 to 2.5 s.
- The classification is not a guarantee. In four of ten runs, the admitted tasks missed more than 5% of their deadlines, up to 28.6%, because of short stalls of the link.
- A monitor that moves a task to local execution after three consecutive misses or 1.5 s without answers, and returns it after two on-time test requests, reduced the miss rate under a 6 s outage from 27.5% to 3.3%. The cost was 32% to 56% of the activations of the affected tasks executed locally.

The contributions are the testbed, the measurement-based classification, the monitor, and the empirical analysis of the limits of a start-up calibration. The scripts and the configuration of every experiment can be used to repeat the experiments.

## Future work

Several directions follow from the limits of this work.
- A real soft PLC with a simulated plant. The PLC of this thesis is a Python program. A soft PLC runtime, for example one that follows IEC 61131-3, would make the local fallback and the execution times more realistic.
- Deadlines from industrial requirements. The tasks and deadlines were assumed. Values from a real plant, or from the service requirements of TS 22.104, would make the classification more meaningful.
- A real 5G network, ideally a private network with a low-latency configuration, to find out which of the stalls are artifacts of the emulation.
- More repetitions, with confidence intervals, and a systematic study of the monitor parameters K, T_stall, T_probe and P, including a back-off for repeated failures.
- A scaling test at a fixed path loss with 1, 2, 3 and 5 PLCs, and with several UEs instead of one shared UE, to separate the effect of the load from the effect of the stalls.
- Continuous measurement instead of a single calibration, so that the classification is renewed during operation, and a prediction of the delay from the path loss or the position of the robot.
- Other transports and protocols, such as OPC UA or direct UDP, to find out how much of the stall behavior comes from TCP and the broker.
- Time synchronization between the local and the remote PLC, which the shared clock of the testbed hides.
"""
out('07_ch7',c)

# Appendices
a="# Appendices\n\n"
a+="""## Appendix A: Tasks and deadlines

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
"""
out('08_app',a)

refs=[
"3GPP TS 22.104, Service requirements for cyber-physical control applications in vertical domains, version 17.7.0, Release 17, 2022 (ETSI TS 122 104 V17.7.0). [[Check that the values cited in Section 2.3 are those of the version you cite.]]",
"P. Skarin, W. Tärneberg, K.-E. Årzén and M. Kihl, Towards Mission-Critical Control at the Edge and Over 5G, IEEE International Conference on Edge Computing (EDGE), 2018, doi 10.1109/EDGE.2018.00014.",
"H. Peng, W. Tärneberg, E. Fitzgerald, F. Tufvesson and M. Kihl, Evaluation of Control over the Edge of a Configurable Mid-band 5G Base Station, 6th IEEE International Conference on Fog and Edge Computing (ICFEC), Taormina, 2022, pp. 83-87.",
"W. Nakimuli, J. Garcia-Reinoso, J. E. Sierra-Garcia, P. Serrano and I. Q. Fernández, Deployment and Evaluation of an Industry 4.0 Use Case over 5G, IEEE Communications Magazine, 59(7), 2021, pp. 14-20, doi 10.1109/MCOM.001.2001104.",
"5G communication and computing for industrial control systems: where we are and directions, presentation at the industry forum of IECON 2022 (KTH). [[verify authors]]",
"N. Nikaein, M. K. Marina, S. Manickam, A. Dawson, R. Knopp and C. Bonnet, OpenAirInterface: A Flexible Platform for 5G Research, ACM SIGCOMM Computer Communication Review, 44(5), October 2014, doi 10.1145/2677046.2677053.",
"OpenAirInterface, RF simulator documentation (README of the rfsimulator module), Eurecom GitLab. [[add URL and access date]]",
"J. Dean and L. A. Barroso, The Tail at Scale, Communications of the ACM, 56(2), 2013, pp. 74-80.",
"ITU-R Recommendation M.2410-0, Minimum requirements related to technical performance for IMT-2020 radio interface(s), 2017. [[verify value cited]]",
"Qualcomm, Private 5G networks for industrial IoT (white paper). Cited only for the values of TS 22.104 that it reproduces. [[Replace with the specification itself.]]",
"Cloud Based Cyber-Physical Systems: Network Evaluation Study, Cardiff University repository (ORCA). [[verify authors and venue]]",
"RabbitMQ documentation, AMQP 0-9-1 model explained. [[add URL and access date]]",
"C. Demichelis and P. Chimento, IP Packet Delay Variation Metric for IP Performance Metrics (IPPM), RFC 3393, 2002. [[verify]]",
"V. Paxson, M. Allman, J. Chu and M. Sargent, Computing TCP's Retransmission Timer, RFC 6298, 2011. [[verify]]",
"3GPP TS 38.300, NR; NR and NG-RAN overall description. [[verify version; cited for the URLLC mechanisms of the radio interface]]",
"Exploring Edge Computing for Multitier Industrial Control (switching multitier control, SMC), authors Ma et al. [[verify full author list, journal and year]]",
"A Resilient Framework for 5G-Edge-Connected UAVs based on Switching Edge-MPC and Onboard-PID Control, arXiv:2310.15849, 2023. [[verify authors and publication venue]]",
"Offloading Real-Time Tasks in IIoT Environments under Consideration of Networking Uncertainties, arXiv:2310.20577. [[verify authors, year and venue]]",
"T. Tran, J. Kua, T. Hoang, M. Tran, H. Lyu and J. Jin, Edge-Based QoS-Aware Adaptive Task Placement: A Closed-Loop Control in Multi-Robot Systems, arXiv:2606.00552, 2026. [[verify; preprint]]",
]
open('content/09_refs.md','w').write("\n".join(f"{i+1}\t{r}" for i,r in enumerate(refs))+"\n")
