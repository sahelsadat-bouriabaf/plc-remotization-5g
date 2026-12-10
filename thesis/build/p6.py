import re
def sub(f,a,b):
    t=open(f).read(); assert a in t,(f,a[:50]); open(f,'w').write(t.replace(a,b))
c1='content/01_ch1.md'; c2='content/02_ch2.md'; c5='content/05_ch5.md'
sub(c1,"[[citation needed: benefits of PLC virtualization]]","[10]")
sub(c2," [[To be extended after a systematic literature search: adaptive or measurement-based offloading of control tasks, and several controllers sharing one wireless link.]]"," Work on adaptive offloading and on switching to a local fallback is discussed in Section 2.8.")
sub(c2,"For demanding motion-control use cases it lists end-to-end latencies of about 2 ms with very high availability [1, 10]. [[Check the exact values in TS 22.104 itself.]]","For motion-control use cases it requires an end-to-end latency below the transfer interval, which is 0.5 to 2 ms, with very high availability, and for control-to-control communication it lists maximum latencies of 10 and 50 ms [1].")
sub(c2," [[A systematic search should confirm that no closer work exists before the defense.]]","")
sub(c5,"[[A scaling test at a fixed path loss with 1, 2, 3 and 5 PLCs would separate this effect from the stalls; it was not done.]]","A scaling test at a fixed path loss with 1, 2, 3 and 5 PLCs would separate this effect from the stalls, but it was not done.")
refs=[
"3GPP TS 22.104, Service requirements for cyber-physical control applications in vertical domains, version 17.7.0, Release 17, 2022 (ETSI TS 122 104 V17.7.0), Table 5.2-1 and Annex A.2.2.",
"P. Skarin, W. Tärneberg, K.-E. Årzén and M. Kihl, Towards Mission-Critical Control at the Edge and Over 5G, IEEE International Conference on Edge Computing (EDGE), 2018, doi 10.1109/EDGE.2018.00014.",
"H. Peng, W. Tärneberg, E. Fitzgerald, F. Tufvesson and M. Kihl, Evaluation of Control over the Edge of a Configurable Mid-band 5G Base Station, 6th IEEE International Conference on Fog and Edge Computing (ICFEC), Taormina, 2022, pp. 83-87.",
"W. Nakimuli, J. Garcia-Reinoso, J. E. Sierra-Garcia, P. Serrano and I. Q. Fernández, Deployment and Evaluation of an Industry 4.0 Use Case over 5G, IEEE Communications Magazine, 59(7), 2021, pp. 14-20, doi 10.1109/MCOM.001.2001104.",
"Z. Pang, 5G communication and computing for industrial control systems: where we are and directions, presentation at the industry forum of IECON 2022, ABB Corporate Research and KTH Royal Institute of Technology, slides of 19 October 2022.",
"N. Nikaein, M. K. Marina, S. Manickam, A. Dawson, R. Knopp and C. Bonnet, OpenAirInterface: A Flexible Platform for 5G Research, ACM SIGCOMM Computer Communication Review, 44(5), October 2014, doi 10.1145/2677046.2677053.",
"OpenAirInterface, RF simulator documentation (radio/rfsimulator/README.md), Eurecom GitLab, https://gitlab.eurecom.fr/oai/openairinterface5g, accessed 5 December 2026.",
"J. Dean and L. A. Barroso, The Tail at Scale, Communications of the ACM, 56(2), 2013, pp. 74-80.",
"ITU-R Report M.2410-0, Minimum requirements related to technical performance for IMT-2020 radio interface(s), November 2017 (user-plane latency: 1 ms for URLLC, 4 ms for eMBB).",
"U. Graf, Virtualized Programmable Logic Controllers: A Paradigm Shift Toward Industrial Edge and Cloud Computing, Industry IoT Consortium Tech Brief, updated 17 April 2022.",
"E. Kajati, P. Papcun, C. Liu, R. Y. Zhong, J. Koziorek and I. Zolotova, Cloud based cyber-physical systems: Network evaluation study, Advanced Engineering Informatics, 42, 100988, 2019, doi 10.1016/j.aei.2019.100988.",
"RabbitMQ documentation, AMQP 0-9-1 Model Explained, https://www.rabbitmq.com/tutorials/amqp-concepts.",
"C. Demichelis and P. Chimento, IP Packet Delay Variation Metric for IP Performance Metrics (IPPM), RFC 3393, IETF, November 2002.",
"V. Paxson, M. Allman, J. Chu and M. Sargent, Computing TCP's Retransmission Timer, RFC 6298, IETF, June 2011.",
"3GPP TS 38.300, NR; NR and NG-RAN Overall description; Stage 2.",
"Y. Ma, C. Lu, B. Sinopoli and S. Zeng, Exploring Edge Computing for Multitier Industrial Control, IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems, 39(11), November 2020.",
"G. Damigos, A. Santi Seisa, S. G. Satpute, T. Lindgren and G. Nikolakopoulos, A Resilient Framework for 5G-Edge-Connected UAVs based on Switching Edge-MPC and Onboard-PID Control, IEEE International Symposium on Industrial Electronics (ISIE), 2023, arXiv:2310.15849.",
"I. Behnke, P. Wiesner, P. Voelker and O. Kao, Offloading Real-Time Tasks in IIoT Environments under Consideration of Networking Uncertainties, MiddlEdge workshop at Middleware 2023, arXiv:2310.20577.",
"T. Tran, J. Kua, T. Hoang, M. Tran, H. Lyu and J. Jin, Edge-Based QoS-Aware Adaptive Task Placement: A Closed-Loop Control in Multi-Robot Systems, arXiv:2606.00552, 2026 (preprint).",
]
open('content/09_refs.md','w').write("\n".join(f"{i+1}\t{r}" for i,r in enumerate(refs))+"\n")
