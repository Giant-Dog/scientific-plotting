# scientific-plotting

我用这个仓库记录自己如何把实验数据画成可以放进论文、也经得起复查的图。每次保留一个设计决定和它的理由。

## 两根黑边之间，要留多少白？

![三组柱子分开后的两幅比较图](gallery/final.png)

| 开始时 | 加入纹理之后 |
|---|---|
| ![开放坐标轴](gallery/early.png) | ![相邻黑边过近](gallery/touching.png) |

加上黑描边后，柱子反倒挤在了一起。以组距为 1，中心距从 0.223 调到 0.247，宽度从 0.207 减到 0.190。同一组数值，在纸上多出了一条能看清的白缝。[查看迭代记录](references/common/evolution.md)

**本页全为合成数据、示意图和版式复刻。** 不包含真实采集、原论文插图、未发表实验结果或项目架构。图片的数值不能作为研究结论。

## 把局部和全局放在一起

![阶梯线和判决统计](gallery/states.png)

上图只看前 80 μs，下图统计完整 6 ms。错误的颜色和纹理上下对应，读者可以从一处短脉冲追到整段统计。两处占比的时间分母不同。

## 同一个色标，三种模拟场

![共享反灰色标的模拟场](gallery/fields.png)

相同明度对应相同相对值。三幅图是直接构造的示意场，并非从接收机采集或由 FFT 计算。

## 看流程与查数值

![黑白流程示例](gallery/route.png)

![三线表](gallery/table.png)

技术路线用虚框组织阶段，用实框标动作。数表只留下分隔表头与数据的必要线条。

## 使用

已有个人案例依据的类型包括离散状态、统计比较、黑白路线、时频对照，以及复合布局与三线表。连续时序暂列[文献参照](references/plot-types/continuous.md)。其他场图和全新类型先试画，确认后再纳入。

把本目录整体放到 Codex 个人技能目录 `$CODEX_HOME/skills/scientific-plotting`，未设置时用 `~/.codex/skills/scientific-plotting`。新会话中可直接说：

> $scientific-plotting 用我的表格画两幅并排的分组柱图，保留组内白缝，按 120 mm 通栏检查，导出 PDF 和 PNG。

> $scientific-plotting 检查这组判决序列，局部展示切换，全段计算错误率。先核对时间轴，再画图。

在技能目录中使用 Python 3.12 和独立环境。示例依赖本机 Times New Roman、SimSun 和 Microsoft YaHei，不附带字体。建议在安装字体后重新启动绘图进程。

~~~sh
python -m pip install -r requirements.txt
python -B scripts/gallery.py build --formats png pdf svg
python -B tests/check.py
~~~

示例生成器只用固定种子 731 和脚本中的构造值。个人数据应另写任务脚本调用组件，保持与图库隔离。输出目录使用新路径，同名示例会被更新。位图细节可能随字体和平台变化。

## 文件与成长记录

- [SKILL.md](SKILL.md) 分派任务和检查成图。
- [references/common](references/common) 保存通用要求与演进理由，[references/plot-types](references/plot-types) 按类型加载。
- [assets/styles](assets/styles) 存放排版参数，[scripts](scripts) 放组件、语义色和可执行示例。
- [gallery](gallery) 只放模拟图，[tests](tests) 检查数值、布局和重画一致性。

新任务先尝试多版，再记录反馈和取舍。本人确认后更新规范、公开图库和[版本记录](CHANGELOG.md)。当前版本 v0.1.0，开源许可证待定。
