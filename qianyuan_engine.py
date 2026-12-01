#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾元 · QianYuan Engine V1.0
「大哉乾元，万物资始」的可执行化：资始施化引擎（四德流水线内核）。

定位（诚实声明，不装）：
  - 本模块把"乾元·万物资始"落为资始施化引擎：
    天命（mandate）是唯一无源起点，统摄一切施化（乃统天）；
    品物（item）不能自生，只能受已登记天命的雨露而始（云行雨施，施化有据）；
    每一品的性（nature）由天命与雨露确定性导出，同施同命者同形（品物流形，形随命定）；
    每品走 元→亨→利→贞 四德流水线，越级妄进即驳回（各正性命，贞固乃终）；
    全局保合太和指纹 sha256 封印，篡改现形（保合太和，乃利贞）。
  - 乾元的神话叙事是文化表达；本模块实现的是施化起源与阶段治理结构，
    不声称苍天本身可被代码执行。守理不执象，明道以化形。

依赖：Python >= 3.7 标准库，零第三方依赖
运行： python3 qianyuan_engine.py
"""

import hashlib
import json
import os

__version__ = "1.0"


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


class QianYuanError(Exception):
    """资始施化违规基类。"""


class DuplicateMandateError(QianYuanError):
    """天命重名：天命是唯一起点，重名即统摄歧义。"""


class UnbornError(QianYuanError):
    """施化无据：品物受未登记天命之雨露，妄始。"""


class StageOrderError(QianYuanError):
    """越级妄进：四德流水线必须 元→亨→利→贞 依序推进。"""


class TamperError(QianYuanError):
    """篡改现形：封印后天命或品物被私改。"""


STAGES = ("元", "亨", "利", "贞")


class QianYuanEngine:
    """资始施化引擎：天命登记 → 云行雨施 → 品物流形 → 四德流水线 → 保合太和。"""

    def __init__(self, ledger_path: str = None):
        self._mandates = {}   # name -> payload（天命：无源起点，乃统天）
        self._items = {}      # name -> {"mandate": str, "provision": str,
                              #              "nature": str, "stage": int}
        self._rains = []      # 施化留痕 append-only（云行雨施）
        self._seal = None     # 保合太和指纹
        self._safe = False    # safe_mode 只读
        self._ledger_path = ledger_path
        if ledger_path and os.path.exists(ledger_path):
            with open(ledger_path, "r", encoding="utf-8") as f:
                state = json.load(f)
            self._mandates = state.get("mandates", {})
            self._items = state.get("items", {})
            self._rains = state.get("rains", [])
            self._seal = state.get("seal")
            self._safe = state.get("safe", False)

    def _flush(self):
        """台账落盘：命/物/留痕/封印/安全位全量持久化。"""
        if not self._ledger_path:
            return
        state = {"mandates": self._mandates, "items": self._items,
                 "rains": self._rains, "seal": self._seal, "safe": self._safe}
        with open(self._ledger_path, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1)

    def _check_mutable(self):
        if self._seal is not None:
            raise TamperError("封印之后不得施化（保合太和，静而后安）")
        if self._safe:
            raise QianYuanError("safe_mode 只读，禁止变更")

    # ---------- 天命登记（万物资始之枢） ----------
    def register_mandate(self, name: str, payload) -> str:
        """登记天命：唯一无源起点，统摄其后一切施化。"""
        self._check_mutable()
        if name in self._mandates:
            raise DuplicateMandateError("天命重名：%s 已统天" % name)
        self._mandates[name] = payload
        self._flush()
        return _sha(_canon({"mandate": name, "payload": payload}))

    # ---------- 云行雨施（施化有据） ----------
    def dispense(self, item: str, mandate: str, provision: str) -> dict:
        """雨露施于一品：品物受已登记天命之施而始，性由命与雨露定。"""
        self._check_mutable()
        if mandate not in self._mandates:
            raise UnbornError("施化无据：%s 未受天命，品物妄始" % mandate)
        nature = _sha(_canon({"mandate": mandate, "provision": provision}))
        self._items[item] = {"mandate": mandate, "provision": provision,
                             "nature": nature, "stage": 0}
        self._rains.append({"item": item, "mandate": mandate,
                            "provision": provision, "nature": nature})
        self._flush()
        return {"item": item, "nature": nature, "stage": STAGES[0]}

    # ---------- 品物流形（形随命定） ----------
    def nature_of(self, item: str) -> str:
        if item not in self._items:
            raise UnbornError("品物未始：%s" % item)
        return self._items[item]["nature"]

    # ---------- 四德流水线（各正性命） ----------
    def advance(self, item: str) -> str:
        """四德推进：元→亨→利→贞，依序而至，越级妄进驳回；贞固乃终。"""
        self._check_mutable()
        if item not in self._items:
            raise UnbornError("品物未始：%s" % item)
        stage = self._items[item]["stage"]
        if stage >= len(STAGES) - 1:
            raise StageOrderError("贞固已终：%s 不得再进" % item)
        self._items[item]["stage"] += 1
        self._flush()
        return STAGES[self._items[item]["stage"]]

    def stage_of(self, item: str) -> str:
        if item not in self._items:
            raise UnbornError("品物未始：%s" % item)
        return STAGES[self._items[item]["stage"]]

    # ---------- 乃统天（起源回溯） ----------
    def trace(self, item: str) -> list:
        """统天回溯：品物必归于其天命，无命之品即妄始。"""
        if item not in self._items:
            raise UnbornError("品物未始：%s" % item)
        return [self._items[item]["mandate"], item]

    # ---------- 保合太和（封印验签） ----------
    def _fingerprint(self) -> str:
        return _sha(_canon({"mandates": self._mandates, "items": self._items,
                            "rains": self._rains}))

    def seal(self) -> str:
        """保合太和：全局指纹封印，封后任何私改皆现形。"""
        if self._safe:
            raise QianYuanError("safe_mode 只读，禁止封印")
        self._seal = self._fingerprint()
        self._flush()
        return self._seal

    def verify(self) -> dict:
        """验签：重算指纹与封印比对，篡改现形。"""
        if self._seal is None:
            return {"ok": False, "reason": "未封印"}
        ok = self._fingerprint() == self._seal
        return {"ok": ok, "reason": None if ok else "太和已破，篡改现形"}

    # ---------- safe_mode ----------
    def safe_mode(self, on: bool) -> bool:
        self._safe = bool(on)
        self._flush()
        return self._safe

    def is_safe(self) -> bool:
        return self._safe

    # ---------- 只读视图 ----------
    def mandates(self) -> list:
        return list(self._mandates)

    def items(self) -> list:
        return list(self._items)

    def rains(self) -> list:
        return list(self._rains)


if __name__ == "__main__":
    qy = QianYuanEngine()
    qy.register_mandate("乾元", {"origin": True})
    qy.dispense("云", "乾元", "云行")
    qy.dispense("雨", "乾元", "雨施")
    print("品物流形：", qy.nature_of("云")[:16], qy.nature_of("雨")[:16])
    for _ in range(3):
        qy.advance("云")
    print("四德流水线（云）：", qy.stage_of("云"))
    print("封印：", qy.seal()[:16], "…")
    print("验签：", qy.verify())
