from common import *
ch3="# Testbed and architecture\n\n"
ch3+="## Overview\n\n"+S('3.1',[(" [Insert the architecture figures from the project report.]",""),("Figure 3.1 shows","{F:arch_1plc} shows"),("Figure 3.2 shows","{F:arch_5plc} shows"),("The testbed has five parts: the computing environment, the 5G network, the data network and routing, the channel emulation, and the PLC software layer. The first four were set up and configured for the experiments, and the PLC software layer was written for this thesis.","The testbed has five parts: the computing environment, the 5G network, the data network and routing, the channel emulation, and the PLC software layer. The first four were set up and configured for the experiments. The PLC software layer, including the run-time monitor, was written for this thesis.")])+"""

@fig arch_1plc | Architecture of the testbed with one local PLC. The request leaves the local PLC through the tunnel interface, crosses the emulated radio, the gNB and the core, and reaches the remote PLC through the broker.

@fig arch_5plc | Architecture of the testbed with five local PLCs. All PLCs share one tunnel, one broker and one remote PLC. Requests use one shared queue and every PLC has its own answer queue.
"""
ch3+="\n## Computing environment\n\n"+S('3.2',[("[Fill in the exact versions in a table: Windows host and CPU model; VMware Workstation version; guest operating system (Ubuntu) and kernel; Docker and Docker Compose versions; OpenAirInterface release or commit; Python version and package versions (pika, pandas, numpy, Flask).] ","")])+"""

@table versions | Software and hardware of the testbed. Entries in brackets are to be filled in from the machine before submission.
| Item | Value |
| Host | Windows 11 Pro 25H2, 64-bit (build 26200.9168), Intel Core i5-10310U CPU @ 1.70 GHz |
| Hypervisor | VMware Workstation Pro 25H2u1 (version 25.0.1.25219725) |
| Guest | Ubuntu 26.04 LTS, kernel 7.0.0-34-generic, 8 virtual CPUs, 15 GB memory |
| Containers | Docker 29.6.1, Docker Compose v5.2.0 |
| 5G software | OpenAirInterface, commit 8107939f08 (18 March 2026) |
| Analysis scripts | Python 3.14.4, numpy 2.5.1, pandas 3.0.3 |
| PLC containers | Python 3.10.20, pika 1.4.4 (MiR server: Flask 3.1.3) |
"""
ch3+="\n## The 5G network\n\n"+S('3.3')+"\n"
ch3+="\n## Data network and routing\n\n"+S('3.4')+"\n"
ch3+="\n## Channel emulation\n\n"+S('3.5',[("Second, the original controller sent both commands every 0.1 s, even when the value had not changed, and it did not read the replies of the telnet servers. A corrected version that reads and discards the replies, sends commands only when the path loss changes and writes a time-stamped log has been prepared. [Update this paragraph after the corrected controller has been tested.]","Second, the original controller sent both commands every 0.1 s, even when the value had not changed, and it did not read the replies of the telnet servers. The corrected controller reads and discards the replies, sends commands only when the path loss changes and writes a time-stamped log. It was used for all experiments reported in Chapter 5.")])+"\n"
ch3+="""
## Rate-limited channel updates

The recorded path loss can change by several dB between two consecutive rows of the data set. In the first multi-PLC experiments such jumps were followed by link blackouts of 20 to 40 s, during which no packet crossed the tunnel. The blackouts were not a property of the radio channel that the data set describes, but a reaction of the emulated radio and of the UE synchronization to a step that is faster than a real channel would produce. The controller therefore has a rate limit: the path loss applied to the channel models may change by at most 1 dB per second, and the controller moves towards the recorded value in steps of that size. The limit is selected with the start-up parameter RATE_LIMIT=1 of the infrastructure script.

With the rate limit the blackouts disappeared, but the link is still slow and variable. A diagnostic test with a constant path loss, shown in {F:delay_vs_pl}, gives the median round trip of a small request for three values. It was 165 ms at 14 dB, 315 ms at 28 dB and 705 ms at 36 dB. The delay thus depends strongly on the path loss, and a robot that moves through the data set sweeps through a range of delays.

@fig delay_vs_pl | Median round-trip time of a small request at a constant path loss of 14, 28 and 36 dB (diagnostic test, no PLC load).
"""
ch3+="\n## The PLC software layer\n\n"+S('3.6',[("A small change to the messaging library, joins","A small change to the messaging library joins")])+"""

The monitor described in Section 4.6 is part of the local PLC program. It does not need any change in the remote PLC, because the remote PLC answers every request in the same way, whether it is a normal request or a test request of the monitor. Environment variables select the behavior of the local PLC: MONITOR (monitor on or off), NO5G (use the plain container network without the tunnel) and the monitor parameters of {T:monparams}.
"""
ch3+="\n## Multi-PLC deployment\n\n"+S('3.7')+"""

The timing of one experiment is shown in {F:schedule}. Each PLC has a calibration slot of 60 s. The common run starts after the last slot. The start time of the run of the PLC with the number N is derived from a common reference, so that the five PLCs start within the same second.

@fig schedule | Timing of a five-PLC experiment: calibration of each PLC in its own 60 s slot, followed by one common 60 s run phase.
"""
ch3+="\n## Limitations of the testbed\n\n"+S('3.8')+""
out('03_ch3',ch3)

ch4="# Method\n\n"
ch4+="## Task model\n\n"+S('4.1',[("The inputs of the plant","The inputs of the plant")])+"""

The resulting 25 tasks have deadlines from 5 ms (the emergency stop of plc3) to 6.4 s (the supervision task of plc5). The experimenter-chosen scale factors do not change the method. They only decide how many tasks are in the range where a decision is non-trivial.
"""
ch4+="\n## Messages, timestamps and metrics\n\n"+S('4.2')+"""

{F:timestamps} shows the timestamps along the path of a request.

@fig timestamps | Timestamps t1 to t8 along the path of a request and the delay components derived from them.
"""
ch4+="\n## Calibration\n\n"+S('4.3',[("In the first experiments 100 requests per task were used for one PLC and 50 requests per task for five PLCs. The later experiments use 200 requests per task.","The experiments of Chapter 5 use 200 requests per task."),("A concurrent mode, in which all PLCs calibrate at the same time, allows the interference between PLCs to be measured. A parameter rotates the order of the slots, to separate the effect of the position in the sequence from the effect of the PLC profile.","Each PLC has a slot of 60 s for its calibration, so that the calibration sees the link over a longer time than in the first experiments.")])+"\n"
ch4+="\n## Classification rule\n\n"+S('4.4',[("The margin and the loss limit are design choices that have not been tuned, and a sensitivity analysis is planned. ","The margin and the loss limit are design choices that were not tuned. ")])+"""

The rule is shown as a decision tree in {F:classification}. The calibration is done once. Its result is fixed for the whole run, which is why the rule is called static.

@fig classification | Decision rule of the static classification for one task.
"""
ch4+="\n## The run phase\n\n"+S('4.5')+"\n"
ch4+="""
## The run-time monitor

The monitor is the answer to the main weakness of the static classification: it cannot react to a change of the link after the calibration. It runs inside the local PLC, separately for every Class B task, and needs only information that the local PLC already has, namely the answers and the deadlines of its own requests. The task is in one of two states, as shown in {F:monitor_fsm}.

@fig monitor_fsm | State machine of the monitor for one Class B task. REMOTE: requests go through 5G. LOCAL: the task runs locally and test requests probe the link.

In the state REMOTE the task is executed remotely. The monitor changes to LOCAL in either of two cases:
- the last K requests missed their deadline in a row (K = 3), or
- no answer at all has arrived for T_stall = 1.5 s while at least one request of the task is waiting.

The second rule detects a stall quickly. Without it, the monitor would have to wait for three deadlines to pass, which for a task with a deadline of several seconds is a long time.

In the state LOCAL the task is executed by the local PLC, in the same way as a Class A task. At the same time the PLC sends one test request every T_probe = 3 s through 5G. When P = 2 test requests in a row are answered within the deadline of the task, the task returns to REMOTE. Test requests are not counted as normal requests: they are not written in the run file, and they do not enter the miss rate. The events of the monitor (changes of state and their reason) are written to a separate file for every PLC.

@table monparams | Parameters of the monitor and their values in all experiments.
| Parameter | Symbol | Value |
| Consecutive misses before going local | K | 3 |
| Time without any answer before going local | T_stall | 1.5 s |
| Interval of test requests in local state | T_probe | 3 s |
| On-time test requests before returning | P | 2 |

The monitor applies only to Class B tasks. Class A tasks are never moved. The parameters were chosen by reasoning about the expected duration of a stall and were not optimized. The shortest time in which a task can return to REMOTE after a stall is T_probe x P = 6 s, and this hold time is the main lever to trade fewer second failures against more local execution.
"""
ch4+="\n## Experimental design\n\n"+"""The experiments described in this thesis are listed below. The first three were preliminary experiments that shaped the design of the testbed and are described briefly. The others are evaluated in Chapter 5.
- E0, link characterization. Ping through the tunnel with 200-byte packets, two per second, and ping over the Docker bridge to the UPF. A diagnostic test with a constant path loss, and a test with the channel model switched off.
- E1, single PLC. Five tasks, 100 calibration requests per task, and a 60 s run. All tasks were classified as Class A.
- E2, five PLCs, first run. Calibration in 10 s slots with 50 requests per task, and a common 40 s run. This experiment showed that the deadlines were too short for any task to qualify and led to the scale factors of Section 4.1. It also exposed the link blackouts that led to the rate limit of Section 3.6.
- E6, baseline without 5G. The same five PLCs over the plain container network, without the tunnel. Three runs. This shows what the classification does when the link is not the limiting part.
- E7 (off), static classification on 5G. Ten runs of the same configuration, no monitor. This measures how often a classification from one calibration fails during the run.
- F, number of PLCs. Runs with two, three and five PLCs (6, 4 and 2 runs, no monitor), to see whether the number of PLCs changes the miss rate.
- E7 (on), monitor under normal conditions. Two runs with the monitor, no artificial disturbance.
- E8, monitor under an outage. Four runs, two with and two without the monitor. In each run the link is cut for 6 s, 20 s after the start of the run phase.

All experiments use five PLCs, unless stated otherwise, a 60 s run phase and the same calibration (200 requests per task, 60 s per PLC). The experiments differ in three switches of the experiment script: MONITOR (monitor on or off), NO5G (without 5G) and INJECT_S (outage injection).

The outage of E8 is produced by dropping, with a firewall rule on the host, all packets that leave through the tunnel interface towards the broker. The rule is inserted 20 s after the start of the run phase and removed 6 s later. It affects the uplink only. Because the remote PLC answers only requests that reach it, no new answer is produced while the cut lasts. The cut is the same in every run. The reason for an artificial outage is that natural stalls happen at unpredictable times and in only some of the runs, so that they cannot be used to compare two settings with a small number of runs.
"""
ch4+="\n## Data collection and analysis\n\n"+S('4.7',[("The scripts and the configuration of every experiment are kept together with the results, so that each experiment can be repeated.","The scripts and the configuration of every experiment are kept together with the results, so that each experiment can be repeated. A configuration file records the switches of the experiment (MONITOR, NO5G, INJECT_S and the list of PLCs)."),("with confidence intervals [method to be chosen, for example bootstrap]","without confidence intervals, because the number of repetitions is too small for them to be meaningful")])+" For every run the analysis script computes the number of Class B tasks, the number of Class B requests, the number of misses and the miss rate, and for the monitor the number of changes to LOCAL and the time spent in LOCAL. Means and standard deviations are computed over the runs of one setting.\n"
ch4+="\n## Threats to validity\n\n"+S('4.8',[("; defects of the first version of the program, which are corrected in the second; the position in the calibration sequence being mixed up with the PLC profile in E2","; defects of the first version of the program, which are corrected in the second. A Docker image that was not rebuilt caused two runs without an active monitor. They were identified by the missing monitor events and are not counted as monitor runs"),("Reliability: results can vary","Statistical: the numbers of runs are small, two to three for most settings and ten for the static classification. The results show the size of the effects, but their precision is limited.\n- Reliability: results can vary")])+"\n"
out('04_ch4',ch4)
