---
title: MPI 字段审计
---

[类型目录](../catalog/) · [逐字段 JSON](/WRPL-Protocol/mpi-field-audit.json) · [成员与公式](../members/)

每行对应一条构造路径。前四列计数依次为已列字段数、已知用途、编码和解码。引用列包括已排除对象引用的字段。缺省列只统计缺字段时已证实的行为。零表示尚未逐字段登记。

表式字段由掩码决定。JSON 中 wire 表示读位条件，consumerGate 表示使用条件。widthSeen 只比较同编号字段的实测位宽。null 表示未核，none 表示无引用。角色是功能描述。原始类型仅描述线上表示。构造初值和显式零值均不能推出缺省值。

partial 仅展开部分内层结构。unsegmented 尚未逐项拆分，不能推断空载荷。F038 的 L 及方向公式见成员页。

| 编号与用途 | 范围 | 字段 | 用途 | 编码 | 解码 | 引用 | 缺省 |
|---|---|---:|---:|---:|---:|---:|---:|
| B001 步兵同步环读游标 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| B00C ? | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B00D 玩家结算结果处理 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B00E ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B013 空爆弹丸重建 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B01D ? | table | 21 | 0 | 0 | 0 | 0 | 0 |
| B01E 主机换机结果 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B02C 任务时间倍率及触发器时基 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B03D 得分与奖励消息 | table | 9 | 0 | 0 | 0 | 0 | 0 |
| B040 航空命中统计提交 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B042 航空位置统计提交 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B060 按玩家清除模型同步重试计时 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B062 观战请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B063 载具控制历史确认或重置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B065 飞行模型控制输入 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B066 飞行模型权威状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B067 反射对象变量选择 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B068 ? | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B069 单位差分同步的包号确认与重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B06E 损伤部件累计命中数 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B072 中继的预设语音指令 | table | 8 | 0 | 0 | 0 | 0 | 0 |
| B07B F07A 进度确认 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B07D F07C 进度确认 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B083 飞行模型同步偏差统计 | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B085 弃机计时器到期通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B088 预设语音指令请求 | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B08B 载具控制输入历史包 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08C 载具权威状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08D 含武器状态的序列批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B090 按名称更新整数属性 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B091 ? | table | 3 | 3 | 3 | 3 | 3 | 0 |
| B092 ? | table | 2 | 2 | 2 | 2 | 2 | 0 |
| B095 地面载具失同步统计 | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B097 地面载具离车请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B098 重生信息与槽栏刷新 | table | 8 | 0 | 0 | 0 | 0 | 0 |
| B0A2 请求重生基地重新同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A3 单位部分物理状态快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A8 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B4 客户端模块清单上报 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B7 主机下发玩家 ES 更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0BA 客户端模块清单基线 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0C5 允许绞盘牵引及适用范围 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B0C6 绳索连接对象创建 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B0CE 步行载具物理控制 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0D0 响应触发字节 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B0D1 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B0D3 队伍位置标记回复 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B0D4 队伍位置标记请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B0DC 按投射物索引分派的火箭控制 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0E5 权威状态缓冲版本确认 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B0F5 侦察请求与视向校验 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B106 按模式转交嵌套字节流 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B107 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B10B 移出会话原因和文本 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B11D ? | table | 2 | 1 | 1 | 1 | 1 | 0 |
| B12E 地形高度核对请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B13F 履带式爆破车引爆请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B145 步兵控制状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B16B 方向计算的空间参考点 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D002 步兵成员位置 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D005 步兵目标指定 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D006 步兵成员相位转换 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D007 步兵成员槽清理通知 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D008 步兵成员状态迁移 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D009 步兵对象阶段与清理条件 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D00A 步兵成员参考位置 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00B 步兵成员运动乘数 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00F 单位附加物配置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D01F 炮弹空爆特效 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D020 联动炮塔双分量控制更新 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D039 延迟复制对象构造数据 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D03E 一组 32 位和三组 96 位 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D03F 过场动画计时状态 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D041 武器槽瞄准参考点与角度缓存控制 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D043 回放镜头参数 | table | 7 | 1 | 1 | 1 | 1 | 0 |
| D044 相机控制列表槽同步 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D045 设置本地玩家编号 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D046 单位武器装填事件 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D047 航空发动机分槽状态；转速解释为候选，精确单位未定 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D048 飞机碰撞点特效批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D04A 座舱仪表输入快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D079 单位异步切换关联通知 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D089 贴花列表处理模式 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D08E 定向自毁特效 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D0AD 单位延迟状态同步 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D0FE 命中回放记录 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D11B 连杀奖励规则开关 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| D136 回放反射对象更新批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D137 回放单位分型快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D146 回放 VR 双手姿态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D171 当前选定的锁定目标引用 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D178 飞行模型燃油位流 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F010 退出任务请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F015 爆炸与损伤效果的条件更新 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F016 损伤烟雾特效 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F017 损伤火焰特效 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F018 地面载具简化击毁通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F01A 单发请求的触发组与成员选择 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F01B 地面武器开始射击 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F01C 停火事件（事件可重复，条数不能用于推算射击次数） | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F026 炮塔轴 0 控制值覆盖 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F027 炮塔轴 1 控制值覆盖 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F028 任务触发动作 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F02D 反射数据批次，含玩家槽位记录 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F02F 单位重生请求 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F030 单位重生 | table | 11 | 0 | 0 | 0 | 0 | 0 |
| F031 损伤部件状态更新 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F032 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F033 维修相关通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F037 探测对象的本地选取计时 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F038 所属玩家视向与附加状态 | partial | 13 | 6 | 9 | 5 | 4 | 0 |
| F03B 脚本 HUD 提示 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04B 单位死亡事件（死亡通知不等于实体销毁） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F04D 飞机爆炸事件与燃油缩放 | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F04E 单位死亡位置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04F 损伤碎块版本检查 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F050 单位弃车或跳伞处理 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F052 武器槽水平角与俯仰角 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F053 单位补给通知请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F054 单位补给通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F055 双方任务结果 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F056 暴击战报 | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F058 击毁战报 | table | 16 | 0 | 0 | 0 | 0 | 0 |
| F05B 相机切换等路径的上下文对象引用 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F05D 结算阶段通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F05E 服务器退出通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F061 起落架相关状态与三个选择位 | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F06A 任务对话及阵营筛选 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F06B ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F06F 接收标记和最近一次标志 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F070 武器槽水平角与俯仰角 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F071 空中重新装填请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F073 地面单位批量位置同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F074 地面单位运动同步变体 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F075 飞机后勤黑屏过渡触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F076 后勤动作汇总触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F077 后勤动作组合 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F078 连击解锁奖励通知 | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F07A 阵营任务指标 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F07C 共用任务计时值 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F07E 航空无线电话音请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F07F 目标选择与视向更新 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F082 单位受损效果参数 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F08F 单位变换与索引登记 | table | 4 | 3 | 4 | 3 | 3 | 0 |
| F091 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F092 基地被摧毁 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F093 单位版本重新同步 | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F093 单位版本重新同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F094 基地恢复 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F095 基地重置 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F096 任务航点标记移除 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F097 占领状态重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F099 单位关联的特效批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09A 损伤模型部件状态增量 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09B 部件增量基线回执 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09C 武器经济库存增减 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F09D 本地玩家改装更新 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F09E 机场装填请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09F 弹带装填完成 | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0A0 地面武器组单次射击请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0A1 武器装填计划更新 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0A5 炮兵目标坐标请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0A6 指定区域炮击 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0A7 攻击目标列表单项重置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0AA 单记录反射同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AB 受损视觉模型节点更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AC 地面模型毁伤与破坏模型创建 | table | 14 | 0 | 0 | 0 | 0 | 0 |
| F0B1 单位单发事件（齐射时仅凭时间无法确定炮管） | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0B2 调试绘制线段 | table | 7 | 0 | 0 | 0 | 0 | 0 |
| F0B3 调试绘制球体 | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F0B6 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0B8 区域效果重建批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BB 损伤模型事件请求（此分派未使用） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BC 损伤模型事件数据 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0BD 武器弹量绝对值更新 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0BF 竞速记录增量 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C0 个人任务结果 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0C1 本地玩家弹药初始化 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C2 携带双方空间参考的命中记录 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C3 开局参数 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C4 请求使用连杀奖励 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C7 绳索连接待处理引用清除 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C8 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C9 指令请求答复 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0CA 协助修理的准备请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0CB 损伤模型分型快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0CC 单位观察方向与参考对象状态 | table | 7 | 6 | 7 | 7 | 6 | 0 |
| F0CF 恢复状态与槽位几何同步 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0D2 订单获胜结果 | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F0D5 炮手与舰船近防系统模式 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0D6 带路程限制的地面武器开始射击 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0D7 命中位置标记与双对象分支 | table | 9 | 0 | 0 | 0 | 0 | 0 |
| F0D8 地图格点标量入队 | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0DB 武器位置批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0DD 地面载具扳机组选择请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0DF 天气与天光参数同步 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0E0 选择治疗部位并更新乘员治疗时间 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E1 驾驶员与炮手换员计时请求 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0E2 地面载具修理请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0E3 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E6 坦克局部冲量与作用点 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0E7 地面模型毁伤效果触发与空间裁切 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0E8 地面模型变换更新 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0E9 单位命中效果通知 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0EC 任务提示显示或隐藏 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0ED 拾取物品的本地提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0EF 竞速区段记录序列 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0F0 定时引信距离设置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0F6 侦察预设与结果回执 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0F7 对象物理状态（长布局） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F8 对象物理状态（短布局） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F9 加油相关通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FA 加油汇总标志的条件重写 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FB 舰船单发请求的按炮塔选项 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0FD 切换备用射速 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0FF 舰船蒸汽特效状态 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F100 独立发动机控制开关 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F101 请求修理帮助的准备状态 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F102 射击统计文本与关联位置 | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F103 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F104 命中伤害文字报告 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F108 红外投射器开关 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F10A 夜视模式切换 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F10C 鱼雷可视对象重建 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F10F 受任务范围限制的目标指示请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F111 任务结果通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F112 启动速度增压 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F113 按玩家槽请求炮塔瞄准方向 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F114 炮塔瞄准方向更新 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F115 竞速倒计时重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F116 任务成功或失败 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F117 命中反馈与事件序号 | table | 3 | 2 | 3 | 3 | 3 | 0 |
| F118 部件耗尽提示 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F119 升降光学装置 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F11A 回放投射物分组状态 | partial | 21 | 21 | 15 | 15 | 3 | 0 |
| F11E 支援单位启动与初始变换 | table | 7 | 0 | 0 | 0 | 0 | 0 |
| F11F 隐身状态请求 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F120 友军误伤警告提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F121 主动防护条目与世界位置 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F122 地形变形格点更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F123 地形修改分块游程 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F124 推土铲目标状态 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F125 地面武器锁定请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F126 地面武器锁定请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F127 协助灭火的准备请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F128 请求灭火帮助的开关 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F129 支援单位启用状态与弹射器 | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F12A 瞄具距离设置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F12F 地形核对位置和双高度网格 | partial | 13 | 12 | 13 | 13 | 0 | 0 |
| F130 对抗措施触发与烟幕反馈 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F131 动作栏当前快捷动作 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F132 主动防护导致射击失败的提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F133 单位相关爆炸通知 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F134 支援飞机切换请求的槽号 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F139 舰船主副武器扳机联动 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F13A 地面模型毁伤提示的索引与比例 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F13B 回放损伤模型部件快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F13C 命中反馈与事件序号 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F13D 地面载具残骸切除随机种子 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F13E 飞机受击拖迹效果 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F140 单位控制关联清除与目标选择 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F141 无人机目标指示点请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F142 限时 HUD 与战术地图标记 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F143 基准测试模式设置 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F144 单位受击方向与效果掩码 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F148 任务指定音乐事件 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F14B 损伤模型条目状态与效果选择 | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F14C 舰船部件损伤效果控制 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F14D 潜望镜启用请求 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F14F 策略命令节点插入（指定槽） | table | 7 | 0 | 0 | 0 | 0 | 0 |
| F150 策略命令节点清理（指定槽） | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F151 烟花使用事件 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F152 烟花使用流程的后续通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F153 客户端消息，业务未定 | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F154 潜艇声学诱饵与舰船红外对抗共用触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F155 指定槽的策略命令队列快照 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F156 单位损伤显示状态与责任对象引用 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F157 严重毁伤战报 | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F158 任务支援单位重生 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F159 舰船命中与装甲阻挡事件 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F15B 舰船电子战状态更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F15D 引信模式索引 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F15E 舰船暴击事件与阵亡乘员增量 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F15F 弹丸命中与爆炸回放快照 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F160 舰船电子战 · 按索引标记受抑制投射物 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F161 批量置位装填组 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F162 舰船命中反馈 · 跳弹或未击穿 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F163 按键装填提示的可见性 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F164 策略命令节点插入（无槽前缀） | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F165 策略命令节点清理（无槽前缀） | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F166 舰船寻路目标记录列表 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F167 策略模式舰船操作状态 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F168 烟幕停用 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F169 地面模型乘员命中与更新条件 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F16A 相机视线世界参考点与 HUD 投影 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F16C 坦克替代操控模式 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F16D 舰船反向推进控制与复位 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F16E 鱼雷瞄具开关与双分量状态 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F16F 装填控制标志 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F170 装填组计划值复位 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F172 目标引用中继 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F173 深水炸弹起爆深度设置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F174 按触发类别停用导引头 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F175 导引头跟踪状态切换 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F176 舰船鱼雷命中特殊提示 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F177 弹体第一视角相机控制 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F179 无线电探测界面通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17A 武器对象的双字节缓存更新 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F17B 武器故障及重新装填提示路径 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F17C 弹丸生成批次与属性键序列 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17D 武器槽选择记录的应用与删除 | table | 4 | 0 | 0 | 0 | 0 | 0 |

## 已核字段与候选消息的局部证据

以下名称是用途标签。候选编号仅确认局部操作。

B091 与 B092 共用查找键。位集分支按信封槽 s 取字 s >> 5，位为 1 << (s & 31)。B091 要求本地标签等于 #2 且不同于 #3，扩容成功或容量足够后置位，仅首次增加计数。负计时改为 2。另一模式直接增加计数并置计时为 4。B092 要求标签等于 #2 且槽有效且已置位，清位减一，计数不再为正时清空并置计时为 −1。具体玩法和时间单位待核。

- B001 (associated) · `1=ringReadCursor`
- B091 (candidate) · `1=lookupKey, 2=matchingTag, 3=excludedTag`
- B092 (candidate) · `1=lookupKey, 2=matchingTag`
- B11D (candidate) · `1=objectKey`
- D043 (associated) · `7=objectReference`
- D11B (associated) · `1=useKillStreaks`
- F038 (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=direction, 9=flaggedIndex, 10=scalar, 11=present, 12=objectReference, 13=normalized`
- F08F (associated) · `1=translation, 2=rotation, 3=registrationIndex, 4=?`
- F09F (associated) · `1=triggerNo, 2=gunNo, 3=beltRounds`
- F0CC (associated) · `1=rotation, 2=relativeOffset, 3=direction, 4=?, 5=viewScalar, 6=resolveReference, 7=objectReference`
- F0D8 (associated) · `1=mapPoint, 2=queuedScalar, 3=exclusionTag`
- F0E1 (associated) · `1=crewTimerRequest`
- F0FD (associated) · `1=isAlternativeShotFreq`
- F100 (associated) · `1=isSeparatedEnginesControl`
- F108 (associated) · `1=irProjectorEnabled`
- F117 (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=?`
- F119 (associated) · `1=opticsRequest`
- F11A (associated) · `rockets.count=count, rockets.flagA=flagA, rockets.positionOnly=positionOnly, rockets.handle=handle, rockets.positionWidth=positionWidth, rockets.position=position, rockets.dynamic=dynamic, bombs.count=count, bombs.flagA=flagA, bombs.positionOnly=positionOnly, bombs.handle=handle, bombs.positionWidth=positionWidth, bombs.position=position, bombs.dynamic=dynamic, torpedoes.count=count, torpedoes.flagA=flagA, torpedoes.positionOnly=positionOnly, torpedoes.handle=handle, torpedoes.positionWidth=positionWidth, torpedoes.position=position, torpedoes.dynamic=dynamic`
- F11F (associated) · `1=stealthEnabled`
- F124 (associated) · `1=shovelRequest`
- F12F (associated) · `1=unitPos, 2=transform, 3=width, 4=height, 5=minLevel, 6=minDigLevel, 7=maxLevel, 8=?, 9=zeroHeightCode, 10=minDigHeight, 11=center, 12=radius, 13=spacing`
- F139 (associated) · `1=arePriSecTriggersCombined`
- F13A (associated) · `2=partIndex, 3=ratio`
- F143 (associated) · `1=forceBenchmark`
- F14D (associated) · `1=periscopeRequest`
- F163 (associated) · `1=hintVisibility`
- F16C (associated) · `1=isEnableAlternativeTankControl`
- F177 (associated) · `1=fpvShellCameraControlEnabled`
