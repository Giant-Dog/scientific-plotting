# scientific-plotting

我把写报告时反复用到的 Matplotlib 脚本整理成了一个 Codex Skill。这里也留了几张改到一半的图，方便以后回头看当时为什么要改。

图库用模拟数据重画了几版插图，原始数据和课题图稿未公开。

## 分组柱图

![三组柱子分开后的两幅比较图](gallery/final.png)

| 初版布局（开放轴） | 加上黑边和纹理后（柱距过窄） |
|---|---|
| ![开放坐标轴](gallery/early.png) | ![相邻黑边过近](gallery/touching.png) |

第一版看起来有点像 PPT。我想让黑白打印时也能分清三组柱子，就给柱子加了黑边和纹理。结果缩到论文里的尺寸，三根柱子的边几乎连在了一起。

最后只动了两个参数。以相邻两组的中心距为 1，组内柱子的中心距从 0.223 增到 0.247，柱宽从 0.207 减到 0.190。三张图用的是同一组数据。[改图记录](references/common/evolution.md)

## 离散状态与全段统计

![阶梯线和判决统计](gallery/states.png)

上图只画了前 80 μs，右侧的百分数也只算这段时间。下图统计完整的 6 ms。两幅图都用橙色交叉纹表示虚警，绿色斜纹表示漏检。

## 共享色标的时频示意

![共享反灰色标的模拟场](gallery/fields.png)

如果每幅图都按各自的最大值调亮度，右图的弱脉冲也会像左图一样醒目。这里三幅图共用一个灰度色标。图中的条纹由脚本直接生成，未做 FFT。

## 技术路线图与三线表

![黑白流程示例](gallery/route.png)

![三线表](gallery/table.png)

## 使用方法

上面的图和表都有对应的脚本。连续功率曲线目前只整理了[文献里的画法](references/plot-types/continuous.md)，自己的版本还没定稿。

### 作为 Codex Skill 调用

把整个目录放到 Codex 技能目录 `$CODEX_HOME/skills/scientific-plotting`（未设置时默认在 `~/.codex/skills/scientific-plotting`）。新建会话后可以直接调用，例如：

> $scientific-plotting 用我的表格画两幅并排的分组柱图，保留组内白缝，按 120 mm 通栏检查，导出 PDF 和 PNG。

> $scientific-plotting 检查这组判决序列，局部展示切换，全段计算错误率。先核对时间轴，再画图。

### 本地运行示例与检查

在仓库目录中使用 Python 3.12 和独立虚拟环境。脚本依赖本机已安装的 Times New Roman、SimSun 和 Microsoft YaHei，仓库不附带字体；新装字体后重启一下终端或 Python 进程。

~~~sh
python -m pip install -r requirements.txt
python -B scripts/gallery.py build --formats png pdf svg
python -B tests/check.py
~~~

示例数据由脚本生成，随机种子为 `731`。重复运行会覆盖 `build/` 下的同名文件。处理自己的数据时，可以另写脚本调用 `scripts/paper.py`，把结果存到其他目录。字体和系统不同，排版可能略有差异。

## 目录结构与维护方式

- [SKILL.md](SKILL.md)：Codex 技能入口，定义绘图流程和成图检查项。
- [references/common](references/common)：通用排版规范和样式演进记录；[references/plot-types](references/plot-types)：按图形拆分的细则。
- [assets/styles](assets/styles)：排版样式参数；[scripts](scripts)：绘图组件、语义配色和示例脚本。
- [gallery](gallery)：合成数据生成的样例图库；[tests](tests)：数值口径、布局和重画一致性测试。

平时遇到新图形或要改样式，先试画几版对比，把反馈和取舍记下来，我选定后再同步更新规范、公开图库和[版本记录](CHANGELOG.md)。当前版本 v0.1.0，开源许可证待定。
