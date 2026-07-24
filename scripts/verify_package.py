"""Smoke-test an installed hl7tojson package: fails loudly if data files are missing.

Run this against a freshly-built wheel installed into a clean environment,
never against the source tree directly -- the whole point is to catch the
class of bug where the *published artifact* is missing files that the repo
itself has locally.
"""
import sys

from hl7tojson import parser

SAMPLE_MESSAGE = "\r".join([
    "MSH|^~\\&|MegaReg|XYZHospC|SuperOE|XYZImgCtr|20060529090131-0500||ADT^A01^ADT_A01|01052901|P|2.5",
    "EVN||200605290901||||200605290900",
])


def main():
    result = parser.parse(SAMPLE_MESSAGE)

    if not result["segments"]:
        sys.exit("FAIL: parsed message has no segments")

    msh_fields = result["segments"][0]["fields"]
    if not any(f["description"] for f in msh_fields):
        sys.exit("FAIL: field descriptions are empty -- pickle data files are likely missing")

    print("OK:", result["info"])


if __name__ == "__main__":
    main()
