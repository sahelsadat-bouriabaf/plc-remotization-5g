import re
def rd(n): return open(f'content/{n}.md').read()
def wr(n,t): open(f'content/{n}.md','w').write(t)
def ins_before(n,marker,text):
    t=rd(n); assert marker in t,marker; wr(n,t.replace(marker,text+marker,1))

# front matter files
wr('00_abstract',rd('00_abstract'))
open('content/00b_abbrev.tsv','w').write("""3GPP\t3rd Generation Partnership Project
5G\tFifth generation of mobile networks
AMF\tAccess and Mobility Management Function
AMQP\tAdvanced Message Queuing Protocol
gNB\t5G base station
GTP-U\tGPRS Tunnelling Protocol, user plane
IMT-2020\tInternational Mobile Telecommunications for 2020 and beyond
OAI\tOpenAirInterface
PLC\tProgrammable Logic Controller
RTT\tRound-trip time
SMF\tSession Management Function
TCP\tTransmission Control Protocol
UE\tUser equipment
UPF\tUser Plane Function
URLLC\tUltra-reliable low-latency communication
""")

# Chapter 3: start-up sequence
ins_before('03_ch3',"## Limitations of the testbed","""## Start-up sequence

The order in which the parts of the testbed start matters, because the PLCs must not send anything before the whole path exists. The sequence of an experiment is the following.
- The core network and the broker are started as containers. Their helper containers add the routes between the Docker networks. These helper containers run once and must be restarted whenever the core containers are restarted, otherwise the routes are missing and the remote PLC cannot be reached.
- The infrastructure script starts the gNB and the UE, waits until the UE has attached and the tunnel interface oaitun_ue1 exists, adds the route to the broker through the tunnel and starts the channel controller. When the script ends, a trap removes the route and stops the softmodems, so that nothing is left over.
- The experiment script starts the remote PLC and the five local PLCs. Each local PLC checks that the route goes through the tunnel and that the remote PLC consumes the request queue before it sends its first calibration request.
- The PLCs calibrate one after the other, and then all PLCs start the run phase at the common time.

For the baseline without 5G the infrastructure script is not running. The PLCs then reach the broker directly over the container network, and the experiment script refuses to start if the 5G side is still active, so that a run cannot mix the two settings.

""")

# Chapter 4: worked example and procedure
ins_before('04_ch4',"## The run phase","""A worked example shows the rule. Take a task with a deadline of 3,200 ms. If the calibration gives a p99 of 2,400 ms, then 1.2 x 2,400 = 2,880 ms is below the deadline and the task is Class B. If the p99 is 2,800 ms, then 1.2 x 2,800 = 3,360 ms is above the deadline, and the task is Class A, although the p99 itself is still below the deadline. The numbers of this example are illustrative. The margin of 20% therefore excludes tasks whose p99 uses more than 83% of the deadline.

""")
ins_before('04_ch4',"## Data collection and analysis","""## Procedure of one experiment

Every run follows the same procedure, which the experiment script automates.
- The script builds the container images, so that changes in the PLC program are not hidden by a stale image, and starts the PLC containers.
- The PLCs calibrate in slots of 60 s, one PLC after the other.
- All PLCs start the run phase at the common time, 20 s after the end of the last calibration slot. The run phase lasts 60 s.
- During the run phase every Class B request is registered with its deadline. A request that has no answer after its deadline plus 5 s is logged as lost.
- At the end the PLCs write their files, the script collects the container logs and the log of the channel controller, and stores everything in a folder named after the experiment and the repetition.
- In the experiments with an outage, the script inserts the firewall rule at the planned time and removes it after the cut. It asks for the administrator password once at the start, and keeps it valid during the experiment, so that the rule can be inserted without a prompt.

A run takes about 6 to 7 minutes for five PLCs, of which five minutes are calibration. This is the reason why the number of repetitions is small: ten runs of the static classification take more than an hour.

""")
# Chapter 6: parameters sensitivity + reproducibility
ins_before('06_ch6',"## Implications for the design of a remote PLC","""## Choice of the monitor parameters

The monitor has four parameters, and each of them sets a trade-off between the misses and the use of remote execution. The parameters were fixed before the experiments and were not tuned, so the following is a reasoning about their effect and not a result.
- K, the number of consecutive misses. A small K reacts quickly but also reacts to isolated slow requests. Since a single slow request is frequent on this link, K = 1 would send tasks to local execution without a failure. K = 3 was chosen as the smallest value that needs a pattern.
- T_stall, the time without any answer. It bounds the detection time of a stall. It has to be larger than the normal delay, which is below 1 s for most requests, and so 1.5 s is a lower bound for this link.
- T_probe and P, which together define the hold time. A hold time that is shorter than the duration of the disturbance causes a second failure, which was seen in the outage runs. A longer hold time lowers the second failures but increases local execution.

For a deployment, the values should be derived from the requirements of each task: the stall time should be a fraction of the deadline of the task, and the hold time should be longer than the longest disturbance that the link is expected to show. A natural extension is to let the hold time grow after every failed return, and to reset it when the link has been stable for a long time.

""")
ins_before('06_ch6',"## Relation to related work","""## Reproducibility

All runs were produced by the same scripts and the same container images, and the configuration of every run is stored with its results. The sources of variation that remain are the emulated radio, which depends on the load of the machine, and the phase of the replayed path-loss trajectory at the moment of the calibration. The first cannot be removed in an emulator that shares one machine. The second could be controlled by starting every calibration at the same point of the trajectory, which was not done here. A repetition of an experiment is therefore expected to reproduce the size of an effect, such as the reduction of misses by the monitor, and not the exact number of misses of a run.

""")

t=rd('08_app')
t+="""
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
"""
wr('08_app',t)

t=rd('02_ch2')
t+="""
## Summary of the chapter

The background leads to four points that guide the rest of the thesis. First, a PLC task is defined by its period and its deadline, and the deadlines span several orders of magnitude, so a decision per task is more appropriate than one for a whole PLC. Second, the delay of an application message over 5G is a distribution with a heavy tail, and tail percentiles describe the risk better than the mean. Third, an emulated 5G network allows repeatable experiments but gives delays that are specific to the emulation. Fourth, reliable transport turns link interruptions into stalls, which a one-time measurement may or may not contain. These four points motivate the classification rule of Chapter 4 and the monitor that complements it.
"""
wr('02_ch2',t)
t=rd('03_ch3')
m="## Limitations of the testbed"
add="""## Design decisions

Several choices of the testbed were made for practical reasons, and they shape what the results mean.
- An emulated radio instead of a real one. A real 5G network with controlled conditions was not available, and an emulator allows the channel to be changed repeatably along a recorded trajectory. The price is that absolute delays are not representative of a commercial network.
- A message broker between the PLCs. A broker is a common way to couple distributed control components, and it makes the request and answer streams of several PLCs easy to separate by queue. It adds a processing step and a TCP connection on each side, which are part of the measured delay.
- A shared clock. All containers run on one machine, so the timestamps of different components can be subtracted directly. This keeps the measurement simple, and it removes the need for time synchronization, which a real deployment would have to solve.
- Python for both PLC runtimes. The same task code runs locally and remotely, which guarantees that a task gives the same result in both places and makes the fallback of the monitor possible. A real-time runtime would give more realistic execution times.
- One UE for five PLCs. The five PLCs model five machines behind a single 5G gateway. This keeps the radio emulation simple and loads the single link with all the traffic.

"""
assert m in t; wr('03_ch3',t.replace(m,add+m,1))

import glob
for f in glob.glob('content/0*.md'):
    s=open(f).read(); s2=s.replace('Section 4.9','Section 4.10').replace('Section 4.8','Section 4.10')
    if s!=s2: open(f,'w').write(s2)
