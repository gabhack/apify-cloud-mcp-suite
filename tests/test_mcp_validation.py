#!/usr/bin/env python3
"""Unit tests for structured MCP error handling on malformed numeric/type inputs across all 3 MCP servers."""

import importlib.util
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_server(subdir: str):
    path = ROOT / subdir / "src" / "server.py"
    spec = importlib.util.spec_from_file_location(f"mcp_{subdir.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _call_rpc(mod, tool: str, args: dict):
    resp = mod.handle_mcp_rpc({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool, "arguments": args},
    })
    assert resp is not None and "result" in resp, f"Expected JSON-RPC result, got: {resp}"
    payload = json.loads(resp["result"]["content"][0]["text"])
    return resp["result"]["isError"], payload


class TestMcpMalformedInputValidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.finops = _load_server("cloud-finops-cost-estimator-mcp")
        cls.certs = _load_server("cloud-cert-intelligence-mcp")
        cls.seo = _load_server("indie-publishing-seo-audit-mcp")

    def test_finops_serverless_rejects_malformed_types_and_bounds(self):
        bad_cases = [
            {"monthly_requests": "bad"},
            {"monthly_requests": None},
            {"monthly_requests": True},
            {"monthly_requests": 0},
            {"monthly_requests": -100},
            {"monthly_requests": 100000, "avg_duration_ms": "nope"},
            {"monthly_requests": 100000, "memory_mb": None},
            {"monthly_requests": 100000, "storage_gb": "NaN"},
            {"monthly_requests": 100000, "storage_gb": float("inf")},
            {"monthly_requests": 100000, "storage_gb": -5},
        ]
        for case in bad_cases:
            with self.subTest(case=case):
                is_err, payload = _call_rpc(self.finops, "estimate_serverless_workload", case)
                self.assertTrue(is_err)
                self.assertFalse(payload["ok"])
                self.assertNotIn("charge", payload)

    def test_finops_llm_rejects_malformed_types_and_bounds(self):
        bad_cases = [
            {"monthly_calls": "bad", "avg_input_tokens": 500, "avg_output_tokens": 200},
            {"monthly_calls": 1000, "avg_input_tokens": None, "avg_output_tokens": 200},
            {"monthly_calls": 1000, "avg_input_tokens": 500, "avg_output_tokens": False},
            {"monthly_calls": 0, "avg_input_tokens": 500, "avg_output_tokens": 200},
            {"monthly_calls": -5, "avg_input_tokens": 500, "avg_output_tokens": 200},
        ]
        for case in bad_cases:
            with self.subTest(case=case):
                is_err, payload = _call_rpc(self.finops, "estimate_llm_monthly_cost", case)
                self.assertTrue(is_err)
                self.assertFalse(payload["ok"])
                self.assertNotIn("charge", payload)

    def test_finops_happy_paths(self):
        is_err, payload = _call_rpc(self.finops, "estimate_serverless_workload", {"monthly_requests": 2000000, "avg_duration_ms": 150, "memory_mb": 512, "storage_gb": 25})
        self.assertFalse(is_err)
        self.assertTrue(payload["ok"])
        is_err2, payload2 = _call_rpc(self.finops, "estimate_llm_monthly_cost", {"monthly_calls": 50000, "avg_input_tokens": 1200, "avg_output_tokens": 300})
        self.assertFalse(is_err2)
        self.assertTrue(payload2["ok"])

    def test_certs_rejects_malformed_types_and_bounds(self):
        for bad_limit in ["bad", None, True, 0, -2]:
            with self.subTest(limit=bad_limit):
                is_err, payload = _call_rpc(self.certs, "search_sample_scenarios", {"exam": "aws-aif-c01", "limit": bad_limit})
                self.assertTrue(is_err)
                self.assertFalse(payload["ok"])
        for case in [
            {"exam": "aws-aif-c01", "current_score_pct": "bad", "days_until_exam": 14, "study_hours_per_week": 8},
            {"exam": "aws-aif-c01", "current_score_pct": True, "days_until_exam": 14, "study_hours_per_week": 8},
            {"exam": "aws-aif-c01", "current_score_pct": "NaN", "days_until_exam": 14, "study_hours_per_week": 8},
            {"exam": "aws-aif-c01", "current_score_pct": 70, "days_until_exam": None, "study_hours_per_week": 8},
        ]:
            with self.subTest(case=case):
                is_err, payload = _call_rpc(self.certs, "calculate_pass_readiness", case)
                self.assertTrue(is_err)
                self.assertFalse(payload["ok"])

    def test_seo_gumroad_rejects_malformed_prices(self):
        base = {"title": "CloudCert Lab Pro 4,220 Exam Scenarios", "description": "- Bullet 1\n- Bullet 2\n- Bullet 3\nInstant one-time download"}
        for bad in [
            {"price_usd": "bad"},
            {"price_usd": None},
            {"price_usd": True},
            {"price_usd": "NaN"},
            {"price_usd": -1},
            {"price_usd": 3.99, "anchor_price_usd": "bad"},
            {"price_usd": 3.99, "anchor_price_usd": float("inf")},
        ]:
            case = {**base, **bad}
            with self.subTest(case=bad):
                is_err, payload = _call_rpc(self.seo, "audit_gumroad_cro_listing", case)
                self.assertTrue(is_err)
                self.assertFalse(payload["ok"])
                self.assertNotIn("charge", payload)

    def test_seo_gumroad_happy_path(self):
        is_err, payload = _call_rpc(
            self.seo,
            "audit_gumroad_cro_listing",
            {
                "title": "CloudCert Lab Pro — 4,220 Multi-Cloud Scenarios",
                "description": "- 16 certs\n- 4,220 Qs\n- PDF Cheat Sheets\nInstant lifetime download, one-time payment.",
                "price_usd": 3.99,
                "anchor_price_usd": 49,
                "has_free_sample": True,
            },
        )
        self.assertFalse(is_err)
        self.assertTrue(payload["ok"])


if __name__ == "__main__":
    unittest.main()
