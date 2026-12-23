# qianyuan · 乾元

> 太玄数理谱 · 第三批 ｜ 元神种子 v1

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
乾元·万物资始（大哉乾元）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义

乾元取《周易·彖传》「大哉乾元，万物资始，乃统天。云行雨施，品物流形……各正性命，保合太和，乃利贞」：乾为天、为始，万物之始不是散乱自发，而是受统摄的起源所施化。道统语义上，乾元是「资始」之枢——有且仅有无源之起点（天命），万物受其雨露而始、依其命而定形，序不可越，和不可破。

## 道统语义 | 工程语义

| 道统语义 | 工程语义 |
| --- | --- |
| 大哉乾元，万物资始 | QianYuanEngine 资始引擎：品物由登记起点施化而始 |
| 乃统天 | 天命（mandate）是唯一无源起点，一切品物回溯必归于命（trace） |
| 云行雨施 | dispense 施化留痕：品物受已登记天命之雨露而始，append-only 台账 |
| 品物流形 | nature 确定性导出：同命同施者同形，施异则形异（sha256） |
| 各正性命 | 四德流水线：元→亨→利→贞 依序推进，越级妄进即驳回（StageOrderError） |
| 保合太和，乃利贞 | seal/verify 全局 sha256 封印，篡改现形（TamperError）；safe_mode 只读 |

## 快速开始

```bash
python3 qianyuan_engine.py            # 内核自演示
python3 qianyuan_cli.py --self        # self 6/6 断言自检
python3 qianyuan_cli.py               # 资始施化演示
python3 -m unittest discover -v       # 16 项测试全绿
python3 examples/demo.py              # 示例脚本
```

```python
from qianyuan_engine import QianYuanEngine

qy = QianYuanEngine()
qy.register_mandate("乾元", {"origin": True})   # 天命：唯一无源起点
qy.dispense("云", "乾元", "云行")               # 云行雨施，施化有据
qy.advance("云")                                # 元→亨→利→贞 依序
qy.seal()                                       # 保合太和
qy.verify()                                     # 篡改现形
```

## 六件套清单

| 件 | 文件 | 说明 |
| --- | --- | --- |
| 内核 | `qianyuan_engine.py` | 资始施化引擎（天命/施化/流形/四德/封印） |
| 测试 | `test_qianyuan_engine.py` | 16 项 unittest，含篡改现形与台账往返 |
| CLI | `qianyuan_cli.py` | self 6 断言自检 + demo |
| 示例 | `examples/demo.py` | 最小资始施化演示 |
| 回归 | `tests/regression.md` | R1–R3 回归记录 |
| 说明 | `README.md` | 定名语义 + 道统/工程映射 + 快速开始 |

## 保存价值与利用方案

- **保存价值**：坤元（资生谱系）回答「物从何来」，乾元（资始施化）回答「始从何出」——有且仅有一个无源起点，一切起源可回溯、形态可复算、次序不可越、整体不可私改。这套「唯一原点＋确定性导出＋阶段门禁＋封印验签」结构，是体系内一切「起源审计」类需求的可复用内核。
- **利用方案**：①凡需「谁发起、依何据、走到哪一步」的流程审计（审批链、发布流水线、任务派发），可将天命/雨露/四德直接映射为发起方/依据/阶段门；②nature 的确定性导出可用于配置漂移检测——同命同施必同形，形异即漂移；③seal/verify 家族与坤元、九枢同款，可并入统一封印家族做跨仓完整性核验。

## Usage

本仓已由占位长成为可执行算子仓：安装无需依赖（Python >= 3.7 标准库），按「快速开始」直接运行即可。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is qianyuan?**
qianyuan · 乾元 (qianyuan) — 乾元·万物资始（大哉乾元）. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 qianyuan_engine.py            # 内核自演示
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
