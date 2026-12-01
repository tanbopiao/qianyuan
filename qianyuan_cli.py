#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""乾元 CLI：self 六断言自检 + demo 资始施化演示。"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from qianyuan_engine import (DuplicateMandateError, QianYuanEngine,
                             StageOrderError, TamperError, UnbornError)


def self_check():
    """六断言：登记契约/施化无据/品物流形/越级妄进/封印现形/验签。"""
    qy = QianYuanEngine()
    qy.register_mandate("乾元", {"origin": True})
    assert "乾元" in qy.mandates(), "A1 天命登记失败"
    try:
        qy.dispense("妄品", "无命", "无据")
        raise AssertionError("A2 施化无据未拒")
    except UnbornError:
        pass
    qy.dispense("云", "乾元", "云行")
    qy.dispense("云二", "乾元", "云行")
    assert qy.nature_of("云") == qy.nature_of("云二"), "A3 品物流形失准"
    for _ in range(3):
        qy.advance("云")
    try:
        qy.advance("云")
        raise AssertionError("A4 贞后再进未拒")
    except StageOrderError:
        pass
    qy.seal()
    try:
        qy.dispense("封后品", "乾元", "封后施")
        raise AssertionError("A5 封印后施化未现形")
    except TamperError:
        pass
    assert qy.verify()["ok"] is True, "A6 验签失败"
    print("self 6/6 断言通过")


def demo():
    qy = QianYuanEngine()
    qy.register_mandate("乾元", {"origin": True, "note": "大哉乾元，万物资始"})
    qy.dispense("云", "乾元", "云行")
    qy.dispense("雨", "乾元", "雨施")
    qy.dispense("品物", "乾元", "流形")
    print("品物流形：", json.dumps(
        {i: qy.nature_of(i)[:16] for i in qy.items()}, ensure_ascii=False))
    for _ in range(3):
        qy.advance("品物")
    print("四德流水线（品物）：元→亨→利→贞 ⇒", qy.stage_of("品物"))
    print("统天回溯（雨）：", " ← ".join(qy.trace("雨")))
    print("封印：", qy.seal()[:16], "…")
    print("验签：", qy.verify())
    qy._items["雨"]["provision"] = "私改"
    print("篡改核验（太和已破）：", qy.verify())


if __name__ == "__main__":
    if "--self" in sys.argv:
        self_check()
    else:
        demo()
