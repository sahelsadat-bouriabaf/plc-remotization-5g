from common import *
abstract = """Programmable Logic Controllers (PLCs) run control tasks under strict deadlines. Moving some of these tasks to a remote server promises flexibility, but only if the network delay stays well below the task deadlines. This thesis studies how to decide, from measurements, which tasks of a PLC can be executed remotely over a 5G link, and how far that decision can be trusted.

A testbed was built on an emulated 5G network (OpenAirInterface core, gNB and UE with a simulated radio and a position-driven channel model, Docker containers and a RabbitMQ broker) with a local and a remote PLC runtime. At start-up each local PLC measures the round-trip delay of every task and classifies the task as local (Class A) or remotizable (Class B): a task is Class B if its 99th-percentile round trip, increased by a 20% margin, fits its deadline. The method was evaluated with five PLC clients that share one 5G link and one remote runtime, in 25 tasks with deadlines between 5 ms and 6.4 s.

Without 5G, 19 or 20 of the 25 tasks qualify for remote execution and 0.05% of the requests miss their deadline. On the emulated 5G link only 3 to 6 tasks qualify, because the median round trip is 145 to 535 ms. Even these tasks are not safe: in ten runs of the same configuration, four had more than 5% missed deadlines, up to 28.6%, because short stalls of the link, which a start-up calibration cannot predict, occurred during the run. A run-time monitor was therefore added. It moves a task back to local execution after three consecutive misses or 1.5 s without any answer, and returns it to remote execution after two on-time test requests. Under a controlled 6 s link outage the monitor reduced the share of missed deadlines from 27.5% to 3.3%, at the price of running 32% to 56% of the activations of the affected tasks locally.

The thesis contributes a reproducible testbed, a measurement-based classification method, a run-time fallback monitor, and an empirical analysis of the limits of a one-time calibration."""
out('00_abstract',abstract)

ch1 = "# Introduction\n\n"
ch1 += "## Motivation\n\n" + S('1.1',[("[citation needed: PLC virtualization benefits]","[[citation needed: benefits of PLC virtualization]]")]) + """

The decision of where a control function runs is therefore not a matter of principle. It is a matter of numbers: how long a request takes to reach the remote controller and return, how that time varies, and how it compares with the time that the function can wait. This thesis treats the decision as a measurement problem and asks how well a measurement can answer it.
"""
ch1 += "\n## Problem statement\n\n" + S('1.2') + """

A second question follows. If a measurement taken at start-up is used for the decision, the decision is valid only while the network behaves as it did during the measurement. A wireless link can stall for a short time, and a stall that falls after the measurement is invisible to it. The thesis therefore also asks what happens when the assumption fails, and whether a simple mechanism at run time can contain the damage.
"""
ch1 += "\n## Objectives and research questions\n\n" + S('1.3') + """
- RQ4. Can a run-time monitor limit the deadline misses that a static classification cannot prevent, and what does it cost in local execution?

The research questions are answered in Chapter 6, based on the results of Chapter 5.
"""
ch1 += """
## Approach and contributions

The testbed combines the OpenAirInterface 5G network with a position-driven channel model, a message broker and a replay of robot positions. The work consists of the following contributions.
- C1. A PLC remotization testbed. A local and a remote PLC runtime, a task model with periods and deadlines, and a timestamping scheme that separates uplink, remote processing and downlink delay.
- C2. A measurement-based classification method. At start-up, the local PLC calibrates the delay of every task and classifies it as local or remotizable with a rule based on the 99th percentile of the round-trip time and the task deadline.
- C3. A multi-PLC evaluation. The method was extended to five PLC clients that share one link and one remote runtime. The experiments show that a start-up calibration does not guarantee the deadlines during the run, because short stalls of the link are not predictable from it.
- C4. A run-time monitor that moves a Class B task back to local execution when it detects a link failure, and returns it to remote execution when test requests show that the link has recovered. It was evaluated against the static classification under a controlled outage.

The main findings are the following. On a plain container network, 19 or 20 of 25 tasks can be remote with 0.05% missed deadlines. On the emulated 5G link only 3 to 6 tasks qualify, and four of ten runs missed more than 5% of their deadlines. Under a 6 s outage, the monitor reduced the miss rate from 27.5% to 3.3%.
"""
ch1 += "\n## Scope and limitations\n\n" + S('1.5') + """ The numbers in this thesis should be read as a comparison between settings of the same testbed, not as absolute performance figures.
"""
ch1 += """
## Structure of the thesis

Chapter 2 gives the background and the related work. Chapter 3 describes the testbed. Chapter 4 describes the method: the task model, the calibration, the classification rule, the run-time monitor and the experimental design. Chapter 5 presents the results. Chapter 6 discusses them and answers the research questions. Chapter 7 concludes and lists future work. The appendices contain the configuration of the testbed, the decision rules in pseudo-code and the commands used to repeat the experiments.
"""
out('01_ch1',ch1)

ch2 = "# Background and related work\n\n"
ch2 += "## PLCs, scan cycles and deadlines\n\n" + S('2.1') + """

Deadlines can be soft or hard. A missed hard deadline, such as that of an emergency stop, is a failure. A missed soft deadline degrades the quality of control but does not stop it. In this thesis every deadline is treated in the same way, as a limit that is counted when it is missed, and the only hard function, the emergency stop, is never moved away from the local PLC.
"""
ch2 += "\n## Control over the edge and PLC virtualization\n\n" + S('2.2',[(" [To be extended after a systematic literature search. In particular, search for adaptive or measurement-based offloading of control tasks, and for studies of several controllers sharing one wireless link.]"," [[To be extended after a systematic literature search: adaptive or measurement-based offloading of control tasks, and several controllers sharing one wireless link.]]")]) + "\n"
ch2 += "\n## 5G for industrial communication\n\n" + S('2.3',[("[Check the exact values in the specification itself.]","[[Check the exact values in TS 22.104 itself.]]")]) + """

The 5G system offers several mechanisms to reduce delay: short transmission intervals, grant-free uplink access, and prioritized scheduling [15]. They depend on the configuration of the network. The emulated network used here is a standalone deployment with default scheduling, without any of these tuning options, and it should be seen as a conservative case.
"""
ch2 += "\n## Emulating 5G with OpenAirInterface\n\n" + S('2.4') + """

The radio simulator also has a practical consequence for timing. The simulated radio signal is computed sample by sample in software. When the host is loaded, the simulation can fall behind real time, and the application sees this as an increase of the delay. This is one of the reasons why the stalls observed in Chapter 5 cannot be attributed to a real radio effect with certainty.
"""
ch2 += "\n## Messaging with RabbitMQ and AMQP\n\n" + S('2.5') + "\n"
ch2 += "\n## Latency metrics\n\n" + S('2.6') + "\n"
ch2 += """
## Reliable transport and stalls

The messages of the testbed travel over TCP. TCP recovers lost segments by retransmission, and its retransmission timer is computed from the measured round-trip time with a lower bound of one second [14]. When a burst of segments is lost, for example because the radio link is interrupted, the sender waits for this timer, doubles it after every unsuccessful attempt, and delivers nothing to the application in the meantime. The application sees this as a stall: no message arrives for a time that is much longer than the normal delay, and then many messages arrive together.

A stall is relevant for this thesis for two reasons. First, it makes the delay distribution heavy-tailed: most requests take a few hundred milliseconds, but a few take seconds. Second, it is not predictable from a measurement that does not contain it. A calibration that is free of stalls reports a low p99, and a run that contains a stall misses deadlines in spite of the classification.

## Run-time adaptation and fallback

Control systems that depend on an unreliable component usually have a fallback: a simpler function that takes over when the component fails. For the offloading of control, the natural fallback is the local execution of the task. The decision when to switch is a detection problem. A switch that is too early gives up the benefit of remote execution at every short disturbance. A switch that is too late lets deadlines pass. A return to remote execution that is too early causes a second failure, which is the flapping that appears in the results of this thesis. Hysteresis, that is, different thresholds for leaving and for returning, is the standard remedy, and it is used in the monitor of Section 4.6.

Such switching has been studied in related settings. A switching strategy between an edge-based model-predictive controller and an onboard PID controller, driven by communication indicators over 5G, was proposed for unmanned aerial vehicles [17]. A switching multitier control scheme combines a local and an edge controller for industrial control over wireless networks [16]. Work on the offloading of real-time tasks in industrial IoT environments considers networking uncertainties and deadline misses [18], and a QoS-aware controller that switches the placement of tasks according to measured latency was evaluated in a multi-robot testbed [19]. These works address the switching decision for a given application. The present thesis looks at the step before it, the classification of the tasks of a PLC, and measures how much a switching mechanism recovers when the classification fails.

## Positioning of this work

""" + S('2.7',[("To the best of the author's knowledge, based on the sources listed in this draft, no study has examined the reliability of a start-up calibration for this decision under shared load. [Verify this statement with a systematic literature search before the defense. Remove or soften it if related work exists.]","Switching between a remote controller and a local fallback is not new [16, 17], and the adaptive placement of tasks based on measured latency has been studied [18, 19]. What is specific here is the combination in a PLC setting: a per-task classification from a start-up calibration, a measurement of how often that calibration fails when the link stalls, and a monitor that is evaluated under a controlled outage. This positioning rests on a limited literature search and not on a systematic review. [[A systematic search should confirm that no closer work exists before the defense.]]")]) + "\n"
out('02_ch2',ch2)
