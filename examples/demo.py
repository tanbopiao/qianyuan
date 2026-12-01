#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""乾元引擎示例：资始施化最小演示。"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                ".."))

from qianyuan_engine import QianYuanEngine


def main():
    qy = QianYuanEngine()
    qy.register_mandate("乾元", {"origin": True, "note": "万物资始，乃统天"})
    qy.dispense("云", "乾元", "云行")
    qy.dispense("雨", "乾元", "雨施")
    print("品物流形（云）：", qy.nature_of("云")[:16], "…")
    print("四德流水线：", end=" ")
    stages = [qy.stage_of("云")]
    for _ in range(3):
        stages.append(qy.advance("云"))
    print("→".join(stages))
    print("保合太和：", qy.seal()[:16], "…")
    print("验签：", qy.verify())


if __name__ == "__main__":
    main()
