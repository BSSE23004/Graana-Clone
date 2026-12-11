#!/usr/bin/env python3
"""Generate the three compliant JMeter plans for Assignment 3."""

from __future__ import annotations

import os
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent


def config_value(name: str, fallback: str) -> str:
    if os.environ.get(name):
        return os.environ[name].strip()
    env_file = ROOT / ".env"
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            key, separator, value = line.partition("=")
            if separator and key.strip() == name:
                return value.strip().strip('"\'')
    return fallback


STUDENT_ID = config_value("REGISTRATION_NUMBER", "BSSE23004")
SEARCH_KEYWORD = config_value("SEARCH_KEYWORD", "Lahore")
HOST = config_value("J_METER_HOST", "localhost")
PORT = config_value("WORDPRESS_HOST_PORT", "8080")
PRODUCT_PATH = "/product/test-bsse23004/"


def element(parent: ET.Element, tag: str, attrs: dict[str, str] | None = None, text: str | None = None) -> ET.Element:
    child = ET.SubElement(parent, tag, attrs or {})
    if text is not None:
        child.text = text
    return child


def assertion(tree: ET.Element, expected_text: str, name: str) -> None:
    node = element(tree, "ResponseAssertion", {
        "guiclass": "AssertionGui",
        "testclass": "ResponseAssertion",
        "testname": f"Check page contains {name}",
        "enabled": "true",
    })
    strings = element(node, "collectionProp", {"name": "Asserion.test_strings"})
    element(strings, "stringProp", {"name": ""}, expected_text)
    element(node, "stringProp", {"name": "Assertion.custom_message"}, "")
    element(node, "stringProp", {"name": "Assertion.test_field"}, "Assertion.response_data")
    element(node, "boolProp", {"name": "Assertion.assume_success"}, "false")
    element(node, "intProp", {"name": "Assertion.test_type"}, "2")  # contains
    element(tree, "hashTree")


def sampler(tree: ET.Element, label: str, path: str, expected_text: str) -> None:
    node = element(tree, "HTTPSamplerProxy", {
        "guiclass": "HttpTestSampleGui",
        "testclass": "HTTPSamplerProxy",
        "testname": label,
        "enabled": "true",
    })
    element(node, "stringProp", {"name": "HTTPSampler.domain"}, HOST)
    element(node, "stringProp", {"name": "HTTPSampler.port"}, PORT)
    element(node, "stringProp", {"name": "HTTPSampler.protocol"}, "http")
    element(node, "stringProp", {"name": "HTTPSampler.contentEncoding"}, "UTF-8")
    element(node, "stringProp", {"name": "HTTPSampler.path"}, path)
    element(node, "stringProp", {"name": "HTTPSampler.method"}, "GET")
    element(node, "boolProp", {"name": "HTTPSampler.follow_redirects"}, "true")
    element(node, "boolProp", {"name": "HTTPSampler.auto_redirects"}, "false")
    element(node, "boolProp", {"name": "HTTPSampler.use_keepalive"}, "true")
    element(node, "boolProp", {"name": "HTTPSampler.DO_MULTIPART_POST"}, "false")
    element(node, "stringProp", {"name": "HTTPSampler.connect_timeout"}, "10000")
    element(node, "stringProp", {"name": "HTTPSampler.response_timeout"}, "10000")
    child_tree = element(tree, "hashTree")
    assertion(child_tree, expected_text, label)


def build_plan(users: int) -> Path:
    root = ET.Element("jmeterTestPlan", version="1.2", jmeter="5.6.3", properties="5.0", language="en")
    root_tree = element(root, "hashTree")
    plan = element(root_tree, "TestPlan", {
        "guiclass": "TestPlanGui",
        "testclass": "TestPlan",
        "testname": f"Graana Assignment 3 — {users} users",
        "enabled": "true",
    })
    element(plan, "stringProp", {"name": "TestPlan.comments"}, "Local Graana WooCommerce workload; one header, one timer, three text-checked transactions.")
    element(plan, "boolProp", {"name": "TestPlan.functional_mode"}, "false")
    element(plan, "boolProp", {"name": "TestPlan.serialize_threadgroups"}, "false")
    vars_prop = element(plan, "elementProp", {"name": "TestPlan.user_defined_variables", "elementType": "Arguments", "guiclass": "ArgumentsPanel", "testclass": "Arguments", "testname": "User Defined Variables", "enabled": "true"})
    element(vars_prop, "collectionProp", {"name": "Arguments.arguments"})
    element(root_tree, "hashTree")

    thread_group = element(root_tree, "ThreadGroup", {
        "guiclass": "ThreadGroupGui",
        "testclass": "ThreadGroup",
        "testname": f"Thread Group — {users} users",
        "enabled": "true",
    })
    element(thread_group, "stringProp", {"name": "ThreadGroup.on_sample_error"}, "continue")
    loop = element(thread_group, "elementProp", {"name": "ThreadGroup.main_controller", "elementType": "LoopController", "guiclass": "LoopControlPanel", "testclass": "LoopController", "testname": "Loop Controller", "enabled": "true"})
    element(loop, "boolProp", {"name": "LoopController.continue_forever"}, "true")
    element(loop, "stringProp", {"name": "LoopController.loops"}, "-1")
    element(thread_group, "stringProp", {"name": "ThreadGroup.num_threads"}, str(users))
    element(thread_group, "stringProp", {"name": "ThreadGroup.ramp_time"}, "30")
    element(thread_group, "boolProp", {"name": "ThreadGroup.scheduler"}, "true")
    element(thread_group, "stringProp", {"name": "ThreadGroup.duration"}, "150")
    element(thread_group, "stringProp", {"name": "ThreadGroup.delay"}, "0")
    group_tree = element(root_tree, "hashTree")

    timer = element(group_tree, "ConstantTimer", {
        "guiclass": "ConstantTimerGui",
        "testclass": "ConstantTimer",
        "testname": "Constant Timer — 3000 ms between requests",
        "enabled": "true",
    })
    element(timer, "stringProp", {"name": "ConstantTimer.delay"}, "3000")
    element(group_tree, "hashTree")

    headers = element(group_tree, "HeaderManager", {
        "guiclass": "HeaderPanel",
        "testclass": "HeaderManager",
        "testname": "HTTP Header Manager — X-Student-ID",
        "enabled": "true",
    })
    header_list = element(headers, "collectionProp", {"name": "HeaderManager.headers"})
    header = element(header_list, "elementProp", {"name": "X-Student-ID", "elementType": "Header"})
    element(header, "stringProp", {"name": "Header.name"}, "X-Student-ID")
    element(header, "stringProp", {"name": "Header.value"}, STUDENT_ID)
    element(group_tree, "hashTree")

    search_path = f"/?{urlencode({'s': SEARCH_KEYWORD, 'post_type': 'product'})}"
    sampler(group_tree, "T1", "/", "Graana.com")
    sampler(group_tree, "T2", search_path, SEARCH_KEYWORD)
    sampler(group_tree, "T3", PRODUCT_PATH, "Test BSSE23004")

    path = ROOT / f"test-plan-run{users}.jmx"
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
    return path


if __name__ == "__main__":
    for user_count in (5, 10, 20):
        print(build_plan(user_count))
