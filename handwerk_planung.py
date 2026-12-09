"""Zero-dependency planning utilities for German crafts, public tenders, CNC workshops, and property management."""
from __future__ import annotations

import math
from datetime import date, timedelta
from typing import Any

# EU public procurement thresholds valid from 2026-01-01 (EUR net)
EU_THRESHOLDS_2026_2027: dict[tuple[str, str], int] = {
    ("klassisch_bund", "bau"): 5_404_000,
    ("klassisch_bund", "lieferung_dienstleistung"): 140_000,
    ("klassisch_uebrige", "bau"): 5_404_000,
    ("klassisch_uebrige", "lieferung_dienstleistung"): 216_000,
    ("sektoren", "bau"): 5_404_000,
    ("sektoren", "lieferung_dienstleistung"): 432_000,
    ("konzession", "konzession"): 5_404_000,
    ("klassisch_uebrige", "sozial_besonders"): 750_000,
    ("sektoren", "sozial_besonders"): 1_000_000,
}


def check_eu_threshold(sector: str, contract_type: str, net_value_eur: float) -> dict[str, Any]:
    key = (sector, contract_type)
    if key not in EU_THRESHOLDS_2026_2027:
        raise ValueError(f"Unknown sector/contract_type combination: {key}")
    threshold = EU_THRESHOLDS_2026_2027[key]
    eu_wide = net_value_eur >= threshold
    return {
        "eu_wide_tender_required": eu_wide,
        "regime": "EU-weit (GWB/VgV/SektVO)" if eu_wide else "National (UVgO/VOB/A)",
        "threshold_eur_net": threshold,
        "net_value_eur": net_value_eur,
        "valid_period": "2026-2027",
    }


def _add_workdays(start: date, workdays: int) -> date:
    cur = start
    added = 0
    while added < workdays:
        cur += timedelta(days=1)
        if cur.weekday() < 5:  # Mon..Fri
            added += 1
    return cur


def estimate_cnc_delivery(
    *,
    start_date: date,
    setup_min: float,
    cycle_min: float,
    qty: int,
    daily_capacity_min: float = 420.0,
    existing_backlog_min: float = 0.0,
) -> dict[str, Any]:
    if qty <= 0 or daily_capacity_min <= 0 or setup_min < 0 or cycle_min < 0 or existing_backlog_min < 0:
        raise ValueError("Invalid workshop capacity parameters")
    job_min = setup_min + cycle_min * qty
    total_min = existing_backlog_min + job_min
    days_needed = math.ceil(total_min / daily_capacity_min)
    earliest = _add_workdays(start_date, days_needed)
    return {
        "job_minutes": round(job_min, 1),
        "total_queue_minutes": round(total_min, 1),
        "workdays_needed": days_needed,
        "earliest_delivery": earliest.isoformat(),
    }


def plan_farrier_schedule(last_date: date, interval_weeks: int = 7, count: int = 6) -> list[str]:
    if interval_weeks <= 0 or count <= 0:
        raise ValueError("interval_weeks and count must be positive")
    return [(last_date + timedelta(weeks=interval_weeks * i)).isoformat() for i in range(1, count + 1)]


def calc_annual_farrier_cost(price_eur: float, travel_eur: float = 0.0, interval_weeks: int = 7) -> dict[str, Any]:
    visits = round(52.0 / interval_weeks, 2)
    return {
        "visits_per_year": visits,
        "cost_per_visit_eur": round(price_eur + travel_eur, 2),
        "estimated_annual_eur": round(visits * (price_eur + travel_eur), 2),
    }


def check_speculation_tax_de(*, purchase_date: date, sale_date: date, self_occupied_years: int = 0) -> dict[str, Any]:
    """Basic § 23 Abs. 1 Satz 1 Nr. 1 EStG check (10-year holding period or self-occupancy in sale year + 2 prior years)."""
    if sale_date < purchase_date:
        raise ValueError("sale_date must be >= purchase_date")
    ten_year_mark = date(purchase_date.year + 10, purchase_date.month, purchase_date.day)
    over_ten_years = sale_date > ten_year_mark
    exempt_self_use = self_occupied_years >= 3
    tax_free = over_ten_years or exempt_self_use
    reason = (
        "Haltefrist über 10 Jahre erfüllt"
        if over_ten_years
        else ("Eigennutzung im Verkaufsjahr und den 2 vorangegangenen Kalenderjahren" if exempt_self_use else "Innerhalb der 10-Jahres-Frist ohne ausreichende Eigennutzung")
    )
    return {
        "tax_free": tax_free,
        "ten_year_end": ten_year_mark.isoformat(),
        "reason": reason,
        "law": "§ 23 Abs. 1 Satz 1 Nr. 1 EStG",
    }


def match_rent_payment(expected_eur: float, received_eur: float) -> dict[str, Any]:
    diff = round(received_eur - expected_eur, 2)
    if abs(diff) < 0.01:
        status = "bezahlt"
    elif diff < 0:
        status = "rueckstand"
    else:
        status = "ueberzahlung"
    return {"status": status, "expected_eur": expected_eur, "received_eur": received_eur, "difference_eur": diff}
