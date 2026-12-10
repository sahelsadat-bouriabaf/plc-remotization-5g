const pptxgen=require("pptxgenjs"),fs=require("fs");
const {applyTheme}=require("/root/.claude/skills/synced/41e2446c-7a1b-401d-9af6-139c1a966c10_66fac11b-e087-4368-8bf9-5e94253e0a59/pptx/scripts/apply_theme.js");
const SCRIPT=JSON.parse(fs.readFileSync("script.json"));
const THEME={name:"Defence",headFontFace:"Cambria",bodyFontFace:"Calibri",colors:{dk1:"1B2A41",lt1:"FFFFFF",dk2:"324A5F",lt2:"F3F4F7",accent1:"9E1B32",accent2:"1B7F8C",accent3:"5B6675",accent4:"D5D9E0",accent5:"C0392B",accent6:"2E8B57",hlink:"9E1B32",folHlink:"5B6675"}};
const pres=new pptxgen();pres.layout="LAYOUT_WIDE";pres.theme={headFontFace:THEME.headFontFace,bodyFontFace:THEME.bodyFontFace};
pres.title="Measurement-Based Remotization of PLC Tasks over an Emulated 5G Network";pres.author="Sahelsadat Bouriabaf";
const C=pres.SchemeColor;
const W=13.333,H=7.5,M=0.7;
const FOOT="Sahelsadat Bouriabaf  ·  Measurement-Based Remotization of PLC Tasks over 5G  ·  University of Bologna";
pres.defineSlideMaster({title:"Content",background:{color:C.background2},slideNumber:{x:W-M-0.8,y:7.0,w:0.8,h:0.3,fontSize:11,color:C.accent3,align:"right",margin:0},objects:[
 {line:{x:M,y:6.95,w:W-2*M,h:0,line:{color:C.accent4,width:0.75}}},
 {text:{text:FOOT,options:{x:M,y:7.0,w:9,h:0.3,fontSize:11,color:C.accent3,margin:0,align:"left"}}},
 {placeholder:{options:{name:"title",type:"title",x:M,y:0.62,w:W-2*M,h:0.85,fontSize:32,bold:true,color:C.text1,align:"left",valign:"middle",margin:0},text:""}}]});
pres.defineSlideMaster({title:"Dark",background:{color:C.text1},objects:[
 {placeholder:{options:{name:"title",type:"title",x:M,y:2.4,w:W-2*M,h:1.2,fontSize:44,bold:true,color:C.background1,align:"left",valign:"middle",margin:0},text:""}}]});
let n=0;
const SHADOW=()=>({type:"outer",color:"000000",opacity:0.12,blur:8,offset:2,angle:90});
function slide(tag,title){const s=pres.addSlide({masterName:"Content"});
 s.addText(tag.toUpperCase(),{x:M,y:0.32,w:8,h:0.3,fontSize:12,bold:true,color:C.accent1,charSpacing:3,margin:0,isTextBox:true,objectName:"section tag"});
 s.addText(title,{placeholder:"title"});s.addNotes(SCRIPT[n].text);n++;return s;}
const AR={};for(const f of fs.readdirSync(".").filter(f=>f.endsWith(".png"))){const b=fs.readFileSync(f);AR[f]=b.readUInt32BE(16)/b.readUInt32BE(20);}
// figure on white card, fitted inside box (x,y,w,h), caption under card
function fig(s,f,x,y,w,h,cap,alt,name){
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w,h,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:name+" card"});
 const pad=0.2,bw=w-2*pad,bh=h-2*pad;let iw=bw,ih=bw/AR[f];if(ih>bh){ih=bh;iw=bh*AR[f];}
 s.addImage({path:f,x:x+(w-iw)/2,y:y+(h-ih)/2,w:iw,h:ih,altText:alt,objectName:name});
 s.addText(cap,{x,y:y+h+0.08,w,h:0.3,fontSize:12,italic:true,color:C.accent3,margin:0,valign:"top",isTextBox:true,objectName:name+" caption"});}
// key-points panel
function panel(s,x,y,w,h,head,items,fs,stat){
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w,h,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:"panel"});
 let yy=y+0.25;
 s.addText(head.toUpperCase(),{x:x+0.3,y:yy,w:w-0.6,h:0.3,fontSize:12,bold:true,color:C.accent1,charSpacing:3,margin:0,isTextBox:true,objectName:"panel head"});yy+=0.4;
 if(stat){s.addText(stat[0],{x:x+0.3,y:yy,w:w-0.6,h:0.75,fontSize:36,bold:true,fontFace:"Cambria",color:C.accent1,margin:0,valign:"middle",isTextBox:true,objectName:"stat"});yy+=0.75;
  s.addText(stat[1],{x:x+0.3,y:yy,w:w-0.6,h:0.45,fontSize:14,color:C.accent3,margin:0,valign:"top",isTextBox:true,objectName:"stat label"});yy+=0.6;}
 s.addText(items.map((t,i)=>{const o={bullet:{indent:16},breakLine:i<items.length-1};return typeof t==="string"?{text:t,options:o}:{text:t.text,options:Object.assign(o,t.options||{})};}),{x:x+0.3,y:yy,w:w-0.6,h:y+h-yy-0.2,fontSize:fs||16,color:C.text1,paraSpaceAfter:9,valign:"top",margin:0,isTextBox:true,objectName:"panel bullets"});}
const hb=(t,al)=>({text:t,options:{bold:true,color:"FFFFFF",fill:{color:"1B2A41"},align:al||"left",valign:"middle"}});
const cb=(t,i,al,bold)=>({text:t,options:{align:al||"left",valign:"middle",bold:!!bold,fill:{color:i%2?"EEF0F4":"FFFFFF"}}});
const TB=(s,rows,o)=>s.addTable(rows,Object.assign({color:"1B2A41",border:{type:"solid",pt:0.5,color:"D5D9E0"},margin:[0.04,0.12,0.04,0.12]},o));
const note=(s,t,y)=>s.addText(t,{x:M,y,w:W-2*M,h:0.7,fontSize:14,color:C.accent3,margin:0,valign:"top",isTextBox:true,objectName:"note"});

(async()=>{
// 1 cover
let s=pres.addSlide({masterName:"Dark"});n++;s.addNotes(SCRIPT[0].text);
s.addText("ALMA MATER STUDIORUM · UNIVERSITÀ DI BOLOGNA",{x:M,y:0.55,w:9,h:0.35,fontSize:15,bold:true,color:"E7B8C0",charSpacing:2,margin:0,isTextBox:true,objectName:"university"});
s.addText("School of Engineering · Master’s Degree in Telecommunications Engineering",{x:M,y:0.92,w:9,h:0.3,fontSize:14,color:"C9D1DC",margin:0,isTextBox:true,objectName:"degree"});
s.addText("Measurement-Based Remotization of PLC Tasks over an Emulated 5G Network",{x:M,y:1.9,w:6.6,h:2.6,fontSize:36,bold:true,fontFace:"Cambria",color:"FFFFFF",margin:0,valign:"top",isTextBox:true,objectName:"thesis title"});
s.addText([{text:"Candidate",options:{color:"9FB0C3",fontSize:13,breakLine:true}},{text:"Sahelsadat Bouriabaf",options:{bold:true,fontSize:20,breakLine:true}},{text:" ",options:{fontSize:8,breakLine:true}},{text:"Supervisor",options:{color:"9FB0C3",fontSize:13,breakLine:true}},{text:"Prof. Roberto Verdone",options:{bold:true,fontSize:20}}],{x:M,y:4.75,w:6.6,h:1.6,color:"FFFFFF",margin:0,valign:"top",isTextBox:true,objectName:"people"});
s.addText("Academic year 2025/2026 · Graduation session February 2027",{x:M,y:6.85,w:8,h:0.3,fontSize:13,color:"9FB0C3",margin:0,isTextBox:true,objectName:"session"});
s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x:7.9,y:1.9,w:4.75,h:3.4,fill:{color:"FFFFFF"},line:{color:"FFFFFF",width:0},rectRadius:0.1,objectName:"cover card"});
s.addImage({path:"arch_5plc.png",x:8.05,y:2.15,w:4.45,h:4.45/AR["arch_5plc.png"],altText:"Architecture of the testbed",objectName:"cover figure"});
s.addText("Testbed: five PLCs, one 5G link, one remote runtime",{x:7.9,y:5.4,w:4.75,h:0.3,fontSize:12,italic:true,color:"9FB0C3",margin:0,isTextBox:true,objectName:"cover caption"});

// 2 outline
s=slide("Overview","Outline");
const outl=[["1","Motivation and research questions"],["2","Testbed and method"],["3","Results: the cost of 5G"],["4","Results: limits of the static classification"],["5","Results: the run-time monitor"],["6","Discussion and conclusions"]];
outl.forEach((o,i)=>{const col=i%2,row=Math.floor(i/2),x=M+col*6.1,y=1.85+row*1.65;
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w:5.85,h:1.4,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:"outline card "+o[0]});
 s.addShape(pres.shapes.OVAL,{x:x+0.3,y:y+0.35,w:0.7,h:0.7,fill:{color:C.accent1},line:{color:C.accent1,width:0},objectName:"outline circle "+o[0]});
 s.addText(o[0],{x:x+0.3,y:y+0.35,w:0.7,h:0.7,fontSize:22,bold:true,fontFace:"Cambria",color:"FFFFFF",align:"center",valign:"middle",margin:0,isTextBox:true,objectName:"outline num "+o[0]});
 s.addText(o[1],{x:x+1.25,y:y+0.2,w:4.4,h:1.0,fontSize:20,color:C.text1,valign:"middle",margin:0,isTextBox:true,objectName:"outline text "+o[0]});});

// 3 context
s=slide("Motivation","Control tasks over a wireless link");
const ctx=[["Scan cycle","A PLC reads inputs, runs the program, writes outputs; periods from milliseconds to seconds"],["Virtualization","The logic runs as software on an edge server: easier to maintain and to share"],["Mobility","Mobile machines cannot be tied to a cable: 5G is a candidate link"],["Worst case","A control task fails on its worst-case delay, not on the average"]];
ctx.forEach((c,i)=>{const col=i%2,row=Math.floor(i/2),x=M+col*6.1,y=1.8+row*2.1;
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w:5.85,h:1.85,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:"ctx card "+i});
 s.addText(c[0],{x:x+0.35,y:y+0.2,w:5.2,h:0.45,fontSize:22,bold:true,fontFace:"Cambria",color:C.accent1,margin:0,isTextBox:true,objectName:"ctx head "+i});
 s.addText(c[1],{x:x+0.35,y:y+0.75,w:5.2,h:0.95,fontSize:17,color:C.text1,margin:0,valign:"top",isTextBox:true,objectName:"ctx text "+i});});
note(s,"Safety functions such as the emergency stop must stay local.",6.1);

// 4 research questions
s=slide("Problem","Which tasks can run remotely?");
const rq=[["RQ1","Delay","How large and variable is the round-trip delay over an emulated 5G link?"],["RQ2","Classification","Which tasks can run remotely, and is a measurement at start-up enough to decide?"],["RQ3","Several PLCs","What changes when several PLCs share the link and the remote runtime?"],["RQ4","Monitor","Can a run-time monitor limit the misses that the start-up decision cannot prevent, and at what cost?"]];
rq.forEach((r,i)=>{const y=1.75+i*1.2;
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x:M,y,w:W-2*M,h:1.05,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:"rq card "+r[0]});
 s.addText(r[0],{x:M+0.3,y,w:1.0,h:1.05,fontSize:26,bold:true,fontFace:"Cambria",color:C.accent1,valign:"middle",margin:0,isTextBox:true,objectName:"rq id "+r[0]});
 s.addText(r[1],{x:M+1.4,y,w:2.2,h:1.05,fontSize:18,bold:true,color:C.text1,valign:"middle",margin:0,isTextBox:true,objectName:"rq name "+r[0]});
 s.addText(r[2],{x:M+3.6,y,w:W-2*M-3.9,h:1.05,fontSize:18,color:C.text1,valign:"middle",margin:0,isTextBox:true,objectName:"rq text "+r[0]});});

// 5 testbed
s=slide("Testbed","Five PLCs share one 5G link");
fig(s,"arch_5plc.png",M,1.7,8.0,4.75,"Figure 1. Architecture with five local PLCs.","Architecture with five local PLCs","architecture");
panel(s,8.95,1.7,3.7,4.75,"Key points",["OpenAirInterface 5G core, gNB and UE; emulated radio with a channel model","All traffic to the remote side crosses the 5G tunnel","RabbitMQ between local and remote PLC","Path loss replayed from a robot trajectory, at most 1 dB/s","One virtual machine, one clock"],15);

// 6 task model
s=slide("Method","Task model: 25 tasks, 5 ms to 6.4 s");
const T=[[hb("PLC"),hb("Scale","center"),hb("emergency_stop","center"),hb("motor_speed","center"),hb("conveyor_seq","center"),hb("batch_counter","center"),hb("supervision","center")]];
[["plc1","×1","10","40","150","300","800"],["plc2","×2","20","80","300","600","1,600"],["plc3","×0.5","5","20","75","150","400"],["plc4","×4","40","160","600","1,200","3,200"],["plc5","×8","80","320","1,200","2,400","6,400"]].forEach((r,k)=>T.push(r.map((c,i)=>cb(c,k,i<1?"left":"center",i==0))));
TB(s,T,{x:M,y:1.8,w:W-2*M,colW:[1.2,1.3,2.0,1.7,1.7,1.9,2.13],fontSize:18,rowH:0.62});
note(s,"Deadlines in ms. Hypothetical bottling line; the emergency stop is forced to Class A. The scale factors were chosen after the first measurements, so the number of remote tasks is partly set by the experimenter.",5.9);

// 7 method
s=slide("Method","Calibrate at start-up, classify each task");
fig(s,"classification.png",M,1.7,6.7,4.75,"Figure 2. Decision rule for one task.","Decision tree of the classification rule","rule");
panel(s,7.65,1.7,5.0,4.75,"Rule",["Each PLC sends 200 requests per task in its own 60 s slot","Class A (local) if more than 5% of the requests are lost","Class B (remote) if 1.2 × p99 ≤ deadline, otherwise Class A","High percentile and 20% margin; not tuned","The decision is fixed for the whole run: static classification"],16);

// 8 experiments
s=slide("Method","Experiments");
const E=[[hb("Experiment"),hb("Setting"),hb("Runs","center")]];
[["E6","No 5G, plain container network","3"],["E7 (off)","5G, static classification, no monitor","10"],["F","5G, static, 2, 3 and 5 PLCs","6, 4, 2"],["E7 (on)","5G, monitor on, normal conditions","2"],["E8","5G, 6 s outage in every run, monitor off / on","2 + 2"]].forEach((r,k)=>E.push([cb(r[0],k,"left",true),cb(r[1],k),cb(r[2],k,"center")]));
TB(s,E,{x:M,y:1.8,w:W-2*M,colW:[2.4,7.4,2.43],fontSize:19,rowH:0.65});
note(s,"Five PLCs per run, 200 calibration requests per task, 60 s common run phase. The outage is a firewall cut on the tunnel interface, 20 s into the run.",6.0);

// 9 delay
s=slide("Results · cost of 5G","The delay on 5G is large and heavy-tailed");
fig(s,"cal_p50_p99.png",M,1.7,8.0,4.75,"Figure 3. Median and 99th percentile round trip per PLC, three runs.","Median and p99 round-trip time","delay");
panel(s,8.95,1.7,3.7,4.75,"Median delay",["p99 usually 0.7–2.5 s, up to 5.6\u00A0s","Mostly the radio link: uplink median 95–340 ms; remote processing below 0.2 ms","Without 5G: median 2.5–2.9 ms"],16,["145–535 ms","median round trip on 5G"]);

// 10 cost
s=slide("Results · cost of 5G","Cost of 5G: 3–6 remote tasks instead of 19–20");
fig(s,"e6_vs_5g.png",M,1.7,8.0,4.75,"Figure 4. Class B tasks (left) and miss rate (right), without 5G and with 5G.","Tasks classified Class B and miss rate with and without 5G","e6");
panel(s,8.95,1.7,3.7,4.75,"Remote tasks",["No 5G: 19–20 of 25 tasks remote, 0.05% misses","5G: only slow supervision and counting tasks","plc1 and plc3 never qualify"],16,["3–6 of 25","tasks qualify on 5G"]);

// 11 static
s=slide("Results · static classification","A passed calibration is not a guarantee");
fig(s,"miss_per_run.png",M,1.7,8.0,4.75,"Figure 5. Miss rate of ten runs, same configuration, no monitor.","Miss rate per run of the static classification","static");
panel(s,8.95,1.7,3.7,4.75,"Ten runs",["Worst run 28.6%; six calm runs average 1.5%","Cause: short stalls of the link inside the run, not predictable from the calibration","Same behavior with 2, 3 and 5 PLCs"],16,["4 of 10","runs above the 5% limit"]);

// 12 monitor
s=slide("Results · monitor","Monitor: local fallback and probing");
fig(s,"monitor_fsm.png",M,1.65,W-2*M,3.4,"Figure 6. State machine of the monitor, one Class B task.","Monitor state machine","fsm");
const mon=[["Go local","3 consecutive misses, or 1.5 s without any answer while requests are waiting"],["Probe","While local: one test request every 3 s; not counted in the miss rate"],["Return","After 2 on-time answers in a row, at least 6 s after leaving"]];
mon.forEach((m,i)=>{const w=(W-2*M-0.5)/3,x=M+i*(w+0.25),y=5.5;
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w,h:1.35,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:"mon card "+i});
 s.addText(m[0],{x:x+0.25,y:y+0.12,w:w-0.5,h:0.35,fontSize:18,bold:true,fontFace:"Cambria",color:C.accent1,margin:0,isTextBox:true,objectName:"mon head "+i});
 s.addText(m[1],{x:x+0.25,y:y+0.5,w:w-0.5,h:0.8,fontSize:15,color:C.text1,margin:0,valign:"top",isTextBox:true,objectName:"mon text "+i});});

// 13 monitor results
s=slide("Results · monitor","6 s outage: misses fall from 27.5% to 3.3%");
fig(s,"e8_effect.png",M,1.7,8.0,4.75,"Figure 7. Miss rate (left) and requests sent through 5G (right), four E8 runs.","Effect of the monitor in the E8 runs","e8");
panel(s,8.95,1.7,3.7,4.75,"Monitor on vs off",["Off: 25.3% and 29.7%","On: 0.0% and 6.6%","Only two runs per setting"],16,["−88%","mean miss rate under the outage"]);

// 14 cost flapping
s=slide("Results · monitor","The price: local execution and flapping");
fig(s,"e8_timeline.png",M,1.7,8.0,4.75,"Figure 8. State of the monitored tasks after the first detection of the outage.","Monitor state over time","timeline");
panel(s,8.95,1.7,3.7,4.75,"Trade-off",["Requests through 5G: 659 → 344 and 960 → 258","Flapping: tasks return too early and the link stalls again","No visible effect in calm runs"],16,["32–56%","of activations run locally"]);

// 15 answers
s=slide("Discussion","Answers to the research questions");
const A=[[hb("Question"),hb("Answer")]];
[["RQ1  Delay","Median 145–535 ms, p99 0.7–5.6 s, dominated by the radio link"],["RQ2  Remote tasks","3–6 of 25 on 5G; the start-up calibration filters but does not protect"],["RQ3  Several PLCs","No clear trend with 2, 3, 5 PLCs; stalls dominate; partly answered"],["RQ4  Monitor","Misses 27.5% → 3.3% under a 6 s outage, at 32–56% local execution"]].forEach((r,k)=>A.push([cb(r[0],k,"left",true),cb(r[1],k)]));
TB(s,A,{x:M,y:1.8,w:W-2*M,colW:[3.3,8.63],fontSize:19,rowH:0.9});

// 16 limits
s=slide("Discussion","Limits and future work");
[["Limits",["Emulated radio on one shared virtual machine","Assumed tasks and deadlines","Python PLCs, not a real-time runtime","Few runs for the monitor; artificial outage"]],["Future work",["Soft PLC with a simulated plant","Real private 5G network","More runs; tuning and back-off of the monitor","Fixed-path-loss scaling test","Continuous re-calibration"]]].forEach((c,i)=>{
 const x=M+i*6.1;
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y:1.8,w:5.85,h:4.7,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:"card "+c[0]});
 s.addText(c[0],{x:x+0.4,y:2.05,w:5,h:0.5,fontSize:24,bold:true,fontFace:"Cambria",color:C.accent1,margin:0,isTextBox:true,objectName:"head "+c[0]});
 s.addText(c[1].map((t,k)=>({text:t,options:{bullet:{indent:18},breakLine:k<c[1].length-1}})),{x:x+0.4,y:2.8,w:5.1,h:3.5,fontSize:19,color:C.text1,paraSpaceAfter:12,valign:"top",margin:0,isTextBox:true,objectName:"list "+c[0]});});

// 17 conclusions
s=slide("Conclusions","Conclusions");
[["3–6 of 25","tasks qualify on 5G, against 19–20 without it"],["28.6%","worst miss rate of a calibrated task; 4 of 10 runs above 5%"],["Filter, not guarantee","a start-up calibration cannot predict stalls"],["27.5% → 3.3%","misses under a 6 s outage with the monitor"]].forEach((c,i)=>{const col=i%2,row=Math.floor(i/2),x=M+col*6.1,y=1.8+row*2.35;
 s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w:5.85,h:2.1,fill:{color:C.background1},line:{color:C.accent4,width:0.75},rectRadius:0.08,shadow:SHADOW(),objectName:"concl card "+i});
 s.addText(c[0],{x:x+0.35,y:y+0.25,w:5.2,h:0.9,fontSize:i==2?28:38,bold:true,fontFace:"Cambria",color:C.accent1,valign:"middle",margin:0,isTextBox:true,objectName:"concl stat "+i});
 s.addText(c[1],{x:x+0.35,y:y+1.2,w:5.2,h:0.75,fontSize:17,color:C.text1,margin:0,valign:"top",isTextBox:true,objectName:"concl text "+i});});

// 18 thanks
s=pres.addSlide({masterName:"Dark"});s.addNotes(SCRIPT[17].text);
s.addText("Thank you for your attention",{placeholder:"title"});
s.addText("Questions?",{x:M,y:3.7,w:8,h:0.7,fontSize:28,color:"E7B8C0",margin:0,isTextBox:true,objectName:"questions"});
s.addText("Sahelsadat Bouriabaf · Prof. Roberto Verdone · University of Bologna",{x:M,y:6.85,w:10,h:0.3,fontSize:13,color:"9FB0C3",margin:0,isTextBox:true,objectName:"closing credit"});

await pres.writeFile({fileName:"Defence_Presentation.pptx"});
await applyTheme("Defence_Presentation.pptx",THEME);console.log("done",n);
})();
