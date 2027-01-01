---
title: MPI 字段审计
---

[类型目录](../catalog/) · [逐字段 JSON](/WRPL-Protocol/mpi-field-audit.json) · [成员与公式](../members/)

**缺位与初值**　2.63.0.54 离线模拟从掩码解出后开始，替代底层读值、查询和嵌套调用，以全零和全一数据检查目标写入。缺位表示该路径未写字段，原有存储保持不变。复用对象可能保留旧值，业务对象是否更新另看使用条件。不能推断任意掩码能通过外层检查。

下表的初值是新消息工厂写入的内存字节，按地址从低到高排列。问号表示未确认。指针与线上编号可具有不同长度。JSON 的 allMaskSubsets 表示是否覆盖该布局已知掩码的所有子集。F169 消息字节初始为 0，业务状态初始化为 1。F0B2 #7 和 F0B3 #8 的 cdcccc3d 按 f32 解释约为 0.1。

每行对应一条构造路径。前四列计数依次为已列字段数、已知用途、编码和解码。引用列包括已排除对象引用的字段。缺省列统计已测试缺位的字段。零表示尚未逐字段登记。

表式字段由掩码决定。JSON 中 wire 表示读位条件，consumerGate 表示使用条件。widthSeen 只比较同编号字段的实测位宽。null 表示未核，none 表示无引用。角色是功能描述。原始类型仅描述线上表示。构造初值和显式零值均不能推出缺省值。

partial 仅展开部分内层结构。unsegmented 尚未逐项拆分，不能推断空载荷。F038 的 L 及方向公式见成员页。

| 编号与用途 | 范围 | 字段 | 用途 | 编码 | 解码 | 引用 | 缺省 |
|---|---|---:|---:|---:|---:|---:|---:|
| B001 步兵同步环读游标 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| B00C 步兵同步环更新与游标答复 | table | 3 | 3 | 3 | 3 | 0 | 3 |
| B00D 玩家结算结果处理 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B00E 复制对象数据批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B013 空爆弹丸重建 | table | 4 | 1 | 2 | 2 | 2 | 4 |
| B01D 更换载机及武器请求 | table | 21 | 0 | 21 | 21 | 0 | 21 |
| B01E 主机换机结果 | table | 4 | 4 | 4 | 4 | 0 | 4 |
| B02C 任务时间倍率及触发器时基 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| B03D 得分与奖励消息 | table | 9 | 1 | 1 | 1 | 1 | 9 |
| B040 航空命中统计提交 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B042 航空位置统计提交 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B060 按玩家清除模型同步重试计时 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B062 观战请求 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| B063 载具控制历史确认或重置 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| B065 飞行模型控制输入 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B066 飞行模型权威状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B067 反射对象变量选择 | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B068 任务事件分派 | table | 3 | 3 | 3 | 3 | 0 | 3 |
| B069 单位差分同步的包号确认与重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B06E 损伤部件累计命中数 | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B072 中继的预设语音指令 | table | 8 | 6 | 6 | 6 | 2 | 8 |
| B07B F07A 进度确认 | table | 3 | 0 | 0 | 0 | 0 | 3 |
| B07D F07C 进度确认 | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B083 飞行模型同步偏差统计 | table | 7 | 0 | 0 | 0 | 0 | 7 |
| B085 弃机计时器到期通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B088 预设语音指令请求 | table | 7 | 5 | 5 | 5 | 2 | 7 |
| B08B 载具控制输入历史包 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08C 载具权威状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08D 含武器状态的序列批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B090 按名称更新整数属性 | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B091 单位版本槽登记 | table | 3 | 3 | 3 | 3 | 3 | 3 |
| B092 单位版本槽撤销 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| B095 地面载具失同步统计 | table | 7 | 6 | 7 | 7 | 0 | 7 |
| B097 地面载具离车请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B098 重生信息与槽栏刷新 | table | 8 | 1 | 3 | 3 | 2 | 8 |
| B0A2 请求重生基地重新同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A3 单位部分物理状态快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A8 单位权威状态更新中的回传流 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B4 客户端模块清单上报 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B7 主机下发玩家 ES 更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0BA 客户端模块清单基线 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0C5 允许绞盘牵引及适用范围 | table | 2 | 0 | 2 | 2 | 2 | 2 |
| B0C6 绳索连接对象创建 | table | 2 | 1 | 1 | 1 | 1 | 2 |
| B0CE 步行载具物理控制 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0D0 响应触发字节 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| B0D1 ? | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B0D3 队伍位置标记回复 | table | 4 | 4 | 4 | 4 | 2 | 4 |
| B0D4 队伍位置标记请求 | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B0DC 按投射物索引分派的火箭控制 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0E5 权威状态缓冲版本确认 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| B0F5 侦察请求与视向校验 | table | 3 | 2 | 2 | 2 | 2 | 3 |
| B106 按模式转交嵌套字节流 | table | 2 | 0 | 0 | 0 | 0 | 2 |
| B107 AC 客户端队列消息 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| B10B 移出会话原因和文本 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| B11D 探测更新中的单位对位表 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| B12E 地形高度核对请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B13F 履带式爆破车引爆请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B145 步兵控制状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B16B 方向计算的空间参考点 | table | 2 | 1 | 2 | 2 | 1 | 2 |
| D002 步兵成员位置 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| D005 步兵目标指定 | table | 3 | 2 | 3 | 3 | 2 | 3 |
| D006 步兵成员相位转换 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| D007 步兵成员槽清理通知 | table | 2 | 0 | 1 | 1 | 1 | 2 |
| D008 步兵成员状态迁移 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| D009 步兵对象阶段与清理条件 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| D00A 步兵成员参考位置 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| D00B 步兵成员运动乘数 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| D00F 单位附加物配置 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| D01F 炮弹空爆特效 | table | 3 | 3 | 3 | 3 | 2 | 3 |
| D020 联动炮塔双分量控制更新 | table | 4 | 3 | 3 | 3 | 3 | 4 |
| D039 延迟复制对象构造数据 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D03E 一组 32 位和三组 96 位 | table | 4 | 0 | 0 | 0 | 0 | 4 |
| D03F 过场动画计时状态 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D041 武器槽瞄准参考点与角度缓存控制 | table | 3 | 3 | 3 | 3 | 2 | 3 |
| D043 回放镜头参数 | table | 7 | 7 | 7 | 7 | 7 | 7 |
| D044 相机控制列表槽同步 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| D045 设置本地玩家编号 | table | 2 | 1 | 2 | 2 | 0 | 2 |
| D046 单位武器装填事件 | table | 2 | 0 | 0 | 0 | 0 | 2 |
| D047 航空发动机分槽状态；转速解释为候选，精确单位未定 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D048 飞机碰撞点特效批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D04A 座舱仪表输入快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D079 单位异步切换关联通知 | table | 2 | 1 | 2 | 2 | 2 | 2 |
| D089 贴花列表处理模式 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| D08E 定向自毁特效 | table | 4 | 4 | 4 | 4 | 3 | 4 |
| D0AD 单位延迟状态同步 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D0FE 命中回放记录 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| D11B 连杀奖励规则开关 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D136 回放反射对象更新批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D137 回放单位分型快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D146 回放 VR 双手姿态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D171 当前选定的锁定目标引用 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| D178 飞行模型燃油位流 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F010 退出任务请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F015 爆炸与损伤效果的条件更新 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F016 损伤烟雾特效 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F017 损伤火焰特效 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F018 地面载具简化击毁通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F01A 单发请求的触发组与成员选择 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F01B 地面武器开始射击 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F01C 停火事件（事件可重复，条数不能用于推算射击次数） | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F026 炮塔轴 0 控制值覆盖 | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F027 炮塔轴 1 控制值覆盖 | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F028 任务触发动作 | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F02D 反射数据批次，含玩家槽位记录 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F02F 单位重生请求 | table | 3 | 3 | 3 | 3 | 1 | 3 |
| F030 单位重生 | table | 11 | 3 | 5 | 5 | 3 | 11 |
| F031 损伤部件状态更新 | table | 4 | 3 | 4 | 4 | 2 | 4 |
| F032 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F033 维修相关通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F037 探测对象的本地选取计时 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F038 所属玩家视向与附加状态 | partial | 13 | 6 | 9 | 5 | 4 | 0 |
| F03B 脚本 HUD 提示 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F04B 单位死亡事件（死亡通知不等于实体销毁） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F04D 飞机爆炸事件与燃油缩放 | table | 5 | 2 | 5 | 5 | 4 | 5 |
| F04E 单位死亡位置 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F04F 损伤碎块版本检查 | table | 3 | 2 | 3 | 3 | 1 | 3 |
| F050 单位弃车或跳伞处理 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F052 武器槽水平角与俯仰角 | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F053 单位补给通知请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F054 单位补给通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F055 双方任务结果 | table | 2 | 0 | 2 | 2 | 2 | 2 |
| F056 暴击战报 | table | 6 | 4 | 4 | 4 | 2 | 6 |
| F058 击毁战报 | table | 16 | 2 | 3 | 3 | 3 | 16 |
| F05B 相机切换等路径的上下文对象引用 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F05D 结算阶段通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F05E 服务器退出通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F061 起落架相关状态与三个选择位 | table | 6 | 6 | 6 | 6 | 5 | 6 |
| F06A 任务对话及阵营筛选 | table | 4 | 4 | 4 | 4 | 1 | 4 |
| F06B ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F06F 接收标记和最近一次标志 | table | 1 | 0 | 1 | 1 | 1 | 1 |
| F070 武器槽水平角与俯仰角 | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F071 空中重新装填请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F073 地面单位批量位置同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F074 地面单位运动同步变体 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F075 飞机后勤黑屏过渡触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F076 后勤动作汇总触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F077 后勤动作组合 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F078 连击解锁奖励通知 | table | 5 | 5 | 5 | 5 | 0 | 5 |
| F07A 阵营任务指标 | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F07C 共用任务计时值 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F07E 航空无线电话音请求 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F07F 目标选择与视向更新 | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F082 单位受损效果参数 | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F08F 单位变换与索引登记 | table | 4 | 3 | 4 | 3 | 3 | 4 |
| F091 ? | table | 2 | 0 | 0 | 0 | 0 | 2 |
| F092 基地被摧毁 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F093 单位版本重新同步 | table | 8 | 2 | 4 | 4 | 3 | 8 |
| F093 单位版本重新同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F094 基地恢复 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F095 基地重置 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F096 任务航点标记移除 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F097 占领状态重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F099 单位关联的特效批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09A 损伤模型部件状态增量 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09B 部件增量基线回执 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09C 武器经济库存增减 | table | 4 | 4 | 4 | 4 | 0 | 4 |
| F09D 本地玩家改装更新 | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F09E 机场装填请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09F 弹带装填完成 | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F0A0 地面武器组单次射击请求 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F0A1 武器装填计划更新 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F0A5 炮兵目标坐标请求 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0A6 指定区域炮击 | table | 4 | 4 | 4 | 4 | 2 | 4 |
| F0A7 攻击目标列表单项重置 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0AA 单记录反射同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AB 受损视觉模型节点更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AC 地面模型毁伤与破坏模型创建 | table | 14 | 1 | 3 | 3 | 2 | 14 |
| F0B1 单位单发事件（齐射时仅凭时间无法确定炮管） | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F0B2 调试绘制线段 | table | 7 | 7 | 7 | 7 | 2 | 7 |
| F0B3 调试绘制球体 | table | 8 | 3 | 8 | 8 | 2 | 8 |
| F0B6 过场计时结束与飞行相机更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0B8 区域效果重建批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BB 损伤模型事件请求（此分派未使用） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BC 损伤模型事件数据 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F0BD 武器弹量绝对值更新 | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F0BF 竞速记录增量 | table | 3 | 3 | 3 | 3 | 1 | 3 |
| F0C0 个人任务结果 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0C1 本地玩家弹药初始化 | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F0C2 携带双方空间参考的命中记录 | table | 3 | 1 | 1 | 1 | 1 | 3 |
| F0C3 开局参数 | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F0C4 请求使用连杀奖励 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0C7 绳索连接待处理引用清除 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0C8 订单道具请求与拒绝答复 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F0C9 指令请求答复 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0CA 协助修理的准备请求 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0CB 损伤模型分型快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0CC 单位观察方向与参考对象状态 | table | 7 | 6 | 7 | 7 | 6 | 7 |
| F0CF 恢复状态与槽位几何同步 | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F0D2 订单获胜结果 | table | 5 | 5 | 5 | 5 | 1 | 5 |
| F0D5 炮手与舰船近防系统模式 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F0D6 带路程限制的地面武器开始射击 | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F0D7 命中位置标记与双对象分支 | table | 9 | 6 | 8 | 8 | 2 | 9 |
| F0D8 地图格点标量入队 | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F0DB 武器位置批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0DD 地面载具扳机组选择请求 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0DF 天气与天光参数同步 | table | 4 | 0 | 1 | 1 | 1 | 4 |
| F0E0 选择治疗部位并更新乘员治疗时间 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E1 驾驶员与炮手换员计时请求 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0E2 地面载具修理请求 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0E3 按单位版本匹配的嵌套状态更新 | partial | 4 | 4 | 4 | 4 | 0 | 0 |
| F0E6 坦克局部冲量与作用点 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0E7 地面模型毁伤效果触发与空间裁切 | table | 3 | 0 | 0 | 0 | 0 | 3 |
| F0E8 地面模型变换更新 | table | 4 | 0 | 0 | 0 | 0 | 4 |
| F0E9 单位命中效果通知 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0EC 任务提示显示或隐藏 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F0ED 拾取物品的本地提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0EF 竞速区段记录序列 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F0F0 定时引信距离设置 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0F6 侦察预设与结果回执 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F0F7 对象物理状态（长布局） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F8 对象物理状态（短布局） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F9 加油相关通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FA 加油汇总标志的条件重写 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FB 舰船单发请求的按炮塔选项 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0FD 切换备用射速 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F0FF 舰船蒸汽特效状态 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F100 独立发动机控制开关 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F101 请求修理帮助的准备状态 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F102 射击统计文本与关联位置 | table | 8 | 0 | 0 | 0 | 0 | 8 |
| F103 控制台命令文本 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F104 命中伤害文字报告 | table | 4 | 4 | 4 | 4 | 1 | 4 |
| F108 红外投射器开关 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F10A 夜视模式切换 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F10C 鱼雷可视对象重建 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F10F 受任务范围限制的目标指示请求 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F111 任务结果通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F112 启动速度增压 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F113 按玩家槽请求炮塔瞄准方向 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F114 炮塔瞄准方向更新 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F115 竞速倒计时重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F116 任务成功或失败 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F117 命中反馈与事件序号 | table | 3 | 2 | 3 | 3 | 3 | 3 |
| F118 部件耗尽提示 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F119 升降光学装置 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F11A 回放投射物分组状态 | partial | 21 | 21 | 15 | 15 | 3 | 0 |
| F11E 支援单位启动与初始变换 | table | 7 | 2 | 7 | 7 | 3 | 7 |
| F11F 隐身状态请求 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F120 友军误伤警告提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F121 主动防护条目与世界位置 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F122 地形变形格点更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F123 地形修改分块游程 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F124 推土铲目标状态 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F125 地面武器锁定请求 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F126 地面武器锁定请求 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F127 协助灭火的准备请求 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F128 请求灭火帮助的开关 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F129 支援单位启用状态与弹射器 | table | 5 | 5 | 5 | 5 | 3 | 5 |
| F12A 瞄具距离设置 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F12F 地形核对位置和双高度网格 | partial | 13 | 12 | 13 | 13 | 0 | 0 |
| F130 对抗措施触发与烟幕反馈 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F131 动作栏当前快捷动作 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F132 主动防护导致射击失败的提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F133 单位相关爆炸通知 | table | 4 | 1 | 3 | 3 | 3 | 4 |
| F134 支援飞机切换请求的槽号 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F139 舰船主副武器扳机联动 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F13A 地面模型毁伤提示的索引与比例 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F13B 回放损伤模型部件快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F13C 命中反馈与事件序号 | table | 4 | 3 | 4 | 4 | 1 | 4 |
| F13D 地面载具残骸切除随机种子 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F13E 飞机受击拖迹效果 | table | 4 | 4 | 4 | 4 | 3 | 4 |
| F140 单位控制关联清除与目标选择 | table | 2 | 0 | 1 | 1 | 1 | 2 |
| F141 无人机目标指示点请求 | table | 2 | 1 | 1 | 1 | 1 | 2 |
| F142 限时 HUD 与战术地图标记 | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F143 基准测试模式设置 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F144 单位受击方向与效果掩码 | table | 4 | 4 | 4 | 4 | 0 | 4 |
| F148 任务指定音乐事件 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F14B 损伤模型条目状态与效果选择 | table | 6 | 3 | 6 | 6 | 5 | 6 |
| F14C 舰船部件损伤效果控制 | table | 4 | 1 | 4 | 4 | 4 | 4 |
| F14D 潜望镜启用请求 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F14F 策略命令节点插入（指定槽） | table | 7 | 7 | 7 | 7 | 2 | 7 |
| F150 策略命令节点清理（指定槽） | table | 3 | 3 | 3 | 3 | 1 | 3 |
| F151 烟花使用事件 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F152 烟花使用流程的后续通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F153 客户端消息，业务未定 | table | 6 | 0 | 1 | 1 | 1 | 6 |
| F154 潜艇声学诱饵与舰船红外对抗共用触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F155 指定槽的策略命令队列快照 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F156 单位损伤显示状态与责任对象引用 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F157 严重毁伤战报 | table | 5 | 2 | 2 | 2 | 2 | 5 |
| F158 任务支援单位重生 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F159 舰船命中与装甲阻挡事件 | table | 3 | 2 | 2 | 2 | 1 | 3 |
| F15B 舰船电子战状态更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F15D 引信模式索引 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F15E 舰船暴击事件与阵亡乘员增量 | table | 2 | 2 | 2 | 2 | 0 | 2 |
| F15F 弹丸命中与爆炸回放快照 | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F160 舰船电子战 · 按索引标记受抑制投射物 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F161 批量置位装填组 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F162 舰船命中反馈 · 跳弹或未击穿 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F163 按键装填提示的可见性 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F164 策略命令节点插入（无槽前缀） | table | 5 | 5 | 5 | 5 | 2 | 5 |
| F165 策略命令节点清理（无槽前缀） | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F166 舰船寻路目标记录列表 | table | 1 | 0 | 0 | 0 | 0 | 1 |
| F167 策略模式舰船操作状态 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F168 烟幕停用 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F169 地面模型乘员命中与更新条件 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F16A 相机视线世界参考点与 HUD 投影 | table | 3 | 3 | 3 | 3 | 3 | 3 |
| F16C 坦克替代操控模式 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F16D 舰船反向推进控制与复位 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F16E 鱼雷瞄具开关与双分量状态 | table | 2 | 2 | 2 | 2 | 2 | 2 |
| F16F 装填控制标志 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F170 装填组计划值复位 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F172 目标引用中继 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F173 深水炸弹起爆深度设置 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F174 按触发类别停用导引头 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F175 导引头跟踪状态切换 | table | 3 | 3 | 3 | 3 | 2 | 3 |
| F176 舰船鱼雷命中特殊提示 | table | 1 | 1 | 1 | 1 | 0 | 1 |
| F177 弹体第一视角相机控制 | table | 1 | 1 | 1 | 1 | 1 | 1 |
| F179 无线电探测界面通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17A 武器对象的双字节缓存更新 | table | 3 | 3 | 3 | 3 | 0 | 3 |
| F17B 武器故障及重新装填提示路径 | table | 2 | 2 | 2 | 2 | 1 | 2 |
| F17C 弹丸生成批次与属性键序列 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17D 武器槽选择记录的应用与删除 | table | 4 | 4 | 4 | 4 | 1 | 4 |

## 已核字段与候选消息的局部证据

以下名称是用途标签。候选编号仅确认局部操作。

B091 与 B092 共用查找键。位集分支按信封槽 s 取字 s >> 5，位为 1 << (s & 31)。B091 要求本地标签等于 #2 且不同于 #3，扩容成功或容量足够后置位，仅首次增加计数。负计时改为 2。另一模式直接增加计数并置计时为 4。B092 要求标签等于 #2 且槽有效且已置位，清位减一，计数不再为正时清空并置计时为 −1。本地标签是单位权威版本。计时单位待核。

- B001 (associated) · `1=ringReadCursor`
- B00C (associated) · `1=firstCursor, 2=secondCursor, 3=syncStream`
- B013 (associated) · `2=objectReference, 4=?`
- B01D (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=?, 9=?, 10=?, 11=?, 12=?, 13=?, 14=?, 15=?, 16=?, 17=?, 18=?, 19=?, 20=?, 21=?`
- B01E (associated) · `1=resultReason, 2=selectionText1, 3=selectionText2, 4=selectionValue`
- B02C (associated) · `1=speed, 2=realtimeTriggers`
- B03D (associated) · `6=objectReference`
- B068 (associated) · `1=missionEvent, 2=eventArgA, 3=eventArgB`
- B072 (associated) · `1=senderIndex, 2=flag, 3=category, 4=packedCommand, 5=selector, 6=objectReference`
- B088 (associated) · `1=flag, 2=category, 3=packedCommand, 4=selector, 5=objectReference`
- B091 (associated) · `1=unitKey, 2=requiredVersion, 3=excludedVersion`
- B092 (associated) · `1=unitKey, 2=requiredVersion`
- B095 (associated) · `1=processed, 2=unmatched, 3=untestable, 4=smallDeviation, 5=largeDeviation, 6=duplicate, 7=?`
- B098 (associated) · `3=unitName, 5=?, 7=?`
- B0C5 (associated) · `1=?, 2=?`
- B0C6 (associated) · `1=objectReference`
- B0D3 (associated) · `1=sourceIndex, 2=category, 3=scatteredPosition, 4=blinkDuration`
- B0E5 (associated) · `1=confirmedVersion`
- B0F5 (associated) · `1=objectReference, 2=objectReference`
- B107 (associated) · `1=queueStream, 2=queueTag`
- B10B (associated) · `1=message, 2=kickReason`
- B11D (associated) · `1=unitKey, 2=detectionBits`
- B16B (associated) · `1=referencePoint, 2=?`
- D002 (associated) · `1=memberIndex, 2=position`
- D005 (associated) · `1=memberIndex, 2=objectReference, 3=?`
- D007 (associated) · `2=?`
- D008 (associated) · `1=memberIndex, 2=stateInput`
- D009 (associated) · `1=phaseCode`
- D00A (associated) · `1=memberIndex, 2=referencePosition`
- D00B (associated) · `1=memberIndex, 2=motionMultiplier`
- D00F (associated) · `1=attachablesBlock`
- D01F (associated) · `1=position, 2=scale, 3=effectId`
- D020 (associated) · `1=turretIndex, 2=control0, 3=control1`
- D03F (associated) · `1=cutsceneTimerState`
- D041 (associated) · `1=slot, 2=usePoint, 3=referencePoint`
- D043 (associated) · `1=cameraOrientation, 2=cameraOffset, 3=projectionScale, 4=cameraLocalOffset, 5=aimDirection, 6=cameraStateBit, 7=objectReference`
- D044 (associated) · `1=cameraListSlot`
- D045 (associated) · `1=localPlayer, 2=?`
- D079 (associated) · `1=unitKey, 2=?`
- D089 (associated) · `1=decalBlock, 2=mode`
- D08E (associated) · `1=effectId, 2=position, 3=scale, 4=direction`
- D0AD (associated) · `1=delayed`
- D11B (associated) · `1=useKillStreaks`
- D171 (associated) · `1=objectReference`
- F015 (associated) · `1=effectCondition, 2=selector + data`
- F016 (associated) · `1=partIndex`
- F017 (associated) · `1=partIndex`
- F01A (associated) · `1=triggerGroup, 2=memberSelector`
- F01B (associated) · `1=trigger, 2=groupAndAmmo`
- F01C (associated) · `1=weaponGroup`
- F026 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F027 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F02F (associated) · `1=base, 2=onPlayer, 3=pos`
- F030 (associated) · `2=position, 6=?, 7=?, 8=spawnBase, 9=spawnArea`
- F031 (associated) · `1=partKey, 2=hashInput, 3=stateSelector, 4=?`
- F037 (associated) · `1=objectReference, 2=objectReference`
- F038 (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=direction, 9=flaggedIndex, 10=scalar, 11=present, 12=objectReference, 13=normalized`
- F04D (associated) · `1=mode, 2=fuelIndex, 3=?, 4=?, 5=?`
- F04E (associated) · `1=deathPosition`
- F04F (associated) · `1=fragmentIndex, 2=unitVersion, 3=?`
- F052 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F055 (associated) · `1=?, 2=?`
- F056 (associated) · `1=objectReference, 4=objectReference, 5=burnReport, 6=reportByte`
- F058 (associated) · `3=objectReference, 4=objectReference, 8=?`
- F061 (associated) · `1=unitVersion, 2=pairSelectorA, 3=pairSelectorB, 4=pairSelectorC, 5=gearControlBit, 6=gearUpdateMode`
- F06A (associated) · `1=message, 2=speaker, 3=teamIdx, 4=showInGame`
- F06F (unknown) · `1=?`
- F070 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F077 (associated) · `1=actionFlags`
- F078 (associated) · `1=playerId, 2=unlockKey, 3=stage, 4=wp, 5=exp`
- F07A (associated) · `1=updateSequence, 2=team, 3=innerStream`
- F07C (associated) · `1=updateSequence, 2=timers`
- F07F (associated) · `1=targetRef, 2=direction, 3=scale`
- F082 (associated) · `1=countEffects, 2=delay, 3=offset, 4=radiusOffset`
- F08F (associated) · `1=translation, 2=rotation, 3=registrationIndex, 4=?`
- F093 (associated) · `1=objectKey, 6=unitVersion, 7=?, 8=?`
- F095 (associated) · `1=team, 2=disableAfter`
- F09C (associated) · `1=economyKey, 2=lookupA, 3=lookupB, 4=quantityDelta`
- F09F (associated) · `1=triggerNo, 2=gunNo, 3=beltRounds`
- F0A0 (associated) · `1=trigger`
- F0A1 (associated) · `1=triggerGroup, 2=reloadTime`
- F0A5 (associated) · `1=artilleryPoint`
- F0A6 (associated) · `1=targetCenter, 2=seed, 3=startTime, 4=lookupKey`
- F0A7 (associated) · `1=objectReference`
- F0AC (associated) · `1=?, 12=damageTypeInput, 14=?`
- F0B1 (associated) · `1=weaponSlot, 2=beltIdx, 3=beltCounterPhase`
- F0B2 (associated) · `1=p0, 2=p1, 3=color0, 4=color1, 5=color2, 6=color3, 7=displayParam`
- F0B3 (associated) · `1=center, 2=radius, 3=?, 4=?, 5=?, 6=?, 7=?, 8=displayParam`
- F0BC (associated) · `1=objectRef, 2=eventStream`
- F0BD (associated) · `1=weaponSlot, 2=ammoIndex, 3=ammoCount`
- F0BF (associated) · `1=recordIndex, 2=rangeId, 3=delta`
- F0C0 (associated) · `1=missionResultPath, 2=resultBit`
- F0C2 (associated) · `1=objectReference`
- F0C7 (associated) · `1=objectReference`
- F0C8 (associated) · `1=orderItem`
- F0CA (associated) · `1=repairAssistee, 2=requestedState`
- F0CC (associated) · `1=rotation, 2=relativeOffset, 3=direction, 4=?, 5=viewScalar, 6=resolveReference, 7=objectReference`
- F0CF (associated) · `1=slot, 2=point, 3=transform, 4=updateHistory`
- F0D2 (associated) · `1=player, 2=orderId, 3=score, 4=wp, 5=exp`
- F0D5 (associated) · `1=mode, 2=branch`
- F0D6 (associated) · `1=trigger, 2=groupPair, 3=distanceLimit`
- F0D7 (associated) · `1=markerPoint, 2=?, 3=?, 4=rangeSelector, 5=markerScalar, 8=markerType, 9=objectKeyA, 10=objectKeyB`
- F0D8 (associated) · `1=mapPoint, 2=queuedScalar, 3=exclusionTag`
- F0DF (associated) · `4=?`
- F0E1 (associated) · `1=crewTimerRequest`
- F0E2 (associated) · `1=start, 2=withMedkit`
- F0E3 (associated) · `1=unitVersion, 2=stateScalar, 3=matchKey, 4=stateStream`
- F0E6 (associated) · `1=localImpulse, 2=localPoint`
- F0E9 (associated) · `1=hitEffectStream`
- F0EF (associated) · `1=recordIndex, 2=recordValues`
- F0F0 (associated) · `1=distanceMeters`
- F0F6 (associated) · `1=onlyBinocularUse, 2=success`
- F0FB (associated) · `1=singleShotByTurret`
- F0FD (associated) · `1=isAlternativeShotFreq`
- F0FF (associated) · `1=steamState`
- F100 (associated) · `1=isSeparatedEnginesControl`
- F101 (associated) · `1=repairAssistant, 2=requestedState`
- F103 (associated) · `1=consoleText`
- F104 (associated) · `1=unitRef, 2=partNameIndex, 3=level, 4=source`
- F108 (associated) · `1=irProjectorEnabled`
- F10A (associated) · `1=requestedMode, 2=previousMode`
- F10F (associated) · `1=designation`
- F114 (associated) · `1=aimDirection`
- F116 (associated) · `1=statusInput`
- F117 (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=?`
- F118 (associated) · `1=unitRef, 2=partNameIndex`
- F119 (associated) · `1=opticsRequest`
- F11A (associated) · `rockets.count=count, rockets.flagA=flagA, rockets.positionOnly=positionOnly, rockets.handle=handle, rockets.positionWidth=positionWidth, rockets.position=position, rockets.dynamic=dynamic, bombs.count=count, bombs.flagA=flagA, bombs.positionOnly=positionOnly, bombs.handle=handle, bombs.positionWidth=positionWidth, bombs.position=position, bombs.dynamic=dynamic, torpedoes.count=count, torpedoes.flagA=flagA, torpedoes.positionOnly=positionOnly, torpedoes.handle=handle, torpedoes.positionWidth=positionWidth, torpedoes.position=position, torpedoes.dynamic=dynamic`
- F11E (associated) · `1=?, 2=slotSelector, 3=?, 4=branch, 5=?, 6=?, 7=?`
- F11F (associated) · `1=stealthEnabled`
- F121 (associated) · `1=protectionIndex, 2=worldPoint`
- F124 (associated) · `1=shovelRequest`
- F125 (associated) · `1=lockRequest, 2=weaponTrigger`
- F126 (associated) · `1=lockRequest, 2=weaponTrigger`
- F127 (associated) · `1=extinguishAssistee, 2=requestedState`
- F128 (associated) · `1=extinguishAssistant, 2=requestedState`
- F129 (associated) · `1=enabled, 2=supportSlot, 3=catapult, 4=switchRequested, 5=supportState`
- F12A (associated) · `1=sightDistance`
- F12F (associated) · `1=unitPos, 2=transform, 3=width, 4=height, 5=minLevel, 6=minDigLevel, 7=maxLevel, 8=?, 9=zeroHeightCode, 10=minDigHeight, 11=center, 12=radius, 13=spacing`
- F131 (associated) · `1=actionIndex`
- F133 (associated) · `1=weaponReferencePair, 2=?, 3=?`
- F139 (associated) · `1=arePriSecTriggersCombined`
- F13A (associated) · `2=partIndex, 3=ratio`
- F13C (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=feedbackParam, 4=?`
- F13D (associated) · `1=wreckSeed`
- F13E (associated) · `1=effectSelector, 2=partIndex, 3=durationSeconds, 4=localPoint`
- F140 (associated) · `1=?`
- F141 (associated) · `1=objectReference`
- F142 (associated) · `1=worldPoint, 2=markerId, 3=markerType`
- F143 (associated) · `1=forceBenchmark`
- F144 (associated) · `1=directionByteA, 2=directionByteB, 3=directionByteC, 4=effectFlags`
- F148 (associated) · `1=evName`
- F14B (associated) · `1=?, 2=?, 3=?, 4=damageObjectIndex, 5=damageEntryIndex, 6=entryArgument`
- F14C (associated) · `1=entryKey, 3=?, 4=?, 5=?`
- F14D (associated) · `1=periscopeRequest`
- F14F (associated) · `1=slot, 2=flag, 3=command, 4=extra, 5=position, 6=nodeParam, 7=sequence`
- F150 (associated) · `1=slot, 2=flag, 3=nodeParam`
- F153 (unknown) · `6=?`
- F155 (associated) · `1=slot, 2=commandQueue`
- F156 (associated) · `1=groupStream`
- F157 (associated) · `1=objectReference, 4=objectReference`
- F158 (associated) · `1=respawnFlag, 2=matchValue`
- F159 (associated) · `1=objectReference, 2=eventKey`
- F15D (associated) · `1=fuseModeIndex`
- F15E (associated) · `1=eventKey, 2=crewKilledDelta`
- F15F (associated) · `1=objectRefA, 2=innerStream, 3=objectRefB`
- F162 (associated) · `1=ricochetSelector`
- F163 (associated) · `1=hintVisibility`
- F164 (associated) · `1=flag, 2=command, 3=position, 4=nodeParam, 5=sequence`
- F165 (associated) · `1=flag, 2=nodeParam`
- F167 (associated) · `1=shipStrategyAction`
- F169 (associated) · `1=crewHitUpdateFlag`
- F16A (associated) · `1=cameraScalar, 2=projectionEnabled, 3=worldPoint`
- F16C (associated) · `1=isEnableAlternativeTankControl`
- F16D (associated) · `1=engineControl`
- F16E (associated) · `1=enabled, 2=sightPair`
- F170 (associated) · `1=groupIndex`
- F172 (associated) · `1=objectRef`
- F173 (associated) · `1=dcExplosionDepth`
- F174 (associated) · `1=triggerCategory`
- F175 (associated) · `1=trackingId, 2=triggerGroup, 3=time`
- F176 (associated) · `1=hintSelector`
- F177 (associated) · `1=fpvShellCameraControlEnabled`
- F17A (associated) · `1=weaponIndex, 2=cacheKey, 3=result`
- F17B (associated) · `1=weaponIndex, 2=addend`
- F17D (associated) · `1=key, 2=apply, 3=matchAndSlot, 4=timeCode`

## 处理器单字段测试

从分派入口执行时，只改动一个字段，比较两次指令轨迹。对象和全局量使用测试值。读取器的缺位测试另列。JSON 中 sharedLoad 表示静态索引与入口轨迹命中同一读取指令。checks 列出额外断言，不代表整个公式或所有条件均已验证。

入口表示从分派函数实际读到该字段。局部表示从候选读取指令单独执行，未证明入口可达。未读表示入口路径提前结束、被条件挡住或传递地址后停止。无入口表示尚未定位处理器。

差异标记包括写入轨迹、分支、算术或位运算，以及调用现场。调用现场含寄存器和栈快照，不能单凭变化认定产生了脚本事件。未知调用处停止。F114 的 atan2 使用替代函数。F0C8 的模拟在提交前停止，未发送消息。

表中采用 JSON 的 stateProbe。脚本从提前返回前的比较和空引用生成测试状态，固定状态后每次只改变一个字段。sharedLoad 表示入口读取指令也在静态索引中。differential 保留原始对照。调用栈采集范围扩大，新增差异可能来自采集范围变化。

F056 的第 5 项为零时显示普通重创，非零时选择起火重创。第 6 项原样传递。F061 的第 5 项在单位标志 0x10 置位时写 0.0 或 1.0，否则先写 −1.0，再进入版本处理。F163 仅在 0x100 置位且 0x10 清除时更新装填提示。

**跨函数对照**　crossProbe 在相同合成初态下改变单个字段。executed 继续执行被调用函数，assumed 使用按调用方检查构造的返回值。✓ 表示至少一对对照均返回。差异合并自各路径，可能包含中断前的观察，不能据此认定事件已发送。前面的入口和局部标签保留原始测试范围。

**F061 起落架更新**　单位标志 0x10 清除且版本处理后状态为 1 时，令 b 为第 5 位。第 6 位清除时只写一个槽。置位时，若控制器模式字节不为 1，三个槽均写 1.0。模式为 1 时，取更新函数返回的有效区间 [L,H]。若 L ≤ b ≤ H，令 y=b，否则 y=1−b。三个槽均写 y。有关联对象时，模式 1 下计算 q=clamp(trunc(255y),0,255)，新标志为 q/255 > 0.01。其他模式新标志为真。与旧标志不同时进入状态变化处理。onGearStateChange 属于后续更新路径，单条收件不能证明事件已发出。

## 字段证据与计算

JSON 身份键由编号、写入器、读取器及字段号组成。W 是写入组，R 是独立读取分支，A 是处理器字段流，P 是提交链上的同偏移写入候选。W/R/A 来自 2.63.0.50，P 来自 2.63.0.54，需匹配整组原语。P 不能单独证明赋值生效。位宽和原始位读写不代表已知物理单位或量化。

| 字段 | 用途 | 证据 | 编码 → 解码 | 生效条件或效果 | 初始字节 | 处理路径与差异 |
|---|---|---|---|---|---|---|
| B001 #1 | ringReadCursor | WAP | u8 → u8 | — | 00 | 局部 |
| B00C #1 | firstCursor | WA | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 写入 / 假设返回值 ✓ 调用现场 |
| B00C #2 | secondCursor | WA | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 调用现场, 写入 / 假设返回值 ✓ 调用现场 |
| B00C #3 | syncStream | W | S → S | — | ? | 未读 |
| B013 #1 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| B013 #2 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 分支 |
| B013 #3 | ? | WRAP | ? → ? | — | 0000 | 局部 |
| B013 #4 | ? | W | bit → bit | — | 00 | 局部 |
| B01D #1 | ? | WR | T → T | — | ? | 无入口 |
| B01D #2 | ? | WR | T → T | — | ? | 无入口 |
| B01D #3 | ? | WR | B → B | — | ? | 无入口 |
| B01D #4 | ? | WR | T → T | — | ? | 无入口 |
| B01D #5 | ? | WR | B → B | — | ? | 无入口 |
| B01D #6 | ? | WR | u8 → u8 | — | ? | 无入口 |
| B01D #7 | ? | WR | S → S | — | ? | 无入口 |
| B01D #8 | ? | WR | bits32 → bits32 | — | ? | 无入口 |
| B01D #9 | ? | WR | bits32 → bits32 | — | ? | 无入口 |
| B01D #10 | ? | WR | f32 → f32 | — | ? | 无入口 |
| B01D #11 | ? | WR | f32 → f32 | — | ? | 无入口 |
| B01D #12 | ? | W | bit → bit | — | ? | 无入口 |
| B01D #13 | ? | WR | f32 → f32 | — | ? | 无入口 |
| B01D #14 | ? | WR | bits16 → bits16 | — | ? | 无入口 |
| B01D #15 | ? | W | bit → bit | — | ? | 无入口 |
| B01D #16 | ? | W | bit → bit | — | ? | 无入口 |
| B01D #17 | ? | WR | T → T | — | ? | 无入口 |
| B01D #18 | ? | WR | T → T | — | ? | 无入口 |
| B01D #19 | ? | WR | bits32 → bits32 | — | ? | 无入口 |
| B01D #20 | ? | W | bits96 → bits96 | — | ? | 无入口 |
| B01D #21 | ? | WR | bits32 → bits32 | — | ? | 无入口 |
| B01E #1 | resultReason | WRA | u8 → u8 | accept iff resultReason == 0; notify on rejection too | 00 | 入口 · 分支 · 调用现场 · 运算 · 写入 / 跨函数 分支, 调用现场, 运算, 写入 / 假设返回值 ✓ 分支, 调用现场, 运算, 写入 |
| B01E #2 | selectionText1 | WRA | T → T | resultReason == 0 | ? | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| B01E #3 | selectionText2 | WRA | T → T | resultReason == 0 | ? | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| B01E #4 | selectionValue | WRA | bits32 → bits32 | resultReason == 0 | 00000000 | 入口 · 写入 / 跨函数 写入 / 假设返回值 ✓ 调用现场, 写入 |
| B02C #1 | speed | WAP | f32 → f32 | enabled and 0 &lt;= speed &lt; 10 | 00000000 | 入口 · 调用现场 · 运算 · 写入 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| B02C #2 | realtimeTriggers | W | bit → bit | — | 00 | 入口 · 调用现场 · 写入 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| B03D #1 | ? | WRA | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| B03D #2 | ? | WRA | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| B03D #3 | ? | WRA | ? → ? | — | ? | 入口 · 调用现场 / 跨函数 调用现场 |
| B03D #4 | ? | WRA | ? → ? | — | ? | 入口 · 调用现场 / 跨函数 调用现场 |
| B03D #5 | ? | WRA | ? → ? | — | ? | 入口 · 调用现场 / 跨函数 调用现场 |
| B03D #6 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | 入口 · 调用现场 / 跨函数 调用现场 |
| B03D #7 | ? | WRA | ? → ? | — | ? | 入口 · 写入 |
| B03D #8 | ? | WR | ? → ? | — | ? | 入口 · 写入 |
| B03D #9 | ? | WR | ? → ? | — | ? | 未读 |
| B062 #1 | ? | WAP | ? → ? | — | 00000000 | 局部 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| B063 #1 | ? | W | ? → ? | — | ? | 未读 / 跨函数 分支, 运算 |
| B067 #1 | ? | WAP | ? → ? | — | 0000 | 入口 · 分支 · 调用现场 · 运算 / 假设返回值 ✓ 调用现场 |
| B067 #2 | ? | WAP | ? → ? | — | 00 | 局部 |
| B068 #1 | missionEvent | WP | u32 → u32 | unsigned event &lt;= 13 | 00000000 | 局部 / 跨函数 分支, 调用现场, 运算 |
| B068 #2 | eventArgA | WP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 |
| B068 #3 | eventArgB | WP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 |
| B06E #1 | ? | WAP | ? → ? | — | 00000000 | 入口 · 分支 · 调用现场 |
| B06E #2 | ? | WAP | ? → ? | — | 00000000 | 入口 / 跨函数 ✓ 调用现场 |
| B072 #1 | senderIndex | WRP | bits32 → bits32 | — | 00000000 | 未读 |
| B072 #2 | flag | W | bit → bit | — | 00 | 未读 |
| B072 #3 | category | WRP | bits32 → bits32 | — | 00000000 | 未读 |
| B072 #4 | packedCommand | WRP | bits32 → bits32 | — | 00000000 | 未读 / 跨函数 ✓ 分支 |
| B072 #5 | selector | WRP | bits32 → bits32 | — | 00000000 | 未读 / 跨函数 ✓ 分支 |
| B072 #6 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 未读 |
| B072 #7 | ? | WRP | ? → ? | — | 00000000 | 未读 |
| B072 #8 | ? | WRP | ? → ? | — | 00000000 | 未读 |
| B07B #1 | ? | WP | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| B07B #2 | ? | WP | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| B07B #3 | ? | WP | ? → ? | — | 00 | 入口 / 跨函数  |
| B07D #1 | ? | WP | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| B07D #2 | ? | WP | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| B083 #1 | ? | WRAP | ? → ? | — | 00000000 | 入口 |
| B083 #2 | ? | WRAP | ? → ? | — | 00000000 | 局部 |
| B083 #3 | ? | WRAP | ? → ? | — | 00000000 | 入口 · 分支 |
| B083 #4 | ? | WRAP | ? → ? | — | 00000000 | 入口 · 分支 |
| B083 #5 | ? | WRAP | ? → ? | — | 00000000 | 入口 · 分支 |
| B083 #6 | ? | WRAP | ? → ? | — | 00000000 | 局部 |
| B083 #7 | ? | WRP | ? → ? | — | 00 | 未读 |
| B088 #1 | flag | W | bit → bit | — | 00 | 局部 |
| B088 #2 | category | WRP | bits32 → bits32 | — | 00000000 | 局部 |
| B088 #3 | packedCommand | WRP | bits32 → bits32 | — | 00000000 | 入口 · 分支 · 运算 |
| B088 #4 | selector | WRP | bits32 → bits32 | — | 00000000 | 入口 · 分支 |
| B088 #5 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 |
| B088 #6 | ? | WRP | ? → ? | — | 00000000 | 局部 |
| B088 #7 | ? | WRP | ? → ? | — | 00000000 | 局部 |
| B090 #1 | ? | WA | ? → ? | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算 |
| B090 #2 | ? | WA | ? → ? | — | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 |
| B091 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds | 0000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| B091 #2 | requiredVersion | WP | u8 → u8 | if mode & 4: tag == #2 | 00 | 局部 / 假设返回值 ✓ 调用现场 |
| B091 #3 | excludedVersion | WP | u8 → u8 | if mode & 4: tag != #3 | 00 | 局部 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| B092 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds | 0000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| B092 #2 | requiredVersion | WP | u8 → u8 | tag == #2 | 00 | 局部 / 假设返回值 ✓ 分支, 调用现场 |
| B095 #1 | processed | WRAP | u32 → u32 | — | 00000000 | 入口 |
| B095 #2 | unmatched | WRAP | u32 → u32 | — | 00000000 | 局部 |
| B095 #3 | untestable | WRAP | u32 → u32 | — | 00000000 | 局部 |
| B095 #4 | smallDeviation | WRAP | u32 → u32 | — | 00000000 | 局部 |
| B095 #5 | largeDeviation | WRAP | u32 → u32 | — | 00000000 | 局部 |
| B095 #6 | duplicate | WRAP | u32 → u32 | — | 00000000 | 局部 |
| B095 #7 | ? | WRP | u8 → u8 | — | 00 | 未读 |
| B098 #1 | ? | WR | ? → ? | — | 00000000 | 未读 |
| B098 #2 | ? | WR | ? → ? | — | 00000000 | 未读 |
| B098 #3 | unitName | WR | V → V | respawnInfoUpdated -> unitName lookup | ? | 未读 |
| B098 #4 | ? | WR | ? → ? | — | 00000000 | 未读 |
| B098 #5 | ? | W | bit → bit | — | 00 | 未读 |
| B098 #6 | ? | WR | ? → ? | — | 00000000 | 未读 |
| B098 #7 | ? | W | bit → bit | — | 00 | 未读 |
| B098 #8 | ? | WR | ? → ? | — | 00000000 | 未读 |
| B0C5 #1 | ? | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算, 写入 |
| B0C5 #2 | ? | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| B0C6 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 / 跨函数 分支, 调用现场 / 假设返回值 分支, 调用现场 |
| B0C6 #2 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 / 跨函数 ✓ 分支, 运算 |
| B0D0 #1 | ? | W | ? → ? | — | 00 | 未读 |
| B0D1 #1 | ? | W | ? → ? | — | 00 | 无入口 |
| B0D1 #2 | ? | W | ? → ? | — | ? | 无入口 |
| B0D3 #1 | sourceIndex | WRP | u32 → u32 | — | 00000000 | 未读 |
| B0D3 #2 | category | WRAP | u32 → u32 | 0 &lt;= category &lt;= 7 · cache category, position and duration without source index | 00000000 | 入口 · 分支 · 调用现场 · 运算 / 跨函数 ✓ 调用现场, 写入 |
| B0D3 #3 | scatteredPosition | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 未读 / 跨函数 ✓ 写入 |
| B0D3 #4 | blinkDuration | WRAP | f32 → f32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 |
| B0D4 #1 | ? | WAP | ? → ? | — | 00000000 | 入口 · 分支 · 调用现场 / 跨函数  |
| B0D4 #2 | ? | WAP | ? → ? | — | 000000000000000000000000 | 局部 |
| B0E5 #1 | confirmedVersion | WAP | u8 → u8 | — | 00 | 入口 · 写入 |
| B0F5 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| B0F5 #2 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 / 跨函数 调用现场 / 假设返回值 调用现场 |
| B0F5 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| B106 #1 | ? | WA | ? → ? | — | ? | 未读 |
| B106 #2 | ? | WA | ? → ? | — | 00 | 入口 |
| B107 #1 | queueStream | W | S → S | — | ? | 无入口 |
| B107 #2 | queueTag | W | u8 → u8 | — | 00 | 无入口 |
| B10B #1 | message | WA | T → T | — | 0000000000000000 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| B10B #2 | kickReason | WA | u8 → u8 | — | 00 | 入口 · 写入 |
| B11D #1 | unitKey | WA | unitId & 2047 → u16 | — | 0000 | 入口 · 调用现场 / 跨函数 调用现场 |
| B11D #2 | detectionBits | W | S → S | i != j: hi=max(i,j); lo=min(i,j); idx=hi*(hi-1)/2+lo; if in bounds pairs[idx]=1-inputBit[j] | ? | 未读 / 跨函数 分支, 调用现场, 运算 |
| B16B #1 | referencePoint | WAP | 3*f32 → 3*f32 | delta = referencePoint - objectPosition | 000000000000000000000000 | 入口 · 分支 · 运算 · 写入 |
| B16B #2 | ? | WAP | bits32 → bits32 | (flags & 0x100) == 0 | 00000000 | 入口 · 写入 |
| D002 #1 | memberIndex | WAP | bits32 → bits32 | — | ? | 入口 |
| D002 #2 | position | WAP | 3*f32 → 3*f32 | cleanup: if squaredDistance > 10000 use reference + memberOffset | ? | 局部 |
| D005 #1 | memberIndex | WAP | u32 → u32 | unsigned index &lt; count | 00000000 | 入口 |
| D005 #2 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 |
| D005 #3 | ? | WAP | bits32 → bits32 | — | 00000000 | 局部 |
| D006 #1 | ? | WAP | ? → ? | — | 00000000 | 入口 · 分支 · 调用现场 · 运算 · 写入 / 跨函数 运算, 写入 |
| D007 #1 | ? | WAP | ? → ? | — | 00000000 | 入口 · 分支 · 调用现场 · 运算 / 跨函数 运算 |
| D007 #2 | ? | W | bit → bit | — | 00 | 入口 · 分支 · 运算 · 写入 / 跨函数  |
| D008 #1 | memberIndex | WAP | bits32 → bits32 | — | 00000000 | 入口 · 分支 · 运算 · 写入 |
| D008 #2 | stateInput | WAP | i32 → i32 | y = x if old not in (7,8) or x >= 12 else (8 if 4 &lt;= x &lt;= 6 else 7). Clear non-null member link for old in (7,8). Reset group slot if y in (4,5) or (y == 6 and groupFlag). Store y in both slots. | 00000000 | 入口 · 运算 · 写入 |
| D009 #1 | phaseCode | WAP | i32 → i32 | phase >= 12 permits later cleanup | 00000000 | 入口 · 写入 |
| D00A #1 | memberIndex | WAP | bits32 → bits32 | — | ? | 入口 · 分支 · 运算 · 写入 |
| D00A #2 | referencePosition | WAP | 3*f32 → 3*f32 | producer path for state &lt; 12: input + memberOffset; copy once | ? | 入口 · 写入 |
| D00B #1 | memberIndex | WAP | bits32 → bits32 | — | 00000000 | 入口 · 分支 · 运算 · 写入 |
| D00B #2 | motionMultiplier | WAP | f32 → f32 | member.motionMultiplier = x | 00000000 | 入口 · 写入 |
| D00F #1 | attachablesBlock | W | B → B | — | ? | 未读 |
| D01F #1 | position | WAP | 3*f32 → 3*f32 | — | ? | 入口 / 跨函数  / 假设返回值  |
| D01F #2 | scale | WAP | f32 → f32 | — | ? | 入口 / 跨函数  / 假设返回值  |
| D01F #3 | effectId | WAP | i32 → i32 | — | 00000000 | 入口 / 跨函数 分支, 调用现场, 运算 / 假设返回值  |
| D020 #1 | turretIndex | WRAP | bits32 → bits32 | — | ? | 入口 · 分支 · 调用现场 · 运算 · 写入 / 跨函数 ✓ 运算, 写入 / 假设返回值 ✓ 运算, 写入 |
| D020 #2 | control0 | WRAP | f32 → f32 | — | ? | 入口 · 写入 / 跨函数 ✓ 写入 / 假设返回值 ✓ 写入 |
| D020 #3 | control1 | WRAP | f32 → f32 | — | ? | 入口 · 写入 / 跨函数 ✓ 写入 / 假设返回值 ✓ 写入 |
| D020 #4 | ? | WRP | ? → ? | — | ? | 未读 |
| D03E #1 | ? | WR | ? → ? | — | ? | 未读 |
| D03E #2 | ? | W | ? → ? | — | ? | 未读 |
| D03E #3 | ? | W | ? → ? | — | ? | 未读 |
| D03E #4 | ? | W | ? → ? | — | ? | 未读 |
| D03F #1 | cutsceneTimerState | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| D041 #1 | slot | WAP | i16 → i16 | — | 0000 | 入口 · 分支 · 运算 · 写入 |
| D041 #2 | usePoint | W | bit → bit | — | 00 | 入口 · 写入 |
| D041 #3 | referencePoint | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 入口 · 写入 |
| D043 #1 | cameraOrientation | WR | 4*f32 → 4*f32 | xyzw to camera basis, zero quaternion uses identity on the matrix path | ? | 入口 · 写入 |
| D043 #2 | cameraOffset | W | 3*f32 → 3*f32 | eye = resolved origin + world-axis offset before smoothing | ? | 入口 · 写入 |
| D043 #3 | projectionScale | WR | f32 → f32 | FOV degrees = 2 * atan(1 / scale) * 180 / pi for positive scale | ? | 入口 · 写入 |
| D043 #4 | cameraLocalOffset | W | 3*f32 → 3*f32 | unit-local fallback, camera-specific override possible | ? | 入口 · 写入 |
| D043 #5 | aimDirection | W | 3*f32 → 3*f32 | (cos(a)cos(b), sin(b), -sin(a)cos(b)), inactive branch (1,0,0) | ? | 入口 · 写入 |
| D043 #6 | cameraStateBit | W | bit → bit | does not gate #7 | ? | 入口 · 写入 |
| D043 #7 | objectReference | WR | E → E | start at bit 481 for mask 0xFE, consume 16, 24 or 32 bits according to EID tag | ? | 入口 · 写入 |
| D044 #1 | cameraListSlot | WP | bits32 → bits32 | — | 00000000 | 入口 · 写入 |
| D045 #1 | localPlayer | WP | i32 → i32 | — | 00000000 | 入口 · 分支 · 调用现场 · 运算 / 跨函数  |
| D045 #2 | ? | WP | bits32 → bits32 | — | 00000000 | 局部 |
| D046 #1 | ? | WAP | ? → ? | — | 0000 | 入口 · 分支 |
| D046 #2 | ? | WAP | ? → ? | — | 0000 | 入口 · 分支 |
| D079 #1 | unitKey | WP | u32 → u32 | — | 00000000 | 无入口 |
| D079 #2 | ? | W | bit → bit | — | 00 | 无入口 |
| D089 #1 | decalBlock | W | B → B | — | ? | 未读 / 假设返回值 分支 |
| D089 #2 | mode | WA | u32 → u32 | 0 &lt;= mode &lt;= 3 | ? | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 分支, 调用现场, 运算 |
| D08E #1 | effectId | WRAP | i32 → i32 | — | ? | 局部 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值  |
| D08E #2 | position | WAP | 3*f32 → 3*f32 | — | ? | 入口 / 跨函数 ✓ 调用现场 / 假设返回值 调用现场 |
| D08E #3 | scale | WRP | f32 → f32 | — | ? | 未读 |
| D08E #4 | direction | WP | 3*f32 → 3*f32 | direction feeds basis construction only when supplied | ? | 未读 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| D0AD #1 | delayed | W | bit → bit | — | 00 | 入口 · 调用现场 |
| D0FE #1 | ? | W | ? → ? | — | ? | 无入口 |
| D11B #1 | useKillStreaks | W | bit → bit | — | 00 | 入口 · 写入 |
| D171 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 分支 · 写入 |
| F015 #1 | effectCondition | WAP | i32 → i32 | — | ? | 入口 / 跨函数 分支, 调用现场, 运算, 写入 |
| F015 #2 | selector + data | WAP | 16 + 32 → 16 + 32 | — | ? | 入口 · 写入 / 跨函数 写入 |
| F016 #1 | partIndex | WP | bits32 → bits32 | — | 00000000 | 未读 |
| F017 #1 | partIndex | WP | bits32 → bits32 | — | 00000000 | 未读 |
| F01A #1 | triggerGroup | WAP | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F01A #2 | memberSelector | WAP | i32 → i32 | -1 visits the group, otherwise match the member ordinal | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F01B #1 | trigger | WAP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F01B #2 | groupAndAmmo | WAP | u8 → triggerGroup = q >> 4, ammoGroup = q & 15 | trigger and triggerGroup match · request ammunition group change | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F01C #1 | weaponGroup | WAP | u8 → u8 | — | 00 | 入口 · 分支 · 运算 |
| F026 #1 | axisIndex | WAP | u32 → u32 | — | 00000000 | 入口 · 分支 · 运算 · 写入 |
| F026 #2 | axisSnapshot | WAP | f32 → f32 | — | 00000000 | 入口 · 写入 |
| F026 #3 | enabled | W | bit → bit | — | 00 | 入口 · 分支 · 运算 · 写入 |
| F027 #1 | axisIndex | WAP | u32 → u32 | — | 00000000 | 入口 · 分支 · 运算 · 写入 |
| F027 #2 | axisSnapshot | WAP | f32 → f32 | — | 00000000 | 入口 · 写入 |
| F027 #3 | enabled | W | bit → bit | — | 00 | 入口 · 分支 · 运算 · 写入 |
| F028 #1 | ? | WA | ? → ? | — | ? | 局部 / 跨函数 调用现场, 运算 / 假设返回值 ✓ 调用现场, 运算 |
| F028 #2 | ? | W | ? → ? | — | ? | 未读 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算, 写入 |
| F028 #3 | ? | W | ? → ? | — | ? | 未读 / 假设返回值 运算 |
| F02F #1 | base | WAP | i8 → i8 | — | 00 | 局部 |
| F02F #2 | onPlayer | WAP | i32 → i32 | — | 00000000 | 局部 |
| F02F #3 | pos | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 局部 |
| F030 #1 | ? | WRAP | ? → ? | — | ? | 局部 |
| F030 #2 | position | WAP | 3*f32 → 3*f32 | — | ? | 未读 |
| F030 #3 | ? | WRP | ? → ? | — | ? | 局部 |
| F030 #4 | ? | WAP | ? → ? | — | ? | 局部 |
| F030 #5 | ? | WRAP | ? → ? | — | ? | 局部 |
| F030 #6 | ? | W | bit → bit | — | ? | 局部 |
| F030 #7 | ? | W | bit → bit | — | ? | 局部 |
| F030 #8 | spawnBase | WRAP | bits32 → bits32 | — | ? | 局部 / 跨函数 调用现场 |
| F030 #9 | spawnArea | WRAP | bits32 → bits32 | — | ? | 局部 / 跨函数  |
| F030 #10 | ? | WRAP | ? → ? | — | ? | 局部 |
| F030 #11 | ? | WRAP | ? → ? | — | ? | 局部 |
| F031 #1 | partKey | WRAP | u32 → u32 | — | 00000000 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算, 写入 |
| F031 #2 | hashInput | WRAP | u32 → u32 | — | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 |
| F031 #3 | stateSelector | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| F031 #4 | ? | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| F037 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 分支 |
| F037 #2 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 |
| F03B #1 | ? | WA | ? → ? | — | ? | 局部 |
| F04D #1 | mode | W | bit → bit | — | 00 | 局部 |
| F04D #2 | fuelIndex | WRAP | i32 → i32 | — | 00000000 | 局部 |
| F04D #3 | ? | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 未读 |
| F04D #4 | ? | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 未读 |
| F04D #5 | ? | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 未读 |
| F04E #1 | deathPosition | WP | 3*f32 → 3*f32 | explosion path requires y - surfaceHeight > 10 | 000000000000000000000000 | 未读 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算, 写入 |
| F04F #1 | fragmentIndex | WAP | index & 255 or constant 1 → u8 | unit version matches | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F04F #2 | unitVersion | WAP | u8 → u8 | — | 00 | 入口 · 分支 · 调用现场 |
| F04F #3 | ? | WP | f32(globalDouble) → f32 | — | 00000000 | 未读 |
| F052 #1 | unitVersion | WRAP | u8 → u8 | — | 00 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| F052 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count | 0000 | 入口 · 分支 · 调用现场 · 运算 · 写入 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F052 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=0 | 0000 | 入口 · 调用现场 · 写入 / 跨函数 ✓ 调用现场, 写入 |
| F052 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=0 | 0000 | 入口 · 调用现场 · 写入 / 跨函数 ✓ 调用现场, 写入 |
| F055 #1 | ? | W | bit → bit | — | 00 | 局部 |
| F055 #2 | ? | W | bit → bit | — | 00 | 局部 |
| F056 #1 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F056 #2 | ? | WRA | ? → ? | — | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F056 #3 | ? | WR | ? → ? | — | ? | 未读 |
| F056 #4 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F056 #5 | burnReport | WRA | u8 → u8 | HUD key = burn if x != 0 else crit | 00 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F056 #6 | reportByte | WRA | u8 → u8 | pass byte unchanged to critical hit report | 00 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F058 #1 | ? | WRA | ? → ? | — | ? | 入口 · 分支 · 调用现场 · 运算 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F058 #2 | ? | WRA | ? → ? | — | ? | 局部 |
| F058 #3 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F058 #4 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F058 #5 | ? | WRA | ? → ? | — | ? | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F058 #6 | ? | WRA | ? → ? | — | ? | 入口 · 分支 · 调用现场 · 运算 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F058 #7 | ? | WRA | ? → ? | — | ? | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F058 #8 | ? | W | bit → bit | — | ? | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F058 #9 | ? | WRA | ? → ? | — | ? | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F058 #10 | ? | WRA | ? → ? | — | ? | 局部 |
| F058 #11 | ? | WRA | ? → ? | — | ? | 入口 / 跨函数  / 假设返回值  |
| F058 #12 | ? | WRA | ? → ? | — | ? | 未读 |
| F058 #13 | ? | WRA | ? → ? | — | ? | 局部 |
| F058 #14 | ? | WRA | ? → ? | — | ? | 局部 |
| F058 #15 | ? | WRA | ? → ? | — | ? | 入口 / 跨函数  / 假设返回值  |
| F058 #16 | ? | WRA | ? → ? | — | ? | 局部 |
| F05B #1 | ? | WAP | ? → ? | — | 0000 | 入口 · 分支 · 运算 |
| F061 #1 | unitVersion | WRAP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F061 #2 | pairSelectorA | W | bit → bit | — | 00 | 入口 / 跨函数 ✓ 写入 |
| F061 #3 | pairSelectorB | W | bit → bit | — | 00 | 入口 / 跨函数 ✓ 写入 |
| F061 #4 | pairSelectorC | W | bit → bit | — | 00 | 入口 / 跨函数 ✓ 写入 |
| F061 #5 | gearControlBit | W | bit → bit | initial gear control = float(bit) if (unitFlags & 0x10) else -1.0 before version processing | 00 | 入口 · 分支 · 运算 · 写入 / 跨函数 ✓ 分支, 运算, 写入 |
| F061 #6 | gearUpdateMode | W | bit → bit | post-version state 1: false writes one control slot, true runs three-slot update | 00 | 入口 / 跨函数 ✓ 分支, 调用现场, 写入 |
| F06A #1 | message | WRA | V → V | — | ? | 局部 |
| F06A #2 | speaker | WRA | V → V | — | ? | 局部 |
| F06A #3 | teamIdx | WRA | bits32 → bits32 | teamIdx == 0 &#124;&#124; teamIdx == localTeam | 00000000 | 入口 · 分支 · 调用现场 · 运算 |
| F06A #4 | showInGame | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| F06F #1 | ? | W | bit → bit | received=1; latest=(input==1) | 00 | 入口 · 分支 · 写入 |
| F070 #1 | unitVersion | WRAP | u8 → u8 | — | 00 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| F070 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count | 0000 | 入口 · 分支 · 调用现场 · 运算 · 写入 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F070 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=1 | 0000 | 入口 · 调用现场 · 写入 / 跨函数 ✓ 调用现场, 写入 |
| F070 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | cache signed code; timer=0.5; local selector=1 | 0000 | 入口 · 调用现场 · 写入 / 跨函数 ✓ 调用现场, 写入 |
| F077 #1 | actionFlags | WAP | u8 → repair=q&1; resupply=(q>>1)&1; refuel=(q>>2)&1 | — | 00 | 局部 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F078 #1 | playerId | WRA | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F078 #2 | unlockKey | WR | V → V | — | ? | 未读 |
| F078 #3 | stage | WRA | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F078 #4 | wp | WRA | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F078 #5 | exp | WRA | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F07A #1 | updateSequence | WA | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| F07A #2 | team | WA | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| F07A #3 | innerStream | W | S → S | — | ? | 未读 / 跨函数 运算 |
| F07C #1 | updateSequence | WA | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 |
| F07C #2 | timers | W | S → S | — | ? | 未读 / 跨函数 运算 |
| F07E #1 | ? | WAP | ? → ? | — | 00 | 入口 · 调用现场 |
| F07F #1 | targetRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | ? | 局部 |
| F07F #2 | direction | WAP | 3*f32 → 3*f32 | finite v: reject dot(v,v) below 0.001, otherwise normalize v | ? | 局部 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 / 假设返回值 ✓ 分支, 调用现场, 运算, 写入 |
| F07F #3 | scale | WAP | f32 → f32 | finite x: clamp(x, 0.5, 4.0) after direction validation | 00000000 | 局部 / 跨函数 ✓ 分支, 运算 / 假设返回值 ✓ 分支, 运算 |
| F082 #1 | countEffects | WRAP | i32 → i32 | — | 00000000 | 入口 · 分支 · 运算 · 写入 |
| F082 #2 | delay | WRAP | 2*f32 → 2*f32 | — | 0000000000000000 | 入口 · 写入 |
| F082 #3 | offset | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 入口 · 写入 |
| F082 #4 | radiusOffset | WRAP | 2*f32 → 2*f32 | — | 0000000000000000 | 入口 · 写入 |
| F08F #1 | translation | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 入口 · 写入 / 跨函数  |
| F08F #2 | rotation | WRAP | 4*f32 → 4*f32 | allZero => identity | 00000000000000000000000000000000 | 入口 · 分支 · 调用现场 · 运算 · 写入 / 跨函数 分支, 调用现场, 运算 |
| F08F #3 | registrationIndex | WRAP | i32 → i32 | index >= 0 | 00000000 | 入口 · 分支 · 调用现场 · 运算 · 写入 / 跨函数 调用现场 |
| F08F #4 | ? | WRP | 1.0f on observed sender → ? | — | 00000000 | 未读 |
| F091 #1 | ? | W | ? → ? | — | 00000000 | 未读 |
| F091 #2 | ? | W | ? → ? | — | 00000000 | 未读 |
| F093 #1 | objectKey | WRAP | u16 → u16 | — | 0000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F093 #2 | ? | WRP | ? → ? | — | 00000000 | 未读 |
| F093 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F093 #4 | ? | WR | ? → ? | — | 00000000000000000000000000000000 | 未读 |
| F093 #5 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F093 #6 | unitVersion | WRP | u8 → u8 | — | 00 | 未读 / 假设返回值 分支, 调用现场, 运算 |
| F093 #7 | ? | W | bit → bit | — | 00 | 未读 |
| F093 #8 | ? | W | bit → bit | — | 00 | 未读 |
| F095 #1 | team | WP | u8 → u8 | — | 00 | 入口 · 分支 · 写入 / 跨函数 分支, 调用现场, 写入 |
| F095 #2 | disableAfter | WP | i32 → i32 | — | 00000000 | 入口 · 写入 / 跨函数 调用现场, 写入 |
| F09C #1 | economyKey | WRA | bits64 → bits64 | — | 0000000000000000 | 入口 · 分支 · 调用现场 |
| F09C #2 | lookupA | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — | ? | 未读 |
| F09C #3 | lookupB | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — | ? | 未读 |
| F09C #4 | quantityDelta | WR | i32 → i32 | — | 00000000 | 未读 |
| F09D #1 | ? | WA | ? → ? | — | ? | 入口 · 分支 · 调用现场 · 运算 |
| F09D #2 | ? | W | ? → ? | — | ? | 未读 |
| F09D #3 | ? | W | ? → ? | — | ? | 未读 |
| F09F #1 | triggerNo | WAP | i16 → i16 | 0 &lt;= triggerNo &lt; groupCount | 0000 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| F09F #2 | gunNo | WAP | i16 → i16 | 0 &lt;= gunNo &lt; gunCount | 0000 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| F09F #3 | beltRounds | WAP | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 · 写入 / 跨函数 调用现场, 写入 |
| F0A0 #1 | trigger | WAP | i32 → i32 | visit non-null weapons in the trigger group | 00000000 | 入口 · 分支 · 调用现场 · 运算 |
| F0A1 #1 | triggerGroup | WAP | i8 → i8 | — | 00 | 入口 · 分支 · 写入 |
| F0A1 #2 | reloadTime | WAP | bits32 → bits32 | — | 00000000 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| F0A5 #1 | artilleryPoint | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 局部 / 跨函数 ✓ 分支, 运算 |
| F0A6 #1 | targetCenter | WAP | 3*f32 → 3*f32 | — | ? | 局部 |
| F0A6 #2 | seed | WRAP | bits32 → bits32 | — | ? | 局部 |
| F0A6 #3 | startTime | WRAP | f32 → f32 | — | ? | 局部 |
| F0A6 #4 | lookupKey | WRAP | bits64 → bits64 | — | 0000000000000000 | 局部 |
| F0A7 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 |
| F0AC #1 | ? | W | bit → bit | — | 00 | 局部 / 跨函数 调用现场 / 假设返回值 分支, 调用现场, 运算, 写入 |
| F0AC #2 | ? | W | ? → ? | — | 000000000000000000000000 | 未读 / 跨函数 调用现场, 运算 / 假设返回值 调用现场, 运算 |
| F0AC #3 | ? | WRAP | ? → ? | — | 00000000 | 局部 / 跨函数 分支, 调用现场, 运算, 写入 / 假设返回值 分支, 调用现场, 运算, 写入 |
| F0AC #4 | ? | WRA | ? → ? | — | 0000000000000000 | 入口 / 跨函数  / 假设返回值 ✓  |
| F0AC #5 | ? | WRA | ? → ? | — | 00000000 | 入口 / 跨函数  / 假设返回值 ✓  |
| F0AC #6 | ? | WRA | ? → ? | — | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 ✓ 调用现场 |
| F0AC #7 | ? | WRA | ? → ? | — | 00000000 | 局部 / 跨函数  / 假设返回值  |
| F0AC #8 | ? | WRA | ? → ? | — | 00000000 | 局部 / 跨函数 运算 / 假设返回值 运算 |
| F0AC #9 | ? | WRA | ? → ? | — | 00000000 | 局部 / 跨函数  / 假设返回值  |
| F0AC #10 | ? | WRA | ? → ? | — | 00000000 | 局部 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F0AC #11 | ? | WRA | ? → ? | — | 00000000 | 局部 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F0AC #12 | damageTypeInput | WRAP | i32 → -1 if x &lt; 0 else x before validation | — | 00000000 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算, 写入 / 假设返回值 ✓ 调用现场 |
| F0AC #13 | ? | WRA | ? → ? | — | 00000000 | 局部 / 跨函数  / 假设返回值  |
| F0AC #14 | ? | W | bit → bit | — | 00 | 局部 / 跨函数 分支, 调用现场 / 假设返回值 分支, 调用现场 |
| F0B1 #1 | weaponSlot | WAP | u8 → u8 | slot &lt; count and weapon present with expected type | 00 | 入口 |
| F0B1 #2 | beltIdx | WAP | u8 → u8 | beltIdx &lt; beltCount · store selected belt | 00 | 局部 |
| F0B1 #3 | beltCounterPhase | WAP | u8 → u8 | d = q - old % max(1,period). If d != 0 store (old + d) & 65535 | 00 | 局部 |
| F0B2 #1 | p0 | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 无入口 |
| F0B2 #2 | p1 | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 无入口 |
| F0B2 #3 | color0 | WRP | u8 → u8 | — | 00 | 无入口 |
| F0B2 #4 | color1 | WR | u8 → u8 | — | 00 | 无入口 |
| F0B2 #5 | color2 | WR | u8 → u8 | — | 00 | 无入口 |
| F0B2 #6 | color3 | WR | u8 → u8 | — | 00 | 无入口 |
| F0B2 #7 | displayParam | WR | bits32 → bits32 | — | cdcccc3d | 无入口 |
| F0B3 #1 | center | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 无入口 |
| F0B3 #2 | radius | WRP | f32 → f32 | — | 00000000 | 无入口 |
| F0B3 #3 | ? | WRP | u8 → u8 | — | 00 | 无入口 |
| F0B3 #4 | ? | WR | u8 → u8 | — | 00 | 无入口 |
| F0B3 #5 | ? | WR | u8 → u8 | — | 00 | 无入口 |
| F0B3 #6 | ? | WR | u8 → u8 | — | 00 | 无入口 |
| F0B3 #7 | ? | WRP | u8 → u8 | — | 00 | 无入口 |
| F0B3 #8 | displayParam | WRP | bits32 → bits32 | — | cdcccc3d | 无入口 |
| F0BC #1 | objectRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 / 假设返回值 分支, 调用现场, 运算 |
| F0BC #2 | eventStream | W | S → S | — | ? | 未读 / 假设返回值 分支, 调用现场, 运算, 写入 |
| F0BD #1 | weaponSlot | WAP | u8 → u8 | — | 00 | 入口 |
| F0BD #2 | ammoIndex | WAP | u8 → u8 | — | 00 | 局部 |
| F0BD #3 | ammoCount | WAP | bits32 → bits32 | — | 00000000 | 局部 |
| F0BF #1 | recordIndex | WP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F0BF #2 | rangeId | WP | u16 → u16 | — | 0000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F0BF #3 | delta | WP | f32 → f32 | f32(previous+delta) | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F0C0 #1 | missionResultPath | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 · 运算 |
| F0C0 #2 | resultBit | W | bit → bit | result=q+1 | 00 | 入口 · 调用现场 · 运算 / 跨函数 调用现场, 运算 |
| F0C1 #1 | ? | WA | ? → ? | — | 0000000000000000 | 入口 · 分支 · 调用现场 · 运算 |
| F0C1 #2 | ? | WA | ? → ? | — | ? | 局部 |
| F0C1 #3 | ? | WA | ? → ? | — | ? | 局部 |
| F0C2 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 局部 / 假设返回值 ✓ 分支, 调用现场 |
| F0C2 #2 | ? | WA | ? → ? | — | 00000000 | 入口 / 跨函数  / 假设返回值 ✓  |
| F0C2 #3 | ? | W | ? → ? | — | ? | 未读 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F0C3 #1 | ? | WA | ? → ? | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 调用现场 |
| F0C3 #2 | ? | WA | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F0C3 #3 | ? | W | ? → ? | — | ? | 未读 |
| F0C4 #1 | ? | WP | ? → ? | — | 00 | 局部 |
| F0C7 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 分支 · 运算 · 写入 |
| F0C8 #1 | orderItem | W | T → T | null pointer -> empty string; rejection result = 1 | 0000000000000000 | 入口 · 调用现场 |
| F0C9 #1 | ? | WP | ? → ? | — | 00 | 入口 · 调用现场 |
| F0CA #1 | repairAssistee | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 分支 · 调用现场 |
| F0CA #2 | requestedState | W | bit → bit | — | 00 | 局部 |
| F0CC #1 | rotation | WRA | 4*f32 → 4*f32 | — | 00000000000000000000000000000000 | 入口 · 分支 · 运算 · 写入 |
| F0CC #2 | relativeOffset | WA | 3*f32 → 3*f32 | — | 000000000000000000000000 | 入口 · 运算 · 写入 |
| F0CC #3 | direction | WA | 3*f32 → 3*f32 | — | 000000000000000000000000 | 入口 · 分支 · 运算 · 写入 |
| F0CC #4 | ? | WRA | i16 → i16 | — | 0000 | 入口 · 写入 |
| F0CC #5 | viewScalar | WRA | f32 → f32 | — | 00000000 | 入口 · 运算 · 写入 |
| F0CC #6 | resolveReference | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| F0CC #7 | objectReference | WR | E → E | lookup only if #6 | ? | 局部 |
| F0CF #1 | slot | WRAP | u8 → u8 | — | 00 | 入口 |
| F0CF #2 | point | W | 3*f32 → 3*f32 | — | 000000000000000000000000 | 未读 |
| F0CF #3 | transform | W | bit → bit | — | 00 | 局部 |
| F0CF #4 | updateHistory | W | bit → bit | — | 00 | 局部 |
| F0D2 #1 | player | WRA | i32 → i32 | on_order_result_received: player -> playerId | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F0D2 #2 | orderId | WR | V → V | — | ? | 未读 |
| F0D2 #3 | score | WRA | f32 → f32 | on_order_result_received: param -> score | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F0D2 #4 | wp | WRA | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F0D2 #5 | exp | WRA | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F0D5 #1 | mode | WAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F0D5 #2 | branch | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 · 运算 |
| F0D6 #1 | trigger | WAP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F0D6 #2 | groupPair | WAP | u8 → triggerGroup=q>>4, ammoGroup=q&15 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F0D6 #3 | distanceLimit | WAP | u16 → f32(u16(q)) meters | — | 0000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 运算 |
| F0D7 #1 | markerPoint | WAP | 3*f32 → 3*f32 | one producer adds unit__invulnerabilityOffset componentwise | 000000000000000000000000 | 入口 · 分支 · 调用现场 · 运算 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F0D7 #2 | ? | WRAP | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 |
| F0D7 #3 | ? | WRAP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 |
| F0D7 #4 | rangeSelector | WRAP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 |
| F0D7 #5 | markerScalar | WRAP | f32 → f32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 |
| F0D7 #6 | ? | WRP | ? → ? | — | 00 | 未读 |
| F0D7 #8 | markerType | WRAP | u8 → u8 | type 7 uses object keys #9 and #10, first object required | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F0D7 #9 | objectKeyA | WRAP | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 |
| F0D7 #10 | objectKeyB | WRAP | bits32 → bits32 | — | 00000000 | 局部 |
| F0D8 #1 | mapPoint | W | 3*f32 → 3*f32 | mapReady && dx != 0 && dz != 0 => project; else origin | 000000000000000000000000 | 未读 |
| F0D8 #2 | queuedScalar | WA | f32 → f32 | — | 00000000 | 局部 |
| F0D8 #3 | exclusionTag | WA | u8 → u8 | tag != localTag | 00 | 局部 |
| F0DD #1 | ? | WAP | ? → ? | — | 00000000 | 入口 · 分支 |
| F0DF #1 | ? | WRA | ? → ? | — | ? | 局部 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F0DF #2 | ? | WR | ? → ? | — | ? | 未读 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F0DF #3 | ? | WRA | ? → ? | — | ? | 入口 · 调用现场 / 跨函数 调用现场, 运算 / 假设返回值 调用现场, 运算 |
| F0DF #4 | ? | W | bit → bit | — | ? | 入口 · 分支 · 调用现场 · 运算 |
| F0E1 #1 | crewTimerRequest | W | bit → bit | — | 00 | 局部 |
| F0E2 #1 | start | W | bit → bit | — | 00 | 未读 / 跨函数 调用现场 |
| F0E2 #2 | withMedkit | W | bit → bit | — | 00 | 未读 / 跨函数 调用现场 |
| F0E6 #1 | localImpulse | WP | 3*f32 → 3*f32 | worldImpulse = R * J | 000000000000000000000000 | 未读 |
| F0E6 #2 | localPoint | WP | 3*f32 → 3*f32 | worldPoint = R * p + t before geometry processing | 000000000000000000000000 | 未读 |
| F0E7 #1 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F0E7 #2 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F0E7 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F0E8 #1 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F0E8 #2 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F0E8 #3 | ? | WP | ? → ? | — | 000000000000000000000000 | 未读 |
| F0E8 #4 | ? | WRP | ? → ? | — | 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 | 未读 |
| F0E9 #1 | hitEffectStream | W | S → S | — | ? | 未读 / 跨函数 运算 / 假设返回值 运算 |
| F0EC #1 | ? | W | ? → ? | — | ? | 未读 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F0EF #1 | recordIndex | W | u8 → u8 | — | 00 | 局部 / 假设返回值 调用现场 |
| F0EF #2 | recordValues | W | S → S | read i16 and sign extend to i32, bounded by local count | ? | 未读 / 跨函数 运算 |
| F0F0 #1 | distanceMeters | WAP | f32 → f32 | step &lt; 0: skip; d=f32(distance+offset); step == 0: d; else f32(trunc(f32(f32(d+f32(step*0.5))/step))*step) | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F0F6 #1 | onlyBinocularUse | W | bit → bit | — | 00 | 入口 · 分支 |
| F0F6 #2 | success | W | bit → bit | — | 00 | 局部 |
| F0FB #1 | singleShotByTurret | W | bit → bit | — | 00 | 入口 |
| F0FD #1 | isAlternativeShotFreq | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算 |
| F0FF #1 | steamState | WP | bits32 → bits32 | — | 00000000 | 入口 · 写入 |
| F100 #1 | isSeparatedEnginesControl | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 · 写入 |
| F101 #1 | repairAssistant | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 写入 |
| F101 #2 | requestedState | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F102 #1 | ? | W | ? → ? | — | 000000000000000000000000 | 无入口 |
| F102 #2 | ? | WR | ? → ? | — | ? | 无入口 |
| F102 #3 | ? | WR | ? → ? | — | 00 | 无入口 |
| F102 #4 | ? | WR | ? → ? | — | 00 | 无入口 |
| F102 #5 | ? | WR | ? → ? | — | 00 | 无入口 |
| F102 #6 | ? | WR | ? → ? | — | 00 | 无入口 |
| F102 #7 | ? | WR | ? → ? | — | 00000000 | 无入口 |
| F102 #8 | ? | WR | ? → ? | — | 00000000 | 无入口 |
| F103 #1 | consoleText | WA | T → T | local console setting · null pointer -> empty string | 0000000000000000 | 局部 |
| F104 #1 | unitRef | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F104 #2 | partNameIndex | WRAP | i16 → i16 | — | 0000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F104 #3 | level | WRAP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F104 #4 | source | WRAP | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F108 #1 | irProjectorEnabled | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 |
| F10A #1 | requestedMode | WAP | i32 → i32 | — | 00000000 | 入口 · 分支 · 调用现场 · 运算 |
| F10A #2 | previousMode | WAP | i32 → i32 | — | 00000000 | 入口 |
| F10F #1 | designation | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 局部 |
| F114 #1 | aimDirection | WP | 3*f32 → 3*f32 | radians: yaw=0 if max(abs(x),abs(z)) &lt; f32(1e-7) else -atan2(z,x); pitch=atan2(y,sqrt(x*x+z*z)) | 000000000000000000000000 | 入口 · 分支 · 调用现场 · 运算 · 写入 |
| F116 #1 | statusInput | WP | bits32 → bits32 | SUCCESS if value == 2 else FAIL | 00000000 | 入口 |
| F117 #1 | lookupKey + sequenceEnd | WP | 16 + 32 → 16 + 32 | — | ? | 未读 / 跨函数 分支, 运算 |
| F117 #2 | feedbackFlags | WA | u8 → u8 | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F117 #3 | ? | WA | f32 → f32 | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F118 #1 | unitRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F118 #2 | partNameIndex | WAP | i16 → i16 | — | 0000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F119 #1 | opticsRequest | W | bit → bit | — | 00 | 未读 / 跨函数 分支, 调用现场, 运算 |
| F11E #1 | ? | W | bit → bit | — | 00 | 局部 |
| F11E #2 | slotSelector | WRAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 分支 / 假设返回值 ✓ 分支 |
| F11E #3 | ? | WRAP | i32 → i32 | — | 00000000 | 局部 |
| F11E #4 | branch | WRAP | u8 → u8 | — | 00 | 局部 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| F11E #5 | ? | W | bit → bit | — | 00 | 局部 |
| F11E #6 | ? | W | bit → bit | — | 00 | 局部 |
| F11E #7 | ? | WRP | 12*f32 → 12*f32 | — | 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 | 未读 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| F11F #1 | stealthEnabled | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F121 #1 | protectionIndex | WAP | i32 → i32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F121 #2 | worldPoint | WP | 3*f32 → 3*f32 | direction from unit to worldPoint | 000000000000000000000000 | 未读 / 跨函数 ✓  |
| F124 #1 | shovelRequest | W | bit → bit | — | 00 | 入口 / 跨函数 ✓  |
| F125 #1 | lockRequest | W | bit → bit | if request != (state > 0): pending = !applied | 00 | 入口 · 分支 · 运算 · 写入 |
| F125 #2 | weaponTrigger | WAP | i32 → i32 | 0 &lt;= slot &lt;= 7 | 00000000 | 入口 · 分支 · 运算 |
| F126 #1 | lockRequest | W | bit → bit | if request != (state > 0): pending = !applied | 00 | 入口 · 分支 · 运算 · 写入 |
| F126 #2 | weaponTrigger | WAP | i32 → i32 | only decode wire trigger for mask & 4, require mapped seeker slot in 0..7 | 00000000 | 入口 · 分支 · 运算 |
| F127 #1 | extinguishAssistee | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 分支 · 调用现场 |
| F127 #2 | requestedState | W | bit → bit | — | 00 | 局部 |
| F128 #1 | extinguishAssistant | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 写入 |
| F128 #2 | requestedState | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F129 #1 | enabled | W | bit → bit | — | 00 | 入口 · 调用现场 |
| F129 #2 | supportSlot | WRAP | i32 → i32 | — | 00000000 | 局部 |
| F129 #3 | catapult | WRAP | i32 → i32 | skip catapult for negative index | 00000000 | 入口 · 调用现场 |
| F129 #4 | switchRequested | W | bit → bit | — | 00 | 未读 |
| F129 #5 | supportState | WRAP | f32 → f32 | — | 00000000 | 局部 |
| F12A #1 | sightDistance | WAP | f32 → f32 | unit valid && !isnan(q) && q != previous | 00000000 | 入口 · 分支 · 调用现场 · 运算 |
| F131 #1 | actionIndex | WAP | i32 → i32 | — | 00000000 | 入口 · 写入 |
| F133 #1 | weaponReferencePair | WP | u16 + u32 → shortId + weaponKey | — | ? | 未读 |
| F133 #2 | ? | W | bit → bit | — | ? | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F133 #3 | ? | W | bit → bit | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 运算 |
| F133 #4 | ? | WR | ? → ? | — | ? | 未读 |
| F134 #1 | ? | WAP | ? → ? | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F139 #1 | arePriSecTriggersCombined | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 |
| F13A #2 | partIndex | WAP | i16 → i16 | 0 &lt;= index &lt; count | 0000 | 入口 · 分支 · 调用现场 · 运算 |
| F13A #3 | ratio | WAP | trunc(f32(clamp(t,0,1)*255)) → f32(q/255) | — | 00 | 入口 · 调用现场 · 运算 / 跨函数 ✓ 调用现场, 运算 |
| F13C #1 | lookupKey + sequenceEnd | WP | 16 + 32 → 16 + 32 | — | ? | 未读 / 跨函数 分支, 运算 |
| F13C #2 | feedbackFlags | WRA | u8 → u8 | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F13C #3 | feedbackParam | WRA | u8 → u8 | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F13C #4 | ? | WRA | f32 → f32 | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F13D #1 | wreckSeed | WAP | u32 → u32 | s=(seed+0x9e3779b9)&0xffffffff; p=(s^(s>>16))*0x21f0aaad; first=(((p^(p>>32))&0xffffffff)>>9)/8388608 | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 / 假设返回值 调用现场 |
| F13E #1 | effectSelector | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 / 假设返回值 ✓ 调用现场 |
| F13E #2 | partIndex | WRAP | i32(i16(index)) → i32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 / 假设返回值 ✓ 调用现场 |
| F13E #3 | durationSeconds | WRAP | f32 → f32 | regular queue: remaining -= frameTime | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场, 写入 / 假设返回值 ✓ 调用现场 |
| F13E #4 | localPoint | WP | 3*f32 → 3*f32 | world = objectTransform(localPoint) | 000000000000000000000000 | 未读 / 跨函数 ✓ 写入 |
| F140 #1 | ? | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 · 运算 |
| F140 #2 | ? | WAP | ? → ? | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F141 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| F141 #2 | ? | WAP | ? → ? | — | 000000000000000000000000 | 局部 |
| F142 #1 | worldPoint | WP | 3*f32 → 3*f32 | map uses (x,z), HUD projects (x,y,z) | 000000000000000000000000 | 未读 / 跨函数 ✓ 写入 |
| F142 #2 | markerId | WAP | bits32 → bits32 | — | 00000000 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算, 写入 |
| F142 #3 | markerType | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F143 #1 | forceBenchmark | W | bit → bit | — | 00 | 入口 · 写入 |
| F144 #1 | directionByteA | WRAP | u8 → u8 | — | 00 | 入口 / 跨函数 调用现场, 运算 |
| F144 #2 | directionByteB | WRAP | u8 → u8 | — | 00 | 入口 / 跨函数 调用现场, 运算 |
| F144 #3 | directionByteC | WRAP | u8 → u8 | — | 00 | 入口 / 跨函数 分支, 调用现场, 运算 |
| F144 #4 | effectFlags | WRAP | u8 → accumulated flags, crew hit = (q & 4) != 0 | — | 00 | 局部 / 跨函数 调用现场 |
| F148 #1 | evName | WA | V → V | — | ? | 局部 |
| F14B #1 | ? | W | bit → bit | — | ? | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场 |
| F14B #2 | ? | W | bit → bit | — | ? | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场 |
| F14B #3 | ? | W | bit → bit | — | ? | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场 |
| F14B #4 | damageObjectIndex | WRAP | bits32 → bits32 | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F14B #5 | damageEntryIndex | WRAP | bits32 → bits32 | — | ? | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F14B #6 | entryArgument | WP | u16 + u32 → ref16 + aux32 | — | ? | 未读 |
| F14C #1 | entryKey | WRAP | u8 → u8 | — | 00 | 入口 · 分支 · 调用现场 · 运算 |
| F14C #3 | ? | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 写入 |
| F14C #4 | ? | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 写入 |
| F14C #5 | ? | W | bit → bit | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算, 写入 |
| F14D #1 | periscopeRequest | W | bit → bit | q && periscopeCanBeEnabled | 00 | 局部 |
| F14F #1 | slot | WRAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| F14F #2 | flag | W | bit → bit | — | 00 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F14F #3 | command | WRAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F14F #4 | extra | WRAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F14F #5 | position | WP | 3*f32 → 3*f32 | valid slot: y=slot.y | 000000000000000000000000 | 未读 |
| F14F #6 | nodeParam | WRAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F14F #7 | sequence | WRAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F150 #1 | slot | WAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| F150 #2 | flag | W | bit → bit | — | 00 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F150 #3 | nodeParam | WAP | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 调用现场 / 假设返回值 ✓ 调用现场 |
| F153 #1 | ? | WR | ? → ? | — | 00 | 无入口 |
| F153 #2 | ? | WR | ? → ? | — | 0000 | 无入口 |
| F153 #3 | ? | WR | ? → ? | — | 0000 | 无入口 |
| F153 #4 | ? | WR | ? → ? | — | 0000 | 无入口 |
| F153 #5 | ? | WR | ? → ? | — | 00000000 | 无入口 |
| F153 #6 | ? | W | bit → bit | — | 00 | 无入口 |
| F155 #1 | slot | WA | bits32 → bits32 | — | 00000000 | 局部 / 跨函数 ✓ 分支, 调用现场, 运算 / 假设返回值 ✓ 分支, 调用现场, 运算 |
| F155 #2 | commandQueue | W | S → S | — | ? | 未读 |
| F156 #1 | groupStream | W | S → S | — | ? | 未读 / 跨函数 分支, 调用现场, 运算 |
| F157 #1 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 分支, 调用现场, 运算 / 假设返回值 分支, 调用现场, 运算 |
| F157 #2 | ? | WRA | ? → ? | — | 00000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F157 #3 | ? | WR | ? → ? | — | ? | 未读 |
| F157 #4 | objectReference | WR | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F157 #5 | ? | WRA | ? → ? | — | 00 | 入口 · 调用现场 / 跨函数 调用现场 / 假设返回值 调用现场 |
| F158 #1 | respawnFlag | W | bit → bit | — | 00 | 局部 |
| F158 #2 | matchValue | WAP | bits32 → bits32 | local != 0 and local == matchValue and timeGate | 00000000 | 入口 · 分支 · 调用现场 · 运算 |
| F159 #1 | objectReference | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 未读 |
| F159 #2 | eventKey | WAP | bits32 → bits32 | blocked = size(blockSet) after deduplication | 00000000 | 局部 |
| F159 #3 | ? | WP | ? → ? | — | 00000000 | 未读 |
| F15D #1 | fuseModeIndex | WAP | i8 → i8 | 0 &lt;= q &lt;= 3 | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场 |
| F15E #1 | eventKey | WAP | bits32 → bits32 | — | 00000000 | 局部 |
| F15E #2 | crewKilledDelta | WAP | bits32 → bits32 | crewKilled += delta independently of event deduplication | 00000000 | 局部 |
| F15F #1 | objectRefA | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 调用现场 |
| F15F #2 | innerStream | W | S → S | — | ? | 未读 |
| F15F #3 | objectRefB | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 调用现场 |
| F160 #1 | ? | WA | ? → ? | — | 00000000 | 局部 / 假设返回值 调用现场 |
| F162 #1 | ricochetSelector | W | bit → bit | 0: nonpenetration; 1: ricochet | 00 | 入口 · 调用现场 / 跨函数 ✓ 调用现场 |
| F163 #1 | hintVisibility | W | bit → bit | (unitFlags & 0x110) == 0x100 · store visibility bit for press_to_rearm | 00 | 入口 · 写入 |
| F164 #1 | flag | W | bit → bit | — | 00 | 局部 |
| F164 #2 | command | WRAP | bits32 → bits32 | — | 00000000 | 局部 |
| F164 #3 | position | WP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 未读 |
| F164 #4 | nodeParam | WRAP | bits32 → bits32 | — | 00000000 | 局部 |
| F164 #5 | sequence | WRAP | bits32 → bits32 | — | 00000000 | 局部 |
| F165 #1 | flag | W | bit → bit | — | 00 | 局部 |
| F165 #2 | nodeParam | WAP | bits32 → bits32 | — | 00000000 | 局部 |
| F166 #1 | ? | W | ? → ? | — | ? | 未读 |
| F167 #1 | shipStrategyAction | W | bit → bit | — | 00 | 局部 |
| F169 #1 | crewHitUpdateFlag | W | inputByte == 1 → bit | — | 00 | 入口 · 写入 |
| F16A #1 | cameraScalar | WAP | f32 → f32 | — | 00000000 | 入口 · 写入 |
| F16A #2 | projectionEnabled | W | bit → bit | — | 00 | 入口 · 写入 |
| F16A #3 | worldPoint | WAP | 3*f32 → 3*f32 | — | 000000000000000000000000 | 入口 · 写入 |
| F16C #1 | isEnableAlternativeTankControl | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 |
| F16D #1 | engineControl | WAP | f32 → f32 | !isnan(value) | 00000000 | 入口 · 分支 · 运算 · 写入 |
| F16E #1 | enabled | W | bit → bit | — | 00 | 入口 · 写入 |
| F16E #2 | sightPair | WAP | 2*f32 → 2*f32 | — | 0000000000000000 | 入口 · 分支 · 运算 · 写入 |
| F170 #1 | groupIndex | WAP | i8 → i8 | — | 00 | 入口 · 分支 · 运算 · 写入 |
| F172 #1 | objectRef | W | u16 → null if q==65535 else resolve(q>>11,q&2047) | — | 0000000000000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 写入 |
| F173 #1 | dcExplosionDepth | WAP | f32 → f32 | !isnan(q) && q != previous | 00000000 | 入口 · 分支 · 调用现场 · 运算 / 跨函数 调用现场, 运算 |
| F174 #1 | triggerCategory | WAP | u32 → u32 | — | 00000000 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F175 #1 | trackingId | WAP | bits32 → bits32 | — | 00000000 | 入口 |
| F175 #2 | triggerGroup | WAP | i16 → i16 | index >= 0 && inRange && mapped && seeker | 0000 | 入口 · 分支 · 运算 |
| F175 #3 | time | WAP | f32 → f32 | — | 00000000 | 入口 |
| F176 #1 | hintSelector | WAP | bits32 → bits32 | — | 00000000 | 入口 · 分支 · 调用现场 |
| F177 #1 | fpvShellCameraControlEnabled | W | bit → bit | capable && q | 00 | 局部 / 假设返回值 分支, 调用现场, 运算 |
| F17A #1 | weaponIndex | WAP | u8 → u8 | — | 00 | 入口 |
| F17A #2 | cacheKey | WAP | u8 → u8 | — | 00 | 局部 |
| F17A #3 | result | WP | u8 → u8 | — | 00 | 未读 |
| F17B #1 | weaponIndex | WAP | u8 → u8 | — | 00 | 入口 |
| F17B #2 | addend | WAP | f32 → f32 | — | 00000000 | 局部 |
| F17D #1 | key | WRA | u8 → u8 | — | 00 | 入口 · 调用现场 / 跨函数 ✓ 分支, 调用现场, 运算 |
| F17D #2 | apply | W | bit → bit | — | 00 | 入口 · 分支 · 调用现场 |
| F17D #3 | matchAndSlot | WRA | u8 → match=q>>4, slot=q&15 | apply | 00 | 局部 |
| F17D #4 | timeCode | WRA | u16 → f32(u16(q)) | apply | 0000 | 局部 |
