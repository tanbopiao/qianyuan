#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""乾元引擎测试：天命登记 / 施化有据 / 品物流形 / 四德流水线 / 保合太和。"""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from qianyuan_engine import (DuplicateMandateError, QianYuanEngine,
                             StageOrderError, TamperError, UnbornError)


class TestQianYuan(unittest.TestCase):
    def test_a1_mandate_registered(self):
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        self.assertIn("乾元", qy.mandates())

    def test_a2_duplicate_mandate_rejected(self):
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        with self.assertRaises(DuplicateMandateError):
            qy.register_mandate("乾元", {"again": True})

    def test_a3_dispense_unborn_rejected(self):
        qy = QianYuanEngine()
        with self.assertRaises(UnbornError):
            qy.dispense("妄品", "无命", "无据")

    def test_a4_dispense_records_rain(self):
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        self.assertEqual(len(qy.rains()), 1)
        self.assertEqual(qy.rains()[0]["item"], "云")

    def test_a5_nature_deterministic_same_provision(self):
        """品物流形：同命同施者同形。"""
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云一", "乾元", "云行")
        qy.dispense("云二", "乾元", "云行")
        self.assertEqual(qy.nature_of("云一"), qy.nature_of("云二"))

    def test_a6_nature_differs_across_provision(self):
        """施异则形异：雨露不同，品物之性必不同。"""
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        qy.dispense("雨", "乾元", "雨施")
        self.assertNotEqual(qy.nature_of("云"), qy.nature_of("雨"))

    def test_a7_stage_starts_at_yuan(self):
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        self.assertEqual(qy.stage_of("云"), "元")

    def test_a8_stage_order_full_pipeline(self):
        """四德流水线：元→亨→利→贞 依序而至。"""
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        self.assertEqual([qy.advance("云") for _ in range(3)],
                         ["亨", "利", "贞"])
        self.assertEqual(qy.stage_of("云"), "贞")

    def test_a9_stage_skip_beyond_zhen_rejected(self):
        """贞固已终：贞后不得再进。"""
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        for _ in range(3):
            qy.advance("云")
        with self.assertRaises(StageOrderError):
            qy.advance("云")

    def test_a10_trace_returns_mandate(self):
        """乃统天：品物回溯必归于其天命。"""
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        self.assertEqual(qy.trace("云"), ["乾元", "云"])

    def test_a11_seal_then_dispense_tamper_visible(self):
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.seal()
        with self.assertRaises(TamperError):
            qy.dispense("封后品", "乾元", "封后施")

    def test_a12_seal_verify_ok(self):
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        qy.seal()
        self.assertTrue(qy.verify()["ok"])

    def test_a13_tamper_detected(self):
        """篡改现形：封印后私改品物，验签必破。"""
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.dispense("云", "乾元", "云行")
        qy.seal()
        qy._items["云"]["provision"] = "私改"
        self.assertFalse(qy.verify()["ok"])

    def test_a14_ledger_roundtrip(self):
        """台账落盘：重启后命/物/性/阶全量可复。"""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "ledger.json")
            qy = QianYuanEngine(path)
            qy.register_mandate("乾元", {"origin": True})
            qy.dispense("云", "乾元", "云行")
            qy.advance("云")
            qy.seal()
            qy2 = QianYuanEngine(path)
            self.assertEqual(qy2.mandates(), ["乾元"])
            self.assertEqual(qy2.nature_of("云"), qy.nature_of("云"))
            self.assertEqual(qy2.stage_of("云"), "亨")
            self.assertTrue(qy2.verify()["ok"])

    def test_a15_safe_mode_blocks_write(self):
        qy = QianYuanEngine()
        qy.register_mandate("乾元", {"origin": True})
        qy.safe_mode(True)
        self.assertTrue(qy.is_safe())
        with self.assertRaises(Exception):
            qy.register_mandate("复命", {"x": 1})

    def test_a16_unknown_item_reads_rejected(self):
        qy = QianYuanEngine()
        with self.assertRaises(UnbornError):
            qy.nature_of("无物")


if __name__ == "__main__":
    unittest.main()
