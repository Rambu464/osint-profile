"""
Deterministic 18-digit Indonesian NIP (ASN / PNS) Parser.

Adapted under the MIT License from `aditzeb/osint-toolkit` (`indo_osint/registry_dorks.py`).
Use ONLY on publicly published NIPs (e.g., official government decrees, university/PDDikti/SINTA
profiles, or public agency directories). Do NOT use for non-public/private PII harvesting.

Format: YYYYMMDD (Birthdate) + YYYYMM (CPNS Appointment/TMT) + G (1=Male, 2=Female) + XXX (Seq)

Usage:
    .\.venv\Scripts\python.exe .agents\skills\spokesperson-profiler\scripts\parse_nip_asn.py 199008172019031005
"""

from __future__ import annotations

import datetime
import json
import sys
from typing import Any


def parse_nip_asn(raw_nip: str) -> dict[str, Any]:
    """Decode an 18-digit Indonesian NIP (Nomor Induk Pegawai - PNS / ASN)."""
    digits = "".join(ch for ch in raw_nip.strip() if ch.isdigit())
    res: dict[str, Any] = {
        "input": raw_nip,
        "cleaned_nip": digits,
        "valid": False,
        "errors": [],
    }

    if len(digits) != 18:
        res["errors"].append(f"NIP ASN/PNS must be 18 digits (got {len(digits)} digits).")
        return res

    b_year = int(digits[0:4])
    b_month = int(digits[4:6])
    b_day = int(digits[6:8])

    tmt_year = int(digits[8:12])
    tmt_month = int(digits[12:14])

    gender_code = digits[14]
    seq = digits[15:18]

    today = datetime.date.today()

    try:
        b_date = datetime.date(b_year, b_month, b_day)
        age = today.year - b_date.year - ((today.month, today.day) < (b_date.month, b_date.day))
        res["birthdate"] = b_date.strftime("%Y-%m-%d")
        res["age_years"] = age
        res["retirement_year_est_58"] = b_year + 58
        res["retirement_year_est_60_65_functional"] = f"{b_year + 60}-{b_year + 65}"
    except ValueError as exc:
        res["errors"].append(f"Invalid birth date in NIP ({b_day:02d}-{b_month:02d}-{b_year}): {exc}")

    if not (1950 <= tmt_year <= today.year + 1 and 1 <= tmt_month <= 12):
        res["errors"].append(f"Invalid CPNS appointment year/month ({tmt_year}-{tmt_month:02d}).")
    else:
        years_service = today.year - tmt_year
        res["cpns_appointment"] = f"{tmt_year}-{tmt_month:02d}"
        res["years_of_service_approx"] = years_service
        if "birthdate" in res:
            res["age_at_appointment_approx"] = tmt_year - b_year

    if gender_code == "1":
        res["gender"] = "Laki-laki"
    elif gender_code == "2":
        res["gender"] = "Perempuan"
    else:
        res["gender"] = f"Unknown ({gender_code})"
        res["errors"].append(f"Invalid gender digit '{gender_code}' (must be 1 or 2).")

    res["sequence"] = seq
    res["valid"] = len(res["errors"]) == 0
    return res


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python parse_nip_asn.py <18-digit-nip>", file=sys.stderr)
        return 2
    result = parse_nip_asn(" ".join(sys.argv[1:]))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
