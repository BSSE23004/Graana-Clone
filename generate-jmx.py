#!/usr/bin/env python3
"""Generate JMeter test plans for Graana Real Estate assignment - JMeter 5.6.3 format (matching commit 393f1ce fixed format)."""
import xml.etree.ElementTree as ET
import xml.dom.minidom as md

def build_jmx(num_users):
    # Match fixed JMX format exactly:
    # - XML declaration with encoding=UTF-8
    # - Root attributes: version, jmeter, properties, language
    # - Test Plan name without "Run 1:" prefix
    # - Thread Group scheduler=false
    # - Constant Timer at top level (sibling to Thread Group, not nested)
    # - HTTP Header Manager has HeaderManager.append (both top-level and per-sampler)
    # - Sampler names: "T1 Homepage" not "HTTP Request - T1 Homepage"
    # - HTTPSamplerXML.filepath=false inside sampler hashTree
    # - Response Assertion with match_all=true, only fieldname/pattern (no name/tests/reset)
    # - HTTP Header Manager nested inside sampler's hashTree AFTER Response Assertion
    # - HTTPsampler.protocol as stringProp placed FIRST in sampler hashTree

    root = ET.Element("jmeterTestPlan", version="1.2", jmeter="5.6.3", properties="5.0", language="EN")
    inner_ht = ET.SubElement(root, "hashTree")  # Single top-level hashTree

    # ---- Test Plan ----
    tp = ET.SubElement(inner_ht, "elementProp", name="Test Plan")
    tp_ht = ET.SubElement(tp, "hashTree")
    # Note: Test Plan name is "Graana Real Estate - N Users" without "Run 1:" prefix
    ET.SubElement(tp_ht, "stringProp", name="TestPlan.name", value=f"Graana Real Estate - {num_users} Users")
    ET.SubElement(tp_ht, "boolProp", name="TestPlan.functional_mode", value="false")
    ET.SubElement(tp_ht, "boolProp", name="TestPlan.serialize_threadgroups", value="false")

    # ---- Thread Group ----
    tg = ET.SubElement(inner_ht, "elementProp", name="Thread Group")
    tg_ht = ET.SubElement(tg, "hashTree")
    # Note: scheduler=false to match fixed format
    ET.SubElement(tg_ht, "stringProp", name="ThreadGroup.num_threads", value=str(num_users))
    ET.SubElement(tg_ht, "stringProp", name="ThreadGroup.ramp_time", value="30")
    ET.SubElement(tg_ht, "stringProp", name="ThreadGroup.duration", value="150")
    ET.SubElement(tg_ht, "stringProp", name="ThreadGroup.loop_count", value="-1")
    ET.SubElement(tg_ht, "boolProp", name="ThreadGroup.scheduler", value="false")
    ET.SubElement(tg_ht, "stringProp", name="ThreadGroup.on_sample_error", value="continue")
    ET.SubElement(tg_ht, "stringProp", name="ThreadGroup.delay", value="0")

    # Constant Timer - at top level, sibling to Thread Group (not nested inside it)
    ct = ET.SubElement(inner_ht, "elementProp", name="Constant Timer")
    ct_ht = ET.SubElement(ct, "hashTree")
    ET.SubElement(ct_ht, "stringProp", name="ConstantTimer.name", value="Constant Timer")
    ET.SubElement(ct_ht, "stringProp", name="ConstantTimer.delay", value="3000")

    # ---- HTTP Header Manager (top level) ----
    hm = ET.SubElement(inner_ht, "elementProp", name="HTTP Header Manager")
    hm_ht = ET.SubElement(hm, "hashTree")
    ET.SubElement(hm_ht, "stringProp", name="HTTPHeaderManager.Header List", value="X-Student-ID=STUDENT12345")
    ET.SubElement(hm_ht, "boolProp", name="HTTPHeaderManager.HeaderManager.append", value="true")

    # ---- HTTP Requests: T1, T2, T3 ----
    REQUESTS = [
        {"name": "T1 Homepage",    "path": "/",            "proto": "http"},
        {"name": "T2 Search",      "path": "/product?s=Lahore", "proto": "http"},
        {"name": "T3 Product Details", "path": "/product/33", "proto": "http"},
    ]

    for req in REQUESTS:
        # HTTPSampler with stringProp protocol (KEY FIX - not enumProp)
        hs = ET.SubElement(inner_ht, "elementProp", name=req["name"])
        hs_ht = ET.SubElement(hs, "hashTree")
        # ORDERING: protocol stringProp FIRST, per fixed format (NO HTTPsampler.name)
        ET.SubElement(hs_ht, "stringProp", name="HTTPsampler.protocol", value=req["proto"])
        ET.SubElement(hs_ht, "stringProp", name="HTTPsampler.method", value="GET")
        ET.SubElement(hs_ht, "stringProp", name="HTTPsampler.path", value=req["path"])
        ET.SubElement(hs_ht, "stringProp", name="HTTPsampler.domain", value="localhost")
        ET.SubElement(hs_ht, "stringProp", name="HTTPsampler.port", value="8080")
        ET.SubElement(hs_ht, "stringProp", name="HTTPsampler.contentEncoding", value="UTF-8")
        ET.SubElement(hs_ht, "stringProp", name="HTTPsampler.responseTimeout", value="60000")
        ET.SubElement(hs_ht, "boolProp", name="HTTPsampler.follow_redirects", value="true")
        # Critical: HTTPSamplerXML.filepath = false (boolProp) - after follow_redirects per fixed format
        ET.SubElement(hs_ht, "boolProp", name="HTTPSamplerXML.filepath", value="false")

        # Response Assertion inside sampler's hashTree
        # Fixed format ONLY has: fieldname, pattern, match_all - NO name, tests, reset
        ra = ET.SubElement(hs_ht, "elementProp", name="Response Assertion")
        ra_ht = ET.SubElement(ra, "hashTree")
        ET.SubElement(ra_ht, "stringProp", name="ResponseAssertion.fieldname", value="status")
        ET.SubElement(ra_ht, "stringProp", name="ResponseAssertion.pattern", value="200")
        ET.SubElement(ra_ht, "boolProp", name="ResponseAssertion.match_all", value="true")

        # HTTP Header Manager inside sampler's hashTree (nested after RA)
        ihm = ET.SubElement(hs_ht, "elementProp", name="HTTP Header Manager")
        ihm_ht = ET.SubElement(ihm, "hashTree")
        ET.SubElement(ihm_ht, "stringProp", name="HTTPHeaderManager.Header List", value="X-Student-ID=STUDENT12345")
        ET.SubElement(ihm_ht, "boolProp", name="HTTPHeaderManager.HeaderManager.append", value="true")

    # Write out with proper XML declaration
    # ET.tostring produces <?xml version="1.0" ?> - we need to replace with our own declaration
    tree = ET.ElementTree(root)
    raw = ET.tostring(root, encoding="unicode")
    reparsed = md.parseString(raw)
    out = f"/home/ibrahim/Git/Graana-Clone/test-plan-run{num_users}.jmx"
    with open(out, "w", encoding="utf-8") as f:
        # Write XML declaration manually with encoding
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        # Reparsed.toprettyxml adds its own declaration; strip it by finding the first newline
        pretty = reparsed.toprettyxml(indent="  ")
        # Skip the automatic xml declaration line that minidom adds
        first_nl = pretty.find("\n")
        if first_nl >= 0:
            f.write(pretty[first_nl + 1:])
        else:
            f.write(pretty)
    print(f"Generated {out}")
    return out


def generate_all():
    for users in [5, 10, 20]:
        build_jmx(users)
    print("JMX generation complete!")


if __name__ == "__main__":
    generate_all()