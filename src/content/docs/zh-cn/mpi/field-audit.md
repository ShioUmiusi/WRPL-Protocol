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
| B013 空爆弹丸重建 | table | 4 | 0 | 1 | 1 | 1 | 0 |
| B01D ? | table | 21 | 0 | 3 | 3 | 3 | 0 |
| B01E 主机换机结果 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| B02C 任务时间倍率及触发器时基 | table | 2 | 0 | 1 | 1 | 1 | 0 |
| B03D 得分与奖励消息 | table | 9 | 0 | 0 | 0 | 0 | 0 |
| B040 航空命中统计提交 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B042 航空位置统计提交 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B060 按玩家清除模型同步重试计时 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B062 观战请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B063 载具控制历史确认或重置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| B065 飞行模型控制输入 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B066 飞行模型权威状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B067 反射对象变量选择 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B068 任务事件分派 | table | 3 | 3 | 3 | 3 | 0 | 0 |
| B069 单位差分同步的包号确认与重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B06E 损伤部件累计命中数 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B072 中继的预设语音指令 | table | 8 | 0 | 1 | 1 | 1 | 0 |
| B07B F07A 进度确认 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| B07D F07C 进度确认 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B083 飞行模型同步偏差统计 | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B085 弃机计时器到期通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B088 预设语音指令请求 | table | 7 | 0 | 1 | 1 | 1 | 0 |
| B08B 载具控制输入历史包 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08C 载具权威状态 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B08D 含武器状态的序列批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B090 按名称更新整数属性 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| B091 单位版本槽登记 | table | 3 | 3 | 3 | 3 | 3 | 0 |
| B092 单位版本槽撤销 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| B095 地面载具失同步统计 | table | 7 | 0 | 0 | 0 | 0 | 0 |
| B097 地面载具离车请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B098 重生信息与槽栏刷新 | table | 8 | 0 | 2 | 2 | 2 | 0 |
| B0A2 请求重生基地重新同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A3 单位部分物理状态快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0A8 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B4 客户端模块清单上报 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0B7 主机下发玩家 ES 更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0BA 客户端模块清单基线 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| B0C5 允许绞盘牵引及适用范围 | table | 2 | 0 | 2 | 2 | 2 | 0 |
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
| D007 步兵成员槽清理通知 | table | 2 | 0 | 1 | 1 | 1 | 0 |
| D008 步兵成员状态迁移 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D009 步兵对象阶段与清理条件 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D00A 步兵成员参考位置 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00B 步兵成员运动乘数 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D00F 单位附加物配置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D01F 炮弹空爆特效 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| D020 联动炮塔双分量控制更新 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D039 延迟复制对象构造数据 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D03E 一组 32 位和三组 96 位 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D03F 过场动画计时状态 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| D041 武器槽瞄准参考点与角度缓存控制 | table | 3 | 3 | 3 | 3 | 2 | 0 |
| D043 回放镜头参数 | table | 7 | 1 | 2 | 2 | 2 | 0 |
| D044 相机控制列表槽同步 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| D045 设置本地玩家编号 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D046 单位武器装填事件 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D047 航空发动机分槽状态；转速解释为候选，精确单位未定 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D048 飞机碰撞点特效批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D04A 座舱仪表输入快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| D079 单位异步切换关联通知 | table | 2 | 0 | 1 | 1 | 1 | 0 |
| D089 贴花列表处理模式 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| D08E 定向自毁特效 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| D0AD 单位延迟状态同步 | table | 1 | 1 | 1 | 1 | 1 | 0 |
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
| F026 炮塔轴 0 控制值覆盖 | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F027 炮塔轴 1 控制值覆盖 | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F028 任务触发动作 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F02D 反射数据批次，含玩家槽位记录 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F02F 单位重生请求 | table | 3 | 3 | 3 | 3 | 1 | 0 |
| F030 单位重生 | table | 11 | 3 | 5 | 5 | 3 | 0 |
| F031 损伤部件状态更新 | table | 4 | 2 | 4 | 4 | 2 | 0 |
| F032 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F033 维修相关通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F037 探测对象的本地选取计时 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F038 所属玩家视向与附加状态 | partial | 13 | 6 | 9 | 5 | 4 | 0 |
| F03B 脚本 HUD 提示 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04B 单位死亡事件（死亡通知不等于实体销毁） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F04D 飞机爆炸事件与燃油缩放 | table | 5 | 2 | 5 | 5 | 4 | 0 |
| F04E 单位死亡位置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F04F 损伤碎块版本检查 | table | 3 | 2 | 3 | 3 | 1 | 0 |
| F050 单位弃车或跳伞处理 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F052 武器槽水平角与俯仰角 | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F053 单位补给通知请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F054 单位补给通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F055 双方任务结果 | table | 2 | 0 | 2 | 2 | 2 | 0 |
| F056 暴击战报 | table | 6 | 0 | 0 | 0 | 0 | 0 |
| F058 击毁战报 | table | 16 | 0 | 1 | 1 | 1 | 0 |
| F05B 相机切换等路径的上下文对象引用 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F05D 结算阶段通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F05E 服务器退出通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F061 起落架相关状态与三个选择位 | table | 6 | 4 | 6 | 6 | 5 | 0 |
| F06A 任务对话及阵营筛选 | table | 4 | 4 | 4 | 4 | 1 | 0 |
| F06B ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F06F 接收标记和最近一次标志 | table | 1 | 0 | 1 | 1 | 1 | 0 |
| F070 武器槽水平角与俯仰角 | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F071 空中重新装填请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F073 地面单位批量位置同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F074 地面单位运动同步变体 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F075 飞机后勤黑屏过渡触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F076 后勤动作汇总触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F077 后勤动作组合 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F078 连击解锁奖励通知 | table | 5 | 5 | 5 | 5 | 0 | 0 |
| F07A 阵营任务指标 | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F07C 共用任务计时值 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F07E 航空无线电话音请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F07F 目标选择与视向更新 | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F082 单位受损效果参数 | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F08F 单位变换与索引登记 | table | 4 | 3 | 4 | 3 | 3 | 0 |
| F091 ? | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F092 基地被摧毁 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F093 单位版本重新同步 | table | 8 | 2 | 4 | 4 | 3 | 0 |
| F093 单位版本重新同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F094 基地恢复 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F095 基地重置 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F096 任务航点标记移除 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F097 占领状态重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F099 单位关联的特效批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09A 损伤模型部件状态增量 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09B 部件增量基线回执 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09C 武器经济库存增减 | table | 4 | 4 | 4 | 4 | 0 | 0 |
| F09D 本地玩家改装更新 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F09E 机场装填请求 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F09F 弹带装填完成 | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0A0 地面武器组单次射击请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0A1 武器装填计划更新 | table | 2 | 2 | 2 | 2 | 0 | 0 |
| F0A5 炮兵目标坐标请求 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0A6 指定区域炮击 | table | 4 | 4 | 4 | 4 | 2 | 0 |
| F0A7 攻击目标列表单项重置 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0AA 单记录反射同步 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AB 受损视觉模型节点更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0AC 地面模型毁伤与破坏模型创建 | table | 14 | 0 | 2 | 2 | 2 | 0 |
| F0B1 单位单发事件（齐射时仅凭时间无法确定炮管） | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0B2 调试绘制线段 | table | 7 | 7 | 7 | 7 | 2 | 0 |
| F0B3 调试绘制球体 | table | 8 | 3 | 8 | 8 | 2 | 0 |
| F0B6 ? | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0B8 区域效果重建批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BB 损伤模型事件请求（此分派未使用） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0BC 损伤模型事件数据 | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F0BD 武器弹量绝对值更新 | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F0BF 竞速记录增量 | table | 3 | 3 | 3 | 3 | 1 | 0 |
| F0C0 个人任务结果 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F0C1 本地玩家弹药初始化 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C2 携带双方空间参考的命中记录 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C3 开局参数 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0C4 请求使用连杀奖励 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C7 绳索连接待处理引用清除 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C8 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0C9 指令请求答复 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0CA 协助修理的准备请求 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F0CB 损伤模型分型快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0CC 单位观察方向与参考对象状态 | table | 7 | 6 | 7 | 7 | 6 | 0 |
| F0CF 恢复状态与槽位几何同步 | table | 4 | 4 | 4 | 4 | 3 | 0 |
| F0D2 订单获胜结果 | table | 5 | 5 | 5 | 5 | 1 | 0 |
| F0D5 炮手与舰船近防系统模式 | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F0D6 带路程限制的地面武器开始射击 | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F0D7 命中位置标记与双对象分支 | table | 9 | 0 | 0 | 0 | 0 | 0 |
| F0D8 地图格点标量入队 | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F0DB 武器位置批次 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0DD 地面载具扳机组选择请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0DF 天气与天光参数同步 | table | 4 | 0 | 1 | 1 | 1 | 0 |
| F0E0 选择治疗部位并更新乘员治疗时间 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0E1 驾驶员与炮手换员计时请求 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0E2 地面载具修理请求 | table | 2 | 0 | 2 | 2 | 2 | 0 |
| F0E3 按单位版本匹配的嵌套状态更新 | partial | 4 | 4 | 4 | 4 | 0 | 0 |
| F0E6 坦克局部冲量与作用点 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0E7 地面模型毁伤效果触发与空间裁切 | table | 3 | 0 | 0 | 0 | 0 | 0 |
| F0E8 地面模型变换更新 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F0E9 单位命中效果通知 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0EC 任务提示显示或隐藏 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F0ED 拾取物品的本地提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0EF 竞速区段记录序列 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F0F0 定时引信距离设置 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0F6 侦察预设与结果回执 | table | 2 | 0 | 2 | 2 | 2 | 0 |
| F0F7 对象物理状态（长布局） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F8 对象物理状态（短布局） | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0F9 加油相关通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FA 加油汇总标志的条件重写 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F0FB 舰船单发请求的按炮塔选项 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0FD 切换备用射速 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F0FF 舰船蒸汽特效状态 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F100 独立发动机控制开关 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F101 请求修理帮助的准备状态 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F102 射击统计文本与关联位置 | table | 8 | 0 | 0 | 0 | 0 | 0 |
| F103 ? | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F104 命中伤害文字报告 | table | 4 | 4 | 4 | 4 | 1 | 0 |
| F108 红外投射器开关 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F10A 夜视模式切换 | table | 2 | 2 | 2 | 2 | 0 | 0 |
| F10C 鱼雷可视对象重建 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F10F 受任务范围限制的目标指示请求 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F111 任务结果通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F112 启动速度增压 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F113 按玩家槽请求炮塔瞄准方向 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F114 炮塔瞄准方向更新 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F115 竞速倒计时重置 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F116 任务成功或失败 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F117 命中反馈与事件序号 | table | 3 | 2 | 3 | 3 | 3 | 0 |
| F118 部件耗尽提示 | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F119 升降光学装置 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F11A 回放投射物分组状态 | partial | 21 | 21 | 15 | 15 | 3 | 0 |
| F11E 支援单位启动与初始变换 | table | 7 | 0 | 3 | 3 | 3 | 0 |
| F11F 隐身状态请求 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F120 友军误伤警告提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F121 主动防护条目与世界位置 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F122 地形变形格点更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F123 地形修改分块游程 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F124 推土铲目标状态 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F125 地面武器锁定请求 | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F126 地面武器锁定请求 | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F127 协助灭火的准备请求 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F128 请求灭火帮助的开关 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F129 支援单位启用状态与弹射器 | table | 5 | 0 | 2 | 2 | 2 | 0 |
| F12A 瞄具距离设置 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F12F 地形核对位置和双高度网格 | partial | 13 | 12 | 13 | 13 | 0 | 0 |
| F130 对抗措施触发与烟幕反馈 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F131 动作栏当前快捷动作 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F132 主动防护导致射击失败的提示 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F133 单位相关爆炸通知 | table | 4 | 0 | 2 | 2 | 2 | 0 |
| F134 支援飞机切换请求的槽号 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F139 舰船主副武器扳机联动 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F13A 地面模型毁伤提示的索引与比例 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F13B 回放损伤模型部件快照 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F13C 命中反馈与事件序号 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F13D 地面载具残骸切除随机种子 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F13E 飞机受击拖迹效果 | table | 4 | 0 | 1 | 1 | 1 | 0 |
| F140 单位控制关联清除与目标选择 | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F141 无人机目标指示点请求 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F142 限时 HUD 与战术地图标记 | table | 3 | 0 | 1 | 1 | 1 | 0 |
| F143 基准测试模式设置 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F144 单位受击方向与效果掩码 | table | 4 | 0 | 0 | 0 | 0 | 0 |
| F148 任务指定音乐事件 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F14B 损伤模型条目状态与效果选择 | table | 6 | 0 | 3 | 3 | 3 | 0 |
| F14C 舰船部件损伤效果控制 | table | 4 | 0 | 3 | 3 | 3 | 0 |
| F14D 潜望镜启用请求 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F14F 策略命令节点插入（指定槽） | table | 7 | 0 | 1 | 1 | 1 | 0 |
| F150 策略命令节点清理（指定槽） | table | 3 | 0 | 1 | 1 | 1 | 0 |
| F151 烟花使用事件 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F152 烟花使用流程的后续通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F153 客户端消息，业务未定 | table | 6 | 0 | 1 | 1 | 1 | 0 |
| F154 潜艇声学诱饵与舰船红外对抗共用触发 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F155 指定槽的策略命令队列快照 | table | 2 | 0 | 0 | 0 | 0 | 0 |
| F156 单位损伤显示状态与责任对象引用 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F157 严重毁伤战报 | table | 5 | 0 | 0 | 0 | 0 | 0 |
| F158 任务支援单位重生 | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F159 舰船命中与装甲阻挡事件 | table | 3 | 1 | 1 | 1 | 0 | 0 |
| F15B 舰船电子战状态更新 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F15D 引信模式索引 | table | 1 | 1 | 1 | 1 | 0 | 0 |
| F15E 舰船暴击事件与阵亡乘员增量 | table | 2 | 2 | 2 | 2 | 0 | 0 |
| F15F 弹丸命中与爆炸回放快照 | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F160 舰船电子战 · 按索引标记受抑制投射物 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F161 批量置位装填组 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F162 舰船命中反馈 · 跳弹或未击穿 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F163 按键装填提示的可见性 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F164 策略命令节点插入（无槽前缀） | table | 5 | 0 | 1 | 1 | 1 | 0 |
| F165 策略命令节点清理（无槽前缀） | table | 2 | 0 | 1 | 1 | 1 | 0 |
| F166 舰船寻路目标记录列表 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F167 策略模式舰船操作状态 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F168 烟幕停用 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F169 地面模型乘员命中与更新条件 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F16A 相机视线世界参考点与 HUD 投影 | table | 3 | 3 | 3 | 3 | 3 | 0 |
| F16C 坦克替代操控模式 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F16D 舰船反向推进控制与复位 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F16E 鱼雷瞄具开关与双分量状态 | table | 2 | 2 | 2 | 2 | 2 | 0 |
| F16F 装填控制标志 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F170 装填组计划值复位 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F172 目标引用中继 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F173 深水炸弹起爆深度设置 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F174 按触发类别停用导引头 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F175 导引头跟踪状态切换 | table | 3 | 3 | 3 | 3 | 2 | 0 |
| F176 舰船鱼雷命中特殊提示 | table | 1 | 0 | 0 | 0 | 0 | 0 |
| F177 弹体第一视角相机控制 | table | 1 | 1 | 1 | 1 | 1 | 0 |
| F179 无线电探测界面通知 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17A 武器对象的双字节缓存更新 | table | 3 | 3 | 3 | 3 | 0 | 0 |
| F17B 武器故障及重新装填提示路径 | table | 2 | 2 | 2 | 2 | 1 | 0 |
| F17C 弹丸生成批次与属性键序列 | unsegmented | 0 | 0 | 0 | 0 | 0 | 0 |
| F17D 武器槽选择记录的应用与删除 | table | 4 | 4 | 4 | 4 | 1 | 0 |

## 已核字段与候选消息的局部证据

以下名称是用途标签。候选编号仅确认局部操作。

B091 与 B092 共用查找键。位集分支按信封槽 s 取字 s >> 5，位为 1 << (s & 31)。B091 要求本地标签等于 #2 且不同于 #3，扩容成功或容量足够后置位，仅首次增加计数。负计时改为 2。另一模式直接增加计数并置计时为 4。B092 要求标签等于 #2 且槽有效且已置位，清位减一，计数不再为正时清空并置计时为 −1。本地标签是单位权威版本。计时单位待核。

- B001 (associated) · `1=ringReadCursor`
- B013 (associated) · `4=?`
- B01D (candidate) · `12=?, 15=?, 16=?`
- B02C (associated) · `2=?`
- B068 (associated) · `1=missionEvent, 2=eventArgA, 3=eventArgB`
- B072 (associated) · `2=?`
- B088 (associated) · `1=?`
- B091 (associated) · `1=unitKey, 2=requiredVersion, 3=excludedVersion`
- B092 (associated) · `1=unitKey, 2=requiredVersion`
- B098 (associated) · `5=?, 7=?`
- B0C5 (associated) · `1=?, 2=?`
- B11D (candidate) · `1=objectKey`
- D007 (associated) · `2=?`
- D03F (associated) · `1=cutsceneTimerState`
- D041 (associated) · `1=slot, 2=usePoint, 3=referencePoint`
- D043 (associated) · `6=?, 7=objectReference`
- D079 (associated) · `2=?`
- D0AD (associated) · `1=delayed`
- D11B (associated) · `1=useKillStreaks`
- F026 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F027 (associated) · `1=axisIndex, 2=axisSnapshot, 3=enabled`
- F02F (associated) · `1=base, 2=onPlayer, 3=pos`
- F030 (associated) · `2=position, 6=?, 7=?, 8=spawnBase, 9=spawnArea`
- F031 (associated) · `1=partKey, 2=hashInput, 3=?, 4=?`
- F038 (associated) · `1=?, 2=?, 3=?, 4=?, 5=?, 6=?, 7=?, 8=direction, 9=flaggedIndex, 10=scalar, 11=present, 12=objectReference, 13=normalized`
- F04D (associated) · `1=mode, 2=fuelIndex, 3=?, 4=?, 5=?`
- F04F (associated) · `1=fragmentIndex, 2=unitVersion, 3=?`
- F052 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F055 (associated) · `1=?, 2=?`
- F058 (associated) · `8=?`
- F061 (associated) · `1=unitVersion, 2=pairSelectorA, 3=pairSelectorB, 4=pairSelectorC, 5=?, 6=?`
- F06A (associated) · `1=message, 2=speaker, 3=teamIdx, 4=showInGame`
- F06F (unknown) · `1=?`
- F070 (associated) · `1=unitVersion, 2=slot, 3=azimuth, 4=elevation`
- F078 (associated) · `1=playerId, 2=unlockKey, 3=stage, 4=wp, 5=exp`
- F07A (associated) · `1=updateSequence, 2=team, 3=innerStream`
- F07F (associated) · `1=targetRef, 2=direction, 3=scale`
- F082 (associated) · `1=countEffects, 2=delay, 3=offset, 4=radiusOffset`
- F08F (associated) · `1=translation, 2=rotation, 3=registrationIndex, 4=?`
- F093 (associated) · `1=objectKey, 6=unitVersion, 7=?, 8=?`
- F09C (associated) · `1=economyKey, 2=lookupA, 3=lookupB, 4=quantityDelta`
- F09F (associated) · `1=triggerNo, 2=gunNo, 3=beltRounds`
- F0A1 (associated) · `1=triggerGroup, 2=reloadTime`
- F0A5 (associated) · `1=artilleryPoint`
- F0A6 (associated) · `1=targetCenter, 2=seed, 3=startTime, 4=lookupKey`
- F0AC (associated) · `1=?, 14=?`
- F0B2 (associated) · `1=p0, 2=p1, 3=color0, 4=color1, 5=color2, 6=color3, 7=displayParam`
- F0B3 (associated) · `1=center, 2=radius, 3=?, 4=?, 5=?, 6=?, 7=?, 8=displayParam`
- F0BC (associated) · `1=objectRef, 2=eventStream`
- F0BD (associated) · `1=weaponSlot, 2=ammoIndex, 3=ammoCount`
- F0BF (associated) · `1=recordIndex, 2=rangeId, 3=delta`
- F0C0 (associated) · `1=missionResultPath, 2=resultBit`
- F0CA (associated) · `1=repairAssistee, 2=requestedState`
- F0CC (associated) · `1=rotation, 2=relativeOffset, 3=direction, 4=?, 5=viewScalar, 6=resolveReference, 7=objectReference`
- F0CF (associated) · `1=slot, 2=point, 3=transform, 4=updateHistory`
- F0D2 (associated) · `1=player, 2=orderId, 3=score, 4=wp, 5=exp`
- F0D5 (associated) · `1=mode, 2=branch`
- F0D6 (associated) · `1=trigger, 2=groupPair, 3=distanceLimit`
- F0D8 (associated) · `1=mapPoint, 2=queuedScalar, 3=exclusionTag`
- F0DF (associated) · `4=?`
- F0E1 (associated) · `1=crewTimerRequest`
- F0E2 (associated) · `1=?, 2=?`
- F0E3 (associated) · `1=unitVersion, 2=stateScalar, 3=matchKey, 4=stateStream`
- F0F0 (associated) · `1=distanceMeters`
- F0F6 (associated) · `1=?, 2=?`
- F0FB (associated) · `1=singleShotByTurret`
- F0FD (associated) · `1=isAlternativeShotFreq`
- F100 (associated) · `1=isSeparatedEnginesControl`
- F101 (associated) · `1=repairAssistant, 2=requestedState`
- F104 (associated) · `1=unitRef, 2=partNameIndex, 3=level, 4=source`
- F108 (associated) · `1=irProjectorEnabled`
- F10A (associated) · `1=requestedMode, 2=previousMode`
- F117 (associated) · `1=lookupKey + sequenceEnd, 2=feedbackFlags, 3=?`
- F118 (associated) · `1=unitRef, 2=partNameIndex`
- F119 (associated) · `1=opticsRequest`
- F11A (associated) · `rockets.count=count, rockets.flagA=flagA, rockets.positionOnly=positionOnly, rockets.handle=handle, rockets.positionWidth=positionWidth, rockets.position=position, rockets.dynamic=dynamic, bombs.count=count, bombs.flagA=flagA, bombs.positionOnly=positionOnly, bombs.handle=handle, bombs.positionWidth=positionWidth, bombs.position=position, bombs.dynamic=dynamic, torpedoes.count=count, torpedoes.flagA=flagA, torpedoes.positionOnly=positionOnly, torpedoes.handle=handle, torpedoes.positionWidth=positionWidth, torpedoes.position=position, torpedoes.dynamic=dynamic`
- F11E (associated) · `1=?, 5=?, 6=?`
- F11F (associated) · `1=stealthEnabled`
- F124 (associated) · `1=shovelRequest`
- F125 (associated) · `1=?`
- F126 (associated) · `1=?`
- F127 (associated) · `1=extinguishAssistee, 2=requestedState`
- F128 (associated) · `1=extinguishAssistant, 2=requestedState`
- F129 (associated) · `1=?, 4=?`
- F12A (associated) · `1=sightDistance`
- F12F (associated) · `1=unitPos, 2=transform, 3=width, 4=height, 5=minLevel, 6=minDigLevel, 7=maxLevel, 8=?, 9=zeroHeightCode, 10=minDigHeight, 11=center, 12=radius, 13=spacing`
- F133 (associated) · `2=?, 3=?`
- F139 (associated) · `1=arePriSecTriggersCombined`
- F13A (associated) · `2=partIndex, 3=ratio`
- F13E (associated) · `1=?`
- F140 (associated) · `1=?`
- F142 (associated) · `3=?`
- F143 (associated) · `1=forceBenchmark`
- F14B (associated) · `1=?, 2=?, 3=?`
- F14C (associated) · `3=?, 4=?, 5=?`
- F14D (associated) · `1=periscopeRequest`
- F14F (associated) · `2=?`
- F150 (associated) · `2=?`
- F153 (unknown) · `6=?`
- F158 (associated) · `1=?`
- F159 (associated) · `2=eventKey`
- F15D (associated) · `1=fuseModeIndex`
- F15E (associated) · `1=eventKey, 2=crewKilledDelta`
- F15F (associated) · `1=objectRefA, 2=innerStream, 3=objectRefB`
- F162 (associated) · `1=ricochetSelector`
- F163 (associated) · `1=hintVisibility`
- F164 (associated) · `1=?`
- F165 (associated) · `1=?`
- F167 (associated) · `1=shipStrategyAction`
- F169 (associated) · `1=crewHitUpdateFlag`
- F16A (associated) · `1=cameraScalar, 2=projectionEnabled, 3=worldPoint`
- F16C (associated) · `1=isEnableAlternativeTankControl`
- F16E (associated) · `1=enabled, 2=sightPair`
- F173 (associated) · `1=dcExplosionDepth`
- F175 (associated) · `1=trackingId, 2=triggerGroup, 3=time`
- F177 (associated) · `1=fpvShellCameraControlEnabled`
- F17A (associated) · `1=weaponIndex, 2=cacheKey, 3=result`
- F17B (associated) · `1=weaponIndex, 2=addend`
- F17D (associated) · `1=key, 2=apply, 3=matchAndSlot, 4=timeCode`

## 字段证据与计算

JSON 身份键由编号、写入器、读取器及字段号组成。W 是写入组，R 是独立读取分支，A 是处理器字段流，P 是提交链上的同偏移写入候选。W/R/A 来自 2.63.0.50，P 来自 2.63.0.54，需匹配整组原语。P 不能单独证明赋值生效。位宽和原始位读写不代表已知物理单位或量化。

| 字段 | 用途 | 证据 | 编码 → 解码 | 生效条件或效果 |
|---|---|---|---|---|
| B001 #1 | ringReadCursor | WAP | u8 → u8 | — |
| B00C #1 | ? | WA | ? → ? | — |
| B00C #2 | ? | WA | ? → ? | — |
| B00C #3 | ? | W | ? → ? | — |
| B013 #1 | ? | WP | ? → ? | — |
| B013 #2 | ? | WR | ? → ? | — |
| B013 #3 | ? | WRAP | ? → ? | — |
| B013 #4 | ? | W | bit → bit | — |
| B01D #1 | ? | WR | ? → ? | — |
| B01D #2 | ? | WR | ? → ? | — |
| B01D #3 | ? | WR | ? → ? | — |
| B01D #4 | ? | WR | ? → ? | — |
| B01D #5 | ? | WR | ? → ? | — |
| B01D #6 | ? | WR | ? → ? | — |
| B01D #7 | ? | WR | ? → ? | — |
| B01D #8 | ? | WR | ? → ? | — |
| B01D #9 | ? | WR | ? → ? | — |
| B01D #10 | ? | WR | ? → ? | — |
| B01D #11 | ? | WR | ? → ? | — |
| B01D #12 | ? | W | bit → bit | — |
| B01D #13 | ? | WR | ? → ? | — |
| B01D #14 | ? | WR | ? → ? | — |
| B01D #15 | ? | W | bit → bit | — |
| B01D #16 | ? | W | bit → bit | — |
| B01D #17 | ? | WR | ? → ? | — |
| B01D #18 | ? | WR | ? → ? | — |
| B01D #19 | ? | WR | ? → ? | — |
| B01D #20 | ? | W | ? → ? | — |
| B01D #21 | ? | WR | ? → ? | — |
| B01E #1 | ? | WRA | ? → ? | — |
| B01E #2 | ? | WRA | ? → ? | — |
| B01E #3 | ? | WRA | ? → ? | — |
| B01E #4 | ? | WRA | ? → ? | — |
| B02C #1 | ? | WAP | ? → ? | — |
| B02C #2 | ? | W | bit → bit | — |
| B03D #1 | ? | WRA | ? → ? | — |
| B03D #2 | ? | WRA | ? → ? | — |
| B03D #3 | ? | WRA | ? → ? | — |
| B03D #4 | ? | WRA | ? → ? | — |
| B03D #5 | ? | WRA | ? → ? | — |
| B03D #6 | ? | WR | ? → ? | — |
| B03D #7 | ? | WRA | ? → ? | — |
| B03D #8 | ? | WR | ? → ? | — |
| B03D #9 | ? | WR | ? → ? | — |
| B062 #1 | ? | WAP | ? → ? | — |
| B063 #1 | ? | W | ? → ? | — |
| B067 #1 | ? | WAP | ? → ? | — |
| B067 #2 | ? | WAP | ? → ? | — |
| B068 #1 | missionEvent | WP | u32 → u32 | unsigned event &lt;= 13 |
| B068 #2 | eventArgA | WP | bits32 → bits32 | — |
| B068 #3 | eventArgB | WP | bits32 → bits32 | — |
| B06E #1 | ? | WAP | ? → ? | — |
| B06E #2 | ? | WAP | ? → ? | — |
| B072 #1 | ? | WRP | ? → ? | — |
| B072 #2 | ? | W | bit → bit | — |
| B072 #3 | ? | WRP | ? → ? | — |
| B072 #4 | ? | WRP | ? → ? | — |
| B072 #5 | ? | WRP | ? → ? | — |
| B072 #6 | ? | WR | ? → ? | — |
| B072 #7 | ? | WRP | ? → ? | — |
| B072 #8 | ? | WRP | ? → ? | — |
| B07B #1 | ? | WP | ? → ? | — |
| B07B #2 | ? | WP | ? → ? | — |
| B07B #3 | ? | WP | ? → ? | — |
| B07D #1 | ? | WP | ? → ? | — |
| B07D #2 | ? | WP | ? → ? | — |
| B083 #1 | ? | WRAP | ? → ? | — |
| B083 #2 | ? | WRAP | ? → ? | — |
| B083 #3 | ? | WRAP | ? → ? | — |
| B083 #4 | ? | WRAP | ? → ? | — |
| B083 #5 | ? | WRAP | ? → ? | — |
| B083 #6 | ? | WRAP | ? → ? | — |
| B083 #7 | ? | WRP | ? → ? | — |
| B088 #1 | ? | W | bit → bit | — |
| B088 #2 | ? | WRP | ? → ? | — |
| B088 #3 | ? | WRP | ? → ? | — |
| B088 #4 | ? | WRP | ? → ? | — |
| B088 #5 | ? | WR | ? → ? | — |
| B088 #6 | ? | WRP | ? → ? | — |
| B088 #7 | ? | WRP | ? → ? | — |
| B090 #1 | ? | WA | ? → ? | — |
| B090 #2 | ? | WA | ? → ? | — |
| B091 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds |
| B091 #2 | requiredVersion | WP | u8 → u8 | if mode & 4: tag == #2 |
| B091 #3 | excludedVersion | WP | u8 → u8 | if mode & 4: tag != #3 |
| B092 #1 | unitKey | WP | unitId & 2047 → u16 | lookup succeeds |
| B092 #2 | requiredVersion | WP | u8 → u8 | tag == #2 |
| B095 #1 | ? | WRAP | ? → ? | — |
| B095 #2 | ? | WRAP | ? → ? | — |
| B095 #3 | ? | WRAP | ? → ? | — |
| B095 #4 | ? | WRAP | ? → ? | — |
| B095 #5 | ? | WRAP | ? → ? | — |
| B095 #6 | ? | WRAP | ? → ? | — |
| B095 #7 | ? | WRP | ? → ? | — |
| B098 #1 | ? | WR | ? → ? | — |
| B098 #2 | ? | WR | ? → ? | — |
| B098 #3 | ? | WR | ? → ? | — |
| B098 #4 | ? | WR | ? → ? | — |
| B098 #5 | ? | W | bit → bit | — |
| B098 #6 | ? | WR | ? → ? | — |
| B098 #7 | ? | W | bit → bit | — |
| B098 #8 | ? | WR | ? → ? | — |
| B0C5 #1 | ? | W | bit → bit | — |
| B0C5 #2 | ? | W | bit → bit | — |
| B0C6 #1 | ? | W | ? → ? | — |
| B0C6 #2 | ? | WP | ? → ? | — |
| B0D0 #1 | ? | W | ? → ? | — |
| B0D1 #1 | ? | W | ? → ? | — |
| B0D1 #2 | ? | W | ? → ? | — |
| B0D3 #1 | ? | WRP | ? → ? | — |
| B0D3 #2 | ? | WRAP | ? → ? | — |
| B0D3 #3 | ? | WP | ? → ? | — |
| B0D3 #4 | ? | WRAP | ? → ? | — |
| B0D4 #1 | ? | WAP | ? → ? | — |
| B0D4 #2 | ? | WAP | ? → ? | — |
| B0E5 #1 | ? | WAP | ? → ? | — |
| B0F5 #1 | ? | W | ? → ? | — |
| B0F5 #2 | ? | W | ? → ? | — |
| B0F5 #3 | ? | WP | ? → ? | — |
| B106 #1 | ? | WA | ? → ? | — |
| B106 #2 | ? | WA | ? → ? | — |
| B107 #1 | ? | W | ? → ? | — |
| B107 #2 | ? | W | ? → ? | — |
| B10B #1 | ? | WA | ? → ? | — |
| B10B #2 | ? | WA | ? → ? | — |
| B11D #1 | objectKey | WA | u16 → u16 | checked path: (localWord & 2047) == #1 |
| B11D #2 | ? | W | ? → ? | — |
| B16B #1 | ? | WAP | ? → ? | — |
| B16B #2 | ? | WAP | ? → ? | — |
| D002 #1 | ? | WAP | ? → ? | — |
| D002 #2 | ? | WAP | ? → ? | — |
| D005 #1 | ? | WAP | ? → ? | — |
| D005 #2 | ? | W | ? → ? | — |
| D005 #3 | ? | WAP | ? → ? | — |
| D006 #1 | ? | WAP | ? → ? | — |
| D007 #1 | ? | WAP | ? → ? | — |
| D007 #2 | ? | W | bit → bit | — |
| D008 #1 | ? | WAP | ? → ? | — |
| D008 #2 | ? | WAP | ? → ? | — |
| D009 #1 | ? | WAP | ? → ? | — |
| D00A #1 | ? | WAP | ? → ? | — |
| D00A #2 | ? | WAP | ? → ? | — |
| D00B #1 | ? | WAP | ? → ? | — |
| D00B #2 | ? | WAP | ? → ? | — |
| D00F #1 | ? | W | ? → ? | — |
| D01F #1 | ? | WAP | ? → ? | — |
| D01F #2 | ? | WAP | ? → ? | — |
| D01F #3 | ? | WAP | ? → ? | — |
| D020 #1 | ? | WRAP | ? → ? | — |
| D020 #2 | ? | WRAP | ? → ? | — |
| D020 #3 | ? | WRAP | ? → ? | — |
| D020 #4 | ? | WRP | ? → ? | — |
| D03E #1 | ? | WR | ? → ? | — |
| D03E #2 | ? | W | ? → ? | — |
| D03E #3 | ? | W | ? → ? | — |
| D03E #4 | ? | W | ? → ? | — |
| D03F #1 | cutsceneTimerState | W | bit → bit | — |
| D041 #1 | slot | WAP | i16 → i16 | — |
| D041 #2 | usePoint | W | bit → bit | — |
| D041 #3 | referencePoint | WAP | 3*f32 → 3*f32 | — |
| D043 #1 | ? | WR | ? → ? | — |
| D043 #2 | ? | W | ? → ? | — |
| D043 #3 | ? | WR | ? → ? | — |
| D043 #4 | ? | W | ? → ? | — |
| D043 #5 | ? | W | ? → ? | — |
| D043 #6 | ? | W | bit → bit | — |
| D043 #7 | objectReference | WR | E → E | — |
| D044 #1 | ? | WP | ? → ? | — |
| D045 #1 | ? | WP | ? → ? | — |
| D045 #2 | ? | WP | ? → ? | — |
| D046 #1 | ? | WAP | ? → ? | — |
| D046 #2 | ? | WAP | ? → ? | — |
| D079 #1 | ? | WP | ? → ? | — |
| D079 #2 | ? | W | bit → bit | — |
| D089 #1 | ? | W | ? → ? | — |
| D089 #2 | ? | WA | ? → ? | — |
| D08E #1 | ? | WRAP | ? → ? | — |
| D08E #2 | ? | WAP | ? → ? | — |
| D08E #3 | ? | WRP | ? → ? | — |
| D08E #4 | ? | WP | ? → ? | — |
| D0AD #1 | delayed | W | bit → bit | — |
| D0FE #1 | ? | W | ? → ? | — |
| D11B #1 | useKillStreaks | W | bit → bit | — |
| D171 #1 | ? | W | ? → ? | — |
| F015 #1 | ? | WAP | ? → ? | — |
| F015 #2 | ? | WAP | ? → ? | — |
| F016 #1 | ? | WP | ? → ? | — |
| F017 #1 | ? | WP | ? → ? | — |
| F01A #1 | ? | WAP | ? → ? | — |
| F01A #2 | ? | WAP | ? → ? | — |
| F01B #1 | ? | WAP | ? → ? | — |
| F01B #2 | ? | WAP | ? → ? | — |
| F01C #1 | ? | WAP | ? → ? | — |
| F026 #1 | axisIndex | WAP | u32 → u32 | — |
| F026 #2 | axisSnapshot | WAP | f32 → f32 | — |
| F026 #3 | enabled | W | bit → bit | — |
| F027 #1 | axisIndex | WAP | u32 → u32 | — |
| F027 #2 | axisSnapshot | WAP | f32 → f32 | — |
| F027 #3 | enabled | W | bit → bit | — |
| F028 #1 | ? | WA | ? → ? | — |
| F028 #2 | ? | W | ? → ? | — |
| F028 #3 | ? | W | ? → ? | — |
| F02F #1 | base | WAP | i8 → i8 | — |
| F02F #2 | onPlayer | WAP | i32 → i32 | — |
| F02F #3 | pos | WAP | 3*f32 → 3*f32 | — |
| F030 #1 | ? | WRAP | ? → ? | — |
| F030 #2 | position | WAP | 3*f32 → 3*f32 | — |
| F030 #3 | ? | WRP | ? → ? | — |
| F030 #4 | ? | WAP | ? → ? | — |
| F030 #5 | ? | WRAP | ? → ? | — |
| F030 #6 | ? | W | bit → bit | — |
| F030 #7 | ? | W | bit → bit | — |
| F030 #8 | spawnBase | WRAP | bits32 → bits32 | — |
| F030 #9 | spawnArea | WRAP | bits32 → bits32 | — |
| F030 #10 | ? | WRAP | ? → ? | — |
| F030 #11 | ? | WRAP | ? → ? | — |
| F031 #1 | partKey | WRAP | u32 → u32 | — |
| F031 #2 | hashInput | WRAP | u32 → u32 | — |
| F031 #3 | ? | W | bit → bit | — |
| F031 #4 | ? | W | bit → bit | — |
| F037 #1 | ? | W | ? → ? | — |
| F037 #2 | ? | W | ? → ? | — |
| F03B #1 | ? | WA | ? → ? | — |
| F04D #1 | mode | W | bit → bit | — |
| F04D #2 | fuelIndex | WRAP | i32 → i32 | — |
| F04D #3 | ? | WP | 3*f32 → 3*f32 | — |
| F04D #4 | ? | WP | 3*f32 → 3*f32 | — |
| F04D #5 | ? | WP | 3*f32 → 3*f32 | — |
| F04E #1 | ? | WP | ? → ? | — |
| F04F #1 | fragmentIndex | WAP | index & 255 or constant 1 → u8 | unit version matches |
| F04F #2 | unitVersion | WAP | u8 → u8 | — |
| F04F #3 | ? | WP | f32(globalDouble) → f32 | — |
| F052 #1 | unitVersion | WRAP | u8 → u8 | — |
| F052 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count |
| F052 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F052 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F055 #1 | ? | W | bit → bit | — |
| F055 #2 | ? | W | bit → bit | — |
| F056 #1 | ? | WR | ? → ? | — |
| F056 #2 | ? | WRA | ? → ? | — |
| F056 #3 | ? | WR | ? → ? | — |
| F056 #4 | ? | WR | ? → ? | — |
| F056 #5 | ? | WRA | ? → ? | — |
| F056 #6 | ? | WRA | ? → ? | — |
| F058 #1 | ? | WRA | ? → ? | — |
| F058 #2 | ? | WRA | ? → ? | — |
| F058 #3 | ? | WR | ? → ? | — |
| F058 #4 | ? | WR | ? → ? | — |
| F058 #5 | ? | WRA | ? → ? | — |
| F058 #6 | ? | WRA | ? → ? | — |
| F058 #7 | ? | WRA | ? → ? | — |
| F058 #8 | ? | W | bit → bit | — |
| F058 #9 | ? | WRA | ? → ? | — |
| F058 #10 | ? | WRA | ? → ? | — |
| F058 #11 | ? | WRA | ? → ? | — |
| F058 #12 | ? | WRA | ? → ? | — |
| F058 #13 | ? | WRA | ? → ? | — |
| F058 #14 | ? | WRA | ? → ? | — |
| F058 #15 | ? | WRA | ? → ? | — |
| F058 #16 | ? | WRA | ? → ? | — |
| F05B #1 | ? | WAP | ? → ? | — |
| F061 #1 | unitVersion | WRAP | u8 → u8 | — |
| F061 #2 | pairSelectorA | W | bit → bit | — |
| F061 #3 | pairSelectorB | W | bit → bit | — |
| F061 #4 | pairSelectorC | W | bit → bit | — |
| F061 #5 | ? | W | bit → bit | — |
| F061 #6 | ? | W | bit → bit | — |
| F06A #1 | message | WRA | V → V | — |
| F06A #2 | speaker | WRA | V → V | — |
| F06A #3 | teamIdx | WRA | bits32 → bits32 | teamIdx == 0 &#124;&#124; teamIdx == localTeam |
| F06A #4 | showInGame | W | bit → bit | — |
| F06F #1 | ? | W | bit → bit | — |
| F070 #1 | unitVersion | WRAP | u8 → u8 | — |
| F070 #2 | slot | WRAP | u16 → u16 | table && slot &lt; count |
| F070 #3 | azimuth | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F070 #4 | elevation | WRAP | trunc(f32(degrees*64)) → i16(q)/64 degrees | — |
| F077 #1 | ? | WAP | ? → ? | — |
| F078 #1 | playerId | WRA | bits32 → bits32 | — |
| F078 #2 | unlockKey | WR | V → V | — |
| F078 #3 | stage | WRA | bits32 → bits32 | — |
| F078 #4 | wp | WRA | bits32 → bits32 | — |
| F078 #5 | exp | WRA | bits32 → bits32 | — |
| F07A #1 | updateSequence | WA | u8 → u8 | — |
| F07A #2 | team | WA | u8 → u8 | — |
| F07A #3 | innerStream | W | S → S | — |
| F07C #1 | ? | WA | ? → ? | — |
| F07C #2 | ? | W | ? → ? | — |
| F07E #1 | ? | WAP | ? → ? | — |
| F07F #1 | targetRef | W | u16 → u16 | — |
| F07F #2 | direction | WAP | 3*f32 → 3*f32 | — |
| F07F #3 | scale | WAP | f32 → f32 | — |
| F082 #1 | countEffects | WRAP | i32 → i32 | — |
| F082 #2 | delay | WRAP | 2*f32 → 2*f32 | — |
| F082 #3 | offset | WAP | 3*f32 → 3*f32 | — |
| F082 #4 | radiusOffset | WRAP | 2*f32 → 2*f32 | — |
| F08F #1 | translation | WAP | 3*f32 → 3*f32 | — |
| F08F #2 | rotation | WRAP | 4*f32 → 4*f32 | allZero => identity |
| F08F #3 | registrationIndex | WRAP | i32 → i32 | index >= 0 |
| F08F #4 | ? | WRP | 1.0f on observed sender → ? | — |
| F091 #1 | ? | W | ? → ? | — |
| F091 #2 | ? | W | ? → ? | — |
| F093 #1 | objectKey | WRAP | u16 → u16 | — |
| F093 #2 | ? | WRP | ? → ? | — |
| F093 #3 | ? | WP | ? → ? | — |
| F093 #4 | ? | WR | ? → ? | — |
| F093 #5 | ? | WP | ? → ? | — |
| F093 #6 | unitVersion | WRP | u8 → u8 | — |
| F093 #7 | ? | W | bit → bit | — |
| F093 #8 | ? | W | bit → bit | — |
| F095 #1 | ? | WP | ? → ? | — |
| F095 #2 | ? | WP | ? → ? | — |
| F09C #1 | economyKey | WRA | bits64 → bits64 | — |
| F09C #2 | lookupA | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — |
| F09C #3 | lookupB | WR | V: byte count 7/7/2 low groups first, no NUL → read byte count then exactly count bytes | — |
| F09C #4 | quantityDelta | WR | i32 → i32 | — |
| F09D #1 | ? | WA | ? → ? | — |
| F09D #2 | ? | W | ? → ? | — |
| F09D #3 | ? | W | ? → ? | — |
| F09F #1 | triggerNo | WAP | i16 → i16 | 0 &lt;= triggerNo &lt; groupCount |
| F09F #2 | gunNo | WAP | i16 → i16 | 0 &lt;= gunNo &lt; gunCount |
| F09F #3 | beltRounds | WAP | bits32 → bits32 | — |
| F0A0 #1 | ? | WAP | ? → ? | — |
| F0A1 #1 | triggerGroup | WAP | i8 → i8 | — |
| F0A1 #2 | reloadTime | WAP | bits32 → bits32 | — |
| F0A5 #1 | artilleryPoint | WAP | 3*f32 → 3*f32 | — |
| F0A6 #1 | targetCenter | WAP | 3*f32 → 3*f32 | — |
| F0A6 #2 | seed | WRAP | bits32 → bits32 | — |
| F0A6 #3 | startTime | WRAP | f32 → f32 | — |
| F0A6 #4 | lookupKey | WRAP | bits64 → bits64 | — |
| F0A7 #1 | ? | W | ? → ? | — |
| F0AC #1 | ? | W | bit → bit | — |
| F0AC #2 | ? | W | ? → ? | — |
| F0AC #3 | ? | WRAP | ? → ? | — |
| F0AC #4 | ? | WRA | ? → ? | — |
| F0AC #5 | ? | WRA | ? → ? | — |
| F0AC #6 | ? | WRA | ? → ? | — |
| F0AC #7 | ? | WRA | ? → ? | — |
| F0AC #8 | ? | WRA | ? → ? | — |
| F0AC #9 | ? | WRA | ? → ? | — |
| F0AC #10 | ? | WRA | ? → ? | — |
| F0AC #11 | ? | WRA | ? → ? | — |
| F0AC #12 | ? | WRAP | ? → ? | — |
| F0AC #13 | ? | WRA | ? → ? | — |
| F0AC #14 | ? | W | bit → bit | — |
| F0B1 #1 | ? | WAP | ? → ? | — |
| F0B1 #2 | ? | WAP | ? → ? | — |
| F0B1 #3 | ? | WAP | ? → ? | — |
| F0B2 #1 | p0 | WP | 3*f32 → 3*f32 | — |
| F0B2 #2 | p1 | WP | 3*f32 → 3*f32 | — |
| F0B2 #3 | color0 | WRP | u8 → u8 | — |
| F0B2 #4 | color1 | WR | u8 → u8 | — |
| F0B2 #5 | color2 | WR | u8 → u8 | — |
| F0B2 #6 | color3 | WR | u8 → u8 | — |
| F0B2 #7 | displayParam | WR | bits32 → bits32 | — |
| F0B3 #1 | center | WP | 3*f32 → 3*f32 | — |
| F0B3 #2 | radius | WRP | f32 → f32 | — |
| F0B3 #3 | ? | WRP | u8 → u8 | — |
| F0B3 #4 | ? | WR | u8 → u8 | — |
| F0B3 #5 | ? | WR | u8 → u8 | — |
| F0B3 #6 | ? | WR | u8 → u8 | — |
| F0B3 #7 | ? | WRP | u8 → u8 | — |
| F0B3 #8 | displayParam | WRP | bits32 → bits32 | — |
| F0BC #1 | objectRef | W | u16 → u16 | — |
| F0BC #2 | eventStream | W | S → S | — |
| F0BD #1 | weaponSlot | WAP | u8 → u8 | — |
| F0BD #2 | ammoIndex | WAP | u8 → u8 | — |
| F0BD #3 | ammoCount | WAP | bits32 → bits32 | — |
| F0BF #1 | recordIndex | WP | u8 → u8 | — |
| F0BF #2 | rangeId | WP | u16 → u16 | — |
| F0BF #3 | delta | WP | f32 → f32 | f32(previous+delta) |
| F0C0 #1 | missionResultPath | W | bit → bit | — |
| F0C0 #2 | resultBit | W | bit → bit | result=q+1 |
| F0C1 #1 | ? | WA | ? → ? | — |
| F0C1 #2 | ? | WA | ? → ? | — |
| F0C1 #3 | ? | WA | ? → ? | — |
| F0C2 #1 | ? | W | ? → ? | — |
| F0C2 #2 | ? | WA | ? → ? | — |
| F0C2 #3 | ? | W | ? → ? | — |
| F0C3 #1 | ? | WA | ? → ? | — |
| F0C3 #2 | ? | WA | ? → ? | — |
| F0C3 #3 | ? | W | ? → ? | — |
| F0C4 #1 | ? | WP | ? → ? | — |
| F0C7 #1 | ? | W | ? → ? | — |
| F0C8 #1 | ? | W | ? → ? | — |
| F0C9 #1 | ? | WP | ? → ? | — |
| F0CA #1 | repairAssistee | W | u16 → u16 | — |
| F0CA #2 | requestedState | W | bit → bit | — |
| F0CC #1 | rotation | WRA | 4*f32 → 4*f32 | — |
| F0CC #2 | relativeOffset | WA | 3*f32 → 3*f32 | — |
| F0CC #3 | direction | WA | 3*f32 → 3*f32 | — |
| F0CC #4 | ? | WRA | i16 → i16 | — |
| F0CC #5 | viewScalar | WRA | f32 → f32 | — |
| F0CC #6 | resolveReference | W | bit → bit | — |
| F0CC #7 | objectReference | WR | E → E | lookup only if #6 |
| F0CF #1 | slot | WRAP | u8 → u8 | — |
| F0CF #2 | point | W | 3*f32 → 3*f32 | — |
| F0CF #3 | transform | W | bit → bit | — |
| F0CF #4 | updateHistory | W | bit → bit | — |
| F0D2 #1 | player | WRA | i32 → i32 | on_order_result_received: player -> playerId |
| F0D2 #2 | orderId | WR | V → V | — |
| F0D2 #3 | score | WRA | f32 → f32 | on_order_result_received: param -> score |
| F0D2 #4 | wp | WRA | bits32 → bits32 | — |
| F0D2 #5 | exp | WRA | bits32 → bits32 | — |
| F0D5 #1 | mode | WAP | bits32 → bits32 | — |
| F0D5 #2 | branch | W | bit → bit | — |
| F0D6 #1 | trigger | WAP | u8 → u8 | — |
| F0D6 #2 | groupPair | WAP | u8 → triggerGroup=q>>4, ammoGroup=q&15 | — |
| F0D6 #3 | distanceLimit | WAP | u16 → f32(u16(q)) meters | — |
| F0D7 #1 | ? | WAP | ? → ? | — |
| F0D7 #2 | ? | WRAP | ? → ? | — |
| F0D7 #3 | ? | WRAP | ? → ? | — |
| F0D7 #4 | ? | WRAP | ? → ? | — |
| F0D7 #5 | ? | WRAP | ? → ? | — |
| F0D7 #6 | ? | WRP | ? → ? | — |
| F0D7 #8 | ? | WRAP | ? → ? | — |
| F0D7 #9 | ? | WRAP | ? → ? | — |
| F0D7 #10 | ? | WRAP | ? → ? | — |
| F0D8 #1 | mapPoint | W | 3*f32 → 3*f32 | mapReady && dx != 0 && dz != 0 => project; else origin |
| F0D8 #2 | queuedScalar | WA | f32 → f32 | — |
| F0D8 #3 | exclusionTag | WA | u8 → u8 | tag != localTag |
| F0DD #1 | ? | WAP | ? → ? | — |
| F0DF #1 | ? | WRA | ? → ? | — |
| F0DF #2 | ? | WR | ? → ? | — |
| F0DF #3 | ? | WRA | ? → ? | — |
| F0DF #4 | ? | W | bit → bit | — |
| F0E1 #1 | crewTimerRequest | W | bit → bit | — |
| F0E2 #1 | ? | W | bit → bit | — |
| F0E2 #2 | ? | W | bit → bit | — |
| F0E6 #1 | ? | WP | ? → ? | — |
| F0E6 #2 | ? | WP | ? → ? | — |
| F0E7 #1 | ? | WP | ? → ? | — |
| F0E7 #2 | ? | WP | ? → ? | — |
| F0E7 #3 | ? | WP | ? → ? | — |
| F0E8 #1 | ? | WP | ? → ? | — |
| F0E8 #2 | ? | WP | ? → ? | — |
| F0E8 #3 | ? | WP | ? → ? | — |
| F0E8 #4 | ? | WRP | ? → ? | — |
| F0E9 #1 | ? | W | ? → ? | — |
| F0EC #1 | ? | W | ? → ? | — |
| F0EF #1 | ? | W | ? → ? | — |
| F0EF #2 | ? | W | ? → ? | — |
| F0F0 #1 | distanceMeters | WAP | f32 → f32 | step &lt; 0: skip; d=f32(distance+offset); step == 0: d; else f32(trunc(f32(f32(d+f32(step*0.5))/step))*step) |
| F0F6 #1 | ? | W | bit → bit | — |
| F0F6 #2 | ? | W | bit → bit | — |
| F0FB #1 | singleShotByTurret | W | bit → bit | — |
| F0FD #1 | isAlternativeShotFreq | W | bit → bit | — |
| F0FF #1 | ? | WP | ? → ? | — |
| F100 #1 | isSeparatedEnginesControl | W | bit → bit | — |
| F101 #1 | repairAssistant | W | u16 → u16 | — |
| F101 #2 | requestedState | W | bit → bit | — |
| F102 #1 | ? | W | ? → ? | — |
| F102 #2 | ? | WR | ? → ? | — |
| F102 #3 | ? | WR | ? → ? | — |
| F102 #4 | ? | WR | ? → ? | — |
| F102 #5 | ? | WR | ? → ? | — |
| F102 #6 | ? | WR | ? → ? | — |
| F102 #7 | ? | WR | ? → ? | — |
| F102 #8 | ? | WR | ? → ? | — |
| F103 #1 | ? | WA | ? → ? | — |
| F104 #1 | unitRef | WR | u16 → u16 | — |
| F104 #2 | partNameIndex | WRAP | i16 → i16 | — |
| F104 #3 | level | WRAP | u8 → u8 | — |
| F104 #4 | source | WRAP | u8 → u8 | — |
| F108 #1 | irProjectorEnabled | W | bit → bit | — |
| F10A #1 | requestedMode | WAP | i32 → i32 | — |
| F10A #2 | previousMode | WAP | i32 → i32 | — |
| F10F #1 | ? | WAP | ? → ? | — |
| F114 #1 | ? | WP | ? → ? | — |
| F116 #1 | ? | WP | ? → ? | — |
| F117 #1 | lookupKey + sequenceEnd | WP | 16 + 32 → 16 + 32 | — |
| F117 #2 | feedbackFlags | WA | u8 → u8 | — |
| F117 #3 | ? | WA | f32 → f32 | — |
| F118 #1 | unitRef | W | u16 → u16 | — |
| F118 #2 | partNameIndex | WAP | i16 → i16 | — |
| F119 #1 | opticsRequest | W | bit → bit | — |
| F11E #1 | ? | W | bit → bit | — |
| F11E #2 | ? | WRAP | ? → ? | — |
| F11E #3 | ? | WRAP | ? → ? | — |
| F11E #4 | ? | WRAP | ? → ? | — |
| F11E #5 | ? | W | bit → bit | — |
| F11E #6 | ? | W | bit → bit | — |
| F11E #7 | ? | WRP | ? → ? | — |
| F11F #1 | stealthEnabled | W | bit → bit | — |
| F121 #1 | ? | WAP | ? → ? | — |
| F121 #2 | ? | WP | ? → ? | — |
| F124 #1 | shovelRequest | W | bit → bit | — |
| F125 #1 | ? | W | bit → bit | — |
| F125 #2 | ? | WAP | ? → ? | — |
| F126 #1 | ? | W | bit → bit | — |
| F126 #2 | ? | WAP | ? → ? | — |
| F127 #1 | extinguishAssistee | W | u16 → u16 | — |
| F127 #2 | requestedState | W | bit → bit | — |
| F128 #1 | extinguishAssistant | W | u16 → u16 | — |
| F128 #2 | requestedState | W | bit → bit | — |
| F129 #1 | ? | W | bit → bit | — |
| F129 #2 | ? | WRAP | ? → ? | — |
| F129 #3 | ? | WRAP | ? → ? | — |
| F129 #4 | ? | W | bit → bit | — |
| F129 #5 | ? | WRAP | ? → ? | — |
| F12A #1 | sightDistance | WAP | f32 → f32 | unit valid && !isnan(q) && q != previous |
| F131 #1 | ? | WAP | ? → ? | — |
| F133 #1 | ? | WP | ? → ? | — |
| F133 #2 | ? | W | bit → bit | — |
| F133 #3 | ? | W | bit → bit | — |
| F133 #4 | ? | WR | ? → ? | — |
| F134 #1 | ? | WAP | ? → ? | — |
| F139 #1 | arePriSecTriggersCombined | W | bit → bit | — |
| F13A #2 | partIndex | WAP | i16 → i16 | 0 &lt;= index &lt; count |
| F13A #3 | ratio | WAP | trunc(f32(clamp(t,0,1)*255)) → f32(q/255) | — |
| F13C #1 | ? | WP | ? → ? | — |
| F13C #2 | ? | WRA | ? → ? | — |
| F13C #3 | ? | WRA | ? → ? | — |
| F13C #4 | ? | WRA | ? → ? | — |
| F13D #1 | ? | WAP | ? → ? | — |
| F13E #1 | ? | W | bit → bit | — |
| F13E #2 | ? | WRAP | ? → ? | — |
| F13E #3 | ? | WRAP | ? → ? | — |
| F13E #4 | ? | WP | ? → ? | — |
| F140 #1 | ? | W | bit → bit | — |
| F140 #2 | ? | WAP | ? → ? | — |
| F141 #1 | ? | W | ? → ? | — |
| F141 #2 | ? | WAP | ? → ? | — |
| F142 #1 | ? | WP | ? → ? | — |
| F142 #2 | ? | WAP | ? → ? | — |
| F142 #3 | ? | W | bit → bit | — |
| F143 #1 | forceBenchmark | W | bit → bit | — |
| F144 #1 | ? | WRAP | ? → ? | — |
| F144 #2 | ? | WRAP | ? → ? | — |
| F144 #3 | ? | WRAP | ? → ? | — |
| F144 #4 | ? | WRAP | ? → ? | — |
| F148 #1 | ? | WA | ? → ? | — |
| F14B #1 | ? | W | bit → bit | — |
| F14B #2 | ? | W | bit → bit | — |
| F14B #3 | ? | W | bit → bit | — |
| F14B #4 | ? | WRAP | ? → ? | — |
| F14B #5 | ? | WRAP | ? → ? | — |
| F14B #6 | ? | WP | ? → ? | — |
| F14C #1 | ? | WRAP | ? → ? | — |
| F14C #3 | ? | W | bit → bit | — |
| F14C #4 | ? | W | bit → bit | — |
| F14C #5 | ? | W | bit → bit | — |
| F14D #1 | periscopeRequest | W | bit → bit | q && periscopeCanBeEnabled |
| F14F #1 | ? | WRAP | ? → ? | — |
| F14F #2 | ? | W | bit → bit | — |
| F14F #3 | ? | WRAP | ? → ? | — |
| F14F #4 | ? | WRAP | ? → ? | — |
| F14F #5 | ? | WP | ? → ? | — |
| F14F #6 | ? | WRAP | ? → ? | — |
| F14F #7 | ? | WRAP | ? → ? | — |
| F150 #1 | ? | WAP | ? → ? | — |
| F150 #2 | ? | W | bit → bit | — |
| F150 #3 | ? | WAP | ? → ? | — |
| F153 #1 | ? | WR | ? → ? | — |
| F153 #2 | ? | WR | ? → ? | — |
| F153 #3 | ? | WR | ? → ? | — |
| F153 #4 | ? | WR | ? → ? | — |
| F153 #5 | ? | WR | ? → ? | — |
| F153 #6 | ? | W | bit → bit | — |
| F155 #1 | ? | WA | ? → ? | — |
| F155 #2 | ? | W | ? → ? | — |
| F156 #1 | ? | W | ? → ? | — |
| F157 #1 | ? | WR | ? → ? | — |
| F157 #2 | ? | WRA | ? → ? | — |
| F157 #3 | ? | WR | ? → ? | — |
| F157 #4 | ? | WR | ? → ? | — |
| F157 #5 | ? | WRA | ? → ? | — |
| F158 #1 | ? | W | bit → bit | — |
| F158 #2 | ? | WAP | ? → ? | — |
| F159 #1 | ? | W | ? → ? | — |
| F159 #2 | eventKey | WAP | bits32 → bits32 | blocked = size(blockSet) after deduplication |
| F159 #3 | ? | WP | ? → ? | — |
| F15D #1 | fuseModeIndex | WAP | i8 → i8 | 0 &lt;= q &lt;= 3 |
| F15E #1 | eventKey | WAP | bits32 → bits32 | — |
| F15E #2 | crewKilledDelta | WAP | bits32 → bits32 | crewKilled += delta independently of event deduplication |
| F15F #1 | objectRefA | W | u16 → u16 | — |
| F15F #2 | innerStream | W | S → S | — |
| F15F #3 | objectRefB | W | u16 → u16 | — |
| F160 #1 | ? | WA | ? → ? | — |
| F162 #1 | ricochetSelector | W | bit → bit | 0: nonpenetration; 1: ricochet |
| F163 #1 | hintVisibility | W | bit → bit | — |
| F164 #1 | ? | W | bit → bit | — |
| F164 #2 | ? | WRAP | ? → ? | — |
| F164 #3 | ? | WP | ? → ? | — |
| F164 #4 | ? | WRAP | ? → ? | — |
| F164 #5 | ? | WRAP | ? → ? | — |
| F165 #1 | ? | W | bit → bit | — |
| F165 #2 | ? | WAP | ? → ? | — |
| F166 #1 | ? | W | ? → ? | — |
| F167 #1 | shipStrategyAction | W | bit → bit | — |
| F169 #1 | crewHitUpdateFlag | W | inputByte == 1 → bit | — |
| F16A #1 | cameraScalar | WAP | f32 → f32 | — |
| F16A #2 | projectionEnabled | W | bit → bit | — |
| F16A #3 | worldPoint | WAP | 3*f32 → 3*f32 | — |
| F16C #1 | isEnableAlternativeTankControl | W | bit → bit | — |
| F16D #1 | ? | WAP | ? → ? | — |
| F16E #1 | enabled | W | bit → bit | — |
| F16E #2 | sightPair | WAP | 2*f32 → 2*f32 | — |
| F170 #1 | ? | WAP | ? → ? | — |
| F172 #1 | ? | W | ? → ? | — |
| F173 #1 | dcExplosionDepth | WAP | f32 → f32 | !isnan(q) && q != previous |
| F174 #1 | ? | WAP | ? → ? | — |
| F175 #1 | trackingId | WAP | bits32 → bits32 | — |
| F175 #2 | triggerGroup | WAP | i16 → i16 | index >= 0 && inRange && mapped && seeker |
| F175 #3 | time | WAP | f32 → f32 | — |
| F176 #1 | ? | WAP | ? → ? | — |
| F177 #1 | fpvShellCameraControlEnabled | W | bit → bit | capable && q |
| F17A #1 | weaponIndex | WAP | u8 → u8 | — |
| F17A #2 | cacheKey | WAP | u8 → u8 | — |
| F17A #3 | result | WP | u8 → u8 | — |
| F17B #1 | weaponIndex | WAP | u8 → u8 | — |
| F17B #2 | addend | WAP | f32 → f32 | — |
| F17D #1 | key | WRA | u8 → u8 | — |
| F17D #2 | apply | W | bit → bit | — |
| F17D #3 | matchAndSlot | WRA | u8 → match=q>>4, slot=q&15 | apply |
| F17D #4 | timeCode | WRA | u16 → f32(u16(q)) | apply |
