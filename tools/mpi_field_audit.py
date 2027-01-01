"""Rebuild the bilingual field inventory from the current MPI catalog."""
import json,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def read(f):return json.loads((P/f).read_bytes())
def emit(f,s):
 p=P/f
 if '--check' in sys.argv:
  assert p.read_text('utf8')==s,f
 else:p.write_text(s,'utf8')
obs=read('definitions/mpi-layouts.json')
entries=read('public/mpi-catalog.json')['entries']
# Functional labels, not assumed native identifiers. None denotes an open question.
facts={}
def put(k,i,w,name,enc=None,dec=None,ref=None,gate=None,default=None):
 facts[k,i]=(w,dict(role=name,encode=enc,decode=dec,reference=ref,consumerGate=gate,absent=default))
def raw(k,i,w,name,t,ref='none',gate=None):
 put(k,i,w,name,t,t,ref,gate)
for k,n in zip('D11B F0FD F100 F108 F119 F11F F124 F139 F143 F14D F163 F16C F177 F0E1'.split(),
 'useKillStreaks isAlternativeShotFreq isSeparatedEnginesControl irProjectorEnabled opticsRequest stealthEnabled shovelRequest arePriSecTriggersCombined forceBenchmark periscopeRequest hintVisibility isEnableAlternativeTankControl fpvShellCameraControlEnabled crewTimerRequest'.split()):
 raw(k,1,1,n,'bit')
raw('B001',1,8,'ringReadCursor','u8','slot from envelope')
raw('F13A',2,16,'partIndex','i16','parts[index]','0 <= index < count')
put('F13A',3,8,'ratio','trunc(f32(clamp(t,0,1)*255))','f32(q/255)','none')
raw('F09F',1,16,'triggerNo','i16','groups[triggerNo]','0 <= triggerNo < groupCount')
raw('F09F',2,16,'gunNo','i16','group.guns[gunNo]','0 <= gunNo < gunCount')
raw('F09F',3,32,'beltRounds','bits32','none')
raw('F117',1,48,'lookupKey + sequenceEnd','16 + 32','lookupKey')
raw('F117',2,8,'feedbackFlags','u8')
raw('F117',3,32,None,'f32')
raw('F08F',1,96,'translation','3*f32')
raw('F08F',2,128,'rotation','4*f32','none','allZero => identity')
raw('F08F',3,32,'registrationIndex','i32','local index','index >= 0')
put('F08F',4,32,None,'1.0f on observed sender')
raw('F0D8',1,96,'mapPoint','3*f32','none','mapReady && dx != 0 && dz != 0 => project; else origin')
raw('F0D8',2,32,'queuedScalar','f32')
raw('F0D8',3,8,'exclusionTag','u8','none','tag != localTag')
for i,w,n,t in [(1,128,'rotation','4*f32'),(2,96,'relativeOffset','3*f32'),(3,96,'direction','3*f32'),(4,16,None,'i16'),(5,32,'viewScalar','f32'),(6,1,'resolveReference','bit')]:
 raw('F0CC',i,w,n,t,None if i==4 else 'none')
for k in ['D043','F0CC']:
 put(k,7,'E','objectReference','E','E','object','lookup only if #6' if k=='F0CC' else None)
for k in ['B091','B092']:
 raw(k,1,16,'lookupKey','u16','lookup(#1)','lookup succeeds')
 raw(k,2,8,'matchingTag','u8','none','tag == #2' if k=='B092' else 'if mode & 4: tag == #2')
raw('B091',3,8,'excludedTag','u8','none','if mode & 4: tag != #3')
raw('B11D',1,16,'objectKey','u16','envelope object','checked path: (localWord & 2047) == #1')
nested={}
def part(k,n,w,role,t=None,d=None,g='always',ref=None,absent=None):
 nested.setdefault(k,[]).append(dict(id=n,width=w,role=role,encode=t,decode=d,wire=g,reference=ref,absent=absent,consumerGate=None))
for i in range(7):
 part('F038',i+1,8 if i<4 else 16,None,'trunc(clamp(x,-1,1)*127)' if i<4 else 'trunc(clamp(y,-L,L)*32767/L)')
part('F038',8,24,'direction',None,'signed azimuth/elevation (members F038)')
part('F038',9,16,'flaggedIndex',None,'-1 if q==65535 else signed16(q & 0xbfff)',ref='local table')
part('F038',10,16,'scalar','trunc(clamp(s,0.01,100)*f32(655.35))')
part('F038',11,1,'present','bit','bit',ref='none')
part('F038',12,'16/24/32','objectReference',None,'members F038','present','object + owner')
part('F038',13,8,'normalized',None,'q/255',ref='none')
for i,(n,t,w) in enumerate(zip('unitPos transform width height minLevel minDigLevel maxLevel ? zeroHeightCode minDigHeight center radius spacing'.split(),'3*f32 12*f32 i32 i32 f32 f32 f32 bits32 u8 f32 2*i32 u8 u8'.split(),[96,384,32,32,32,32,32,32,8,32,64,8,8]),1):
 part('F12F',i,w,n if n!='?' else None,t,t)
assert sum(x['width'] for x in nested['F12F'])==99*8
for group in ['rockets','bombs','torpedoes']:
 for n,w,t in [('count',8,'u8'),('flagA',1,'bit'),('positionOnly',1,'bit'),('handle',32,'u32'),('positionWidth',1,'bit'),('position','variable',None),('dynamic','variable',None)]:
  part('F11A',group+'.'+n,w,n,t,t,'always' if n=='count' else 'per item' if n!='dynamic' else 'per item if !positionOnly','slot=h>>10, generation=h&1023' if n=='handle' else None)
from mpi_field_links import apply
apply(entries,facts,nested)
links=read('definitions/mpi-field-evidence.json')
omissions=read('definitions/mpi-omission.json')
cross=read('definitions/mpi-cross.json')
states=read('definitions/mpi-states.json')
diffs=read('definitions/mpi-differential.json')
out=[];seen=set()
for a in entries:
 k=a['code'];kind=a['kind'];fields=[]
 if kind=='table':
  assert sum(1<<i for i,w in a['fields'])==int(a['mask'],16)
  o=obs.get(k,{})
  byid={x['field']:x for x in o.get('fields',[]) if 'field' in x} if o.get('kind')=='table' else {}
  for i,w in a['fields']:
   x=byid.get(i);match=None
   if x and isinstance(w,int):match=w in x['widths']
   f=dict(id=i,width=w,wire='mask & '+hex(1<<i),role=None,encode=None,decode=None,reference=None,absent=None,consumerGate=None,observed=x,widthSeen=match)
   if (k,i) in facts:
    width,data=facts[k,i];assert width==w,(k,i,w);f.update(data);seen.add((k,i))
   identity='/'.join((k,a['writer'],a['reader'],str(i)))
   ev=links.pop(identity)
   assert ev['width']==w and ev['mask']==a['mask']
   f.update(identity=identity,evidence=ev)
   probe=omissions.pop(identity)
   assert (probe['width'],probe['mask'])==(w,a['mask'])
   f['absent']='no destination write in decoded-mask probes'
   f['allMaskSubsets']=probe['allSubsets']
   f['factoryBytesLE']=probe.get('initialBytes')
   if probe.get('lookup16'):
    f['reference']='u16 object lookup; 65535 -> null'
    f['decode']='null if q==65535 else resolve(q>>11,q&2047)'
    if not f['role']:f['role']='objectReference'
    if not f['encode']:f['encode']='u16'
   diff=diffs.pop(identity)
   assert (diff['width'],diff['mask'])==(w,a['mask'])
   f['differential']=diff
   state=states.pop(identity)
   assert (state['width'],state['mask'])==(w,a['mask'])
   f['stateProbe']=state
   if identity in cross:
    cs=cross.pop(identity)
    assert (cs['width'],cs['mask'])==(w,a['mask'])
    f['crossProbe']=cs
   fields.append(f)
 elif k in nested:fields=nested[k]
 out.append(dict(**{q:a.get(q) for q in ['code','kind','status','writer','reader','mask','zh','en','detailZh','detailEn']},scope='table' if kind=='table' else 'partial' if fields else 'unsegmented',fields=fields))
assert not cross and not states and not diffs and not omissions and not links and seen==set(facts)
emit('public/mpi-field-audit.json',json.dumps(out,ensure_ascii=False,indent=1)+'\n')
for lang in ['en','zh-cn']:
 def tr(z,e):return z if lang=='zh-cn' else e
 title=tr('MPI 字段审计','MPI field audit')
 lines=['---','title: '+title,'---','',tr('[类型目录](../catalog/) · [逐字段 JSON](/WRPL-Protocol/mpi-field-audit.json) · [成员与公式](../members/)','[Catalog](../catalog/) · [Field JSON](/WRPL-Protocol/mpi-field-audit.json) · [Members and formulas](../members/)'),'',
 tr('**缺位与初值**　2.63.0.54 离线模拟从掩码解出后开始，替代底层读值、查询和嵌套调用，以全零和全一数据检查目标写入。缺位表示该路径未写字段，原有存储保持不变。复用对象可能保留旧值，业务对象是否更新另看使用条件。不能推断任意掩码能通过外层检查。','**Omission and initialization**　Offline 2.63.0.54 probes inject a decoded mask and substitute primitive reads, lookups and nested calls. Zero and all-one inputs test destination writes. Omission means no field write on those paths. Reused storage may retain previous data. Application gates remain separate. Outer acceptance of arbitrary masks is unproven.'),'',
 tr('下表的初值是新消息工厂写入的内存字节，按地址从低到高排列。问号表示未确认。指针与线上编号可具有不同长度。JSON 的 allMaskSubsets 表示是否覆盖该布局已知掩码的所有子集。F169 消息字节初始为 0，业务状态初始化为 1。F0B2 #7 和 F0B3 #8 的 cdcccc3d 按 f32 解释约为 0.1。','Initial bytes are fresh message storage in ascending address order. A question mark means unresolved. Pointers may differ in width from wire IDs. In JSON allMaskSubsets reports coverage of every subset of the known mask. F169 starts with a zero message byte but a one in business state. F0B2 #7 and F0B3 #8 start with cdcccc3d, approximately 0.1 as f32.'),'',
 tr('每行对应一条构造路径。前四列计数依次为已列字段数、已知用途、编码和解码。引用列包括已排除对象引用的字段。缺省列统计已测试缺位的字段。零表示尚未逐字段登记。','Each row represents a construction path. Counts cover listed fields, known roles, encoding, decoding, reference checks (including ruled-out references) and fields probed for omission. Zero means no such field annotations yet.'),'',
 tr('表式字段由掩码决定。JSON 中 wire 表示读位条件，consumerGate 表示使用条件。widthSeen 只比较同编号字段的实测位宽。null 表示未核，none 表示无引用。角色是功能描述。原始类型仅描述线上表示。构造初值和显式零值均不能推出缺省值。','Table fields follow the mask. In JSON, wire controls consumption of bits and consumerGate controls use. widthSeen only compares observed widths by field number. Null means unchecked and none rules out a reference. Roles are functional labels. Raw types describe wire representation only. Initializers and explicit zeroes do not establish omission behavior.'),'',
 tr('partial 仅展开部分内层结构。unsegmented 尚未逐项拆分，不能推断空载荷。F038 的 L 及方向公式见成员页。','Partial rows cover selected inner structures. Unsegmented rows do not imply empty payloads. See the members page for F038 range L and direction formulas.'),'',
 tr('| 编号与用途 | 范围 | 字段 | 用途 | 编码 | 解码 | 引用 | 缺省 |','| ID and purpose | Scope | Fields | Roles | Encode | Decode | Refs | Omission |'),'|---|---|---:|---:|---:|---:|---:|---:|']
 for a in out:
  fs=a['fields'];label=tr(a['zh'],a['en']) or '?'
  lines.append('| '+' | '.join([a['code']+' '+label.replace('|','/'),a['scope'],str(len(fs))]+[str(sum(f[j]!=None for f in fs)) for j in ['role','encode','decode','reference','absent']])+' |')
 lines += ['',tr('## 已核字段与候选消息的局部证据','## Field evidence including partial results for candidates'),'',tr('以下名称是用途标签。候选编号仅确认局部操作。','These are role labels. Candidate IDs have only local operations established.'),'',
 tr('B091 与 B092 共用查找键。位集分支按信封槽 s 取字 s >> 5，位为 1 << (s & 31)。B091 要求本地标签等于 #2 且不同于 #3，扩容成功或容量足够后置位，仅首次增加计数。负计时改为 2。另一模式直接增加计数并置计时为 4。B092 要求标签等于 #2 且槽有效且已置位，清位减一，计数不再为正时清空并置计时为 −1。本地标签是单位权威版本。计时单位待核。','B091 and B092 share a lookup key. The bitset path uses envelope slot s, word s >> 5 and bit 1 << (s & 31). B091 requires local tag == #2 and != #3. Given capacity or successful growth, it sets the bit, increments only on insertion and replaces a negative timer with 2. Another mode increments unconditionally and sets 4. B092 requires matching #2 and a valid set bit. It clears and decrements, resetting storage and setting −1 if the count becomes nonpositive. The local tag is the authority unit version. Timer units remain open.'),'']
 for a in out:
  items=[str(f['id'])+'='+str(f['role'] or '?') for f in a['fields'] if f['role'] or f['encode'] or f['decode']]
  if items:lines.append('- '+a['code']+' ('+a['status']+') · `'+', '.join(items)+'`')
 lines+=['',tr('## 处理器单字段测试','## Single-field handler tests'),'',
 tr('从分派入口执行时，只改动一个字段，比较两次指令轨迹。对象和全局量使用测试值。读取器的缺位测试另列。JSON 中 sharedLoad 表示静态索引与入口轨迹命中同一读取指令。checks 列出额外断言，不代表整个公式或所有条件均已验证。','Change one field at a time and compare handler traces with synthetic objects and globals. Reader omission tests are separate. In JSON, sharedLoad identifies a load seen in both static and dispatch traces. The checks list identifies specific assertions, without implying every condition or formula was validated.'),'',
 tr('入口表示从分派函数实际读到该字段。局部表示从候选读取指令单独执行，未证明入口可达。未读表示入口路径提前结束、被条件挡住或传递地址后停止。无入口表示尚未定位处理器。','Dispatch means the field was read from the handler entry. Local means a separate load-site test without proof of reachability. Unread includes early returns, unmet conditions and calls that pass an address without reading it. No entry means the handler is unresolved.'),'',
 tr('差异标记包括写入轨迹、分支、算术或位运算，以及调用现场。调用现场含寄存器和栈快照，不能单凭变化认定产生了脚本事件。未知调用处停止。F114 的 atan2 使用替代函数。F0C8 的模拟在提交前停止，未发送消息。','Differences cover writes, branches, arithmetic or bit operations and call snapshots. A changed register or stack snapshot does not establish script execution. Probes stop at unknown calls. F114 uses a substitute atan2. F0C8 stops before submission and sends nothing.')]
 lines+=['',tr('表中采用 JSON 的 stateProbe。脚本从提前返回前的比较和空引用生成测试状态，固定状态后每次只改变一个字段。sharedLoad 表示入口读取指令也在静态索引中。differential 保留原始对照。调用栈采集范围扩大，新增差异可能来自采集范围变化。','The table uses stateProbe. Comparisons and null references guide fixture generation. Each trial changes one field with the fixture held fixed. sharedLoad marks an entry read also found in the static index. differential preserves the earlier baseline. Wider stack capture can expose additional differences.'),'',tr('F056 的第 5 项为零时显示普通重创，非零时选择起火重创。第 6 项原样传递。F061 的第 5 项在单位标志 0x10 置位时写 0.0 或 1.0，否则先写 −1.0，再进入版本处理。F163 仅在 0x100 置位且 0x10 清除时更新装填提示。','F056 #5 selects a regular critical hit at zero and a burn report otherwise. #6 passes through unchanged. F061 #5 stores 0.0 or 1.0 with unit flag 0x10 set. Otherwise the handler stores −1.0 before version processing. F163 updates the rearm hint only with 0x100 set and 0x10 clear.')]
 lines+=['',tr('**跨函数对照**　crossProbe 在相同合成初态下改变单个字段。executed 继续执行被调用函数，assumed 使用按调用方检查构造的返回值。✓ 表示至少一对对照均返回。差异合并自各路径，可能包含中断前的观察，不能据此认定事件已发送。前面的入口和局部标签保留原始测试范围。','**Cross-call comparison**　crossProbe varies one field at fixed initial state. executed follows the callee. assumed supplies a return value inferred from caller checks. ✓ means at least one pair returned. Changes are pooled across paths and may precede an interruption. They do not establish event delivery. Earlier labels describe the original probes.'),'',tr('**F061 起落架更新**　单位标志 0x10 清除且版本处理后状态为 1 时，令 b 为第 5 位。第 6 位清除时只写一个槽。置位时，若控制器模式字节不为 1，三个槽均写 1.0。模式为 1 时，取更新函数返回的有效区间 [L,H]。若 L ≤ b ≤ H，令 y=b，否则 y=1−b。三个槽均写 y。有关联对象时，模式 1 下计算 q=clamp(trunc(255y),0,255)，新标志为 q/255 > 0.01。其他模式新标志为真。与旧标志不同时进入状态变化处理。onGearStateChange 属于后续更新路径，单条收件不能证明事件已发出。','**F061 gear update**　With unit flag 0x10 clear and post-version state 1, let b be field #5. A clear #6 writes one slot. A set #6 writes 1.0 to three slots when the controller mode byte differs from 1. In mode 1 use the effective bounds [L,H] from the bounds helper. Set y=b inside the inclusive interval and y=1−b outside. Store y in three slots. With a linked object, mode 1 computes q=clamp(trunc(255y),0,255) and the new flag is q/255 > 0.01. Other modes use true. A flag transition enters change handling. The later onGearStateChange path does not imply delivery on receipt.')]
 lines+=['',tr('## 字段证据与计算','## Field evidence and calculations'),'',tr('JSON 身份键由编号、写入器、读取器及字段号组成。W 是写入组，R 是独立读取分支，A 是处理器字段流，P 是提交链上的同偏移写入候选。W/R/A 来自 2.63.0.50，P 来自 2.63.0.54，需匹配整组原语。P 不能单独证明赋值生效。位宽和原始位读写不代表已知物理单位或量化。','JSON keys combine ID, writer, reader and field number. W denotes a write group, R a direct reader case, A a handler trace and P a candidate store on a submit path. W/R/A use 2.63.0.50. P uses 2.63.0.54 and requires matching primitive signatures. P alone cannot establish the reaching value. Raw bit transfers do not establish units or quantization.'),'',tr('| 字段 | 用途 | 证据 | 编码 → 解码 | 生效条件或效果 | 初始字节 | 处理路径与差异 |','| Field | Role | Evidence | Encode → decode | Gate or effect | Initial bytes | Probe and differences |'),'|---|---|---|---|---|---|---|']
 for a in out:
  if a['kind']!='table':continue
  for f in a['fields']:
   ev=f['evidence']
   flags=''.join(l for l,x in zip('WRAP',['writerGroup','readerCase','argumentTrace','producerTrace']) if ev[x])
   probe=f['stateProbe']
   terms={'dispatch':'入口','local':'局部','gated':'未读','no entry':'无入口','write':'写入','math':'运算','branch':'分支','calls':'调用现场'}
   evidence=' · '.join(tr(terms[x], 'unread' if x=='gated' else x) for x in [probe['scope'],*probe['changes']])
   for mode,label in [('executed',tr('跨函数','cross-call')),('assumed',tr('假设返回值','assumed return'))]:
    item=f.get('crossProbe',{}).get(mode)
    if item:
     evidence+=' / '+label+(' ✓' if item['returnPair'] else '')+' '+', '.join(tr(terms[x],x) for x in item['changes'])
   cells=[a['code']+' #'+str(f['id']),f['role'] or '?',flags,(f['encode'] or '?')+' → '+(f['decode'] or '?'),' · '.join(str(f[k]) for k in ['consumerGate','effect','scriptUse'] if f.get(k)) or '—',f['factoryBytesLE'] or '?',evidence]
   lines.append('| '+' | '.join(c.replace('|','&#124;').replace('<','&lt;') for c in cells)+' |')
 emit('src/content/docs/'+lang+'/mpi/field-audit.md','\n'.join(lines)+'\n')
