import unittest
from datetime import date
from handwerk_planung import (
    calc_annual_farrier_cost,
    check_eu_threshold,
    check_speculation_tax_de,
    estimate_cnc_delivery,
    match_rent_payment,
    plan_farrier_schedule,
)


class TestHandwerkPlanung(unittest.TestCase):
    def test_eu_thresholds_2026(self):
        self.assertTrue(check_eu_threshold("klassisch_uebrige", "lieferung_dienstleistung", 216000)["eu_wide_tender_required"])
        self.assertFalse(check_eu_threshold("klassisch_uebrige", "lieferung_dienstleistung", 215999)["eu_wide_tender_required"])
        self.assertTrue(check_eu_threshold("klassisch_bund", "lieferung_dienstleistung", 140000)["eu_wide_tender_required"])

    def test_cnc_delivery(self):
        res = estimate_cnc_delivery(start_date=date(2026, 12, 10), setup_min=60, cycle_min=10, qty=78, daily_capacity_min=420)
        self.assertEqual(res["job_minutes"], 840.0)
        self.assertEqual(res["workdays_needed"], 2)
        self.assertEqual(res["earliest_delivery"], "2026-12-14")  # skips Sat/Sun

    def test_farrier_and_speculation_and_rent(self):
        dates = plan_farrier_schedule(date(2026, 1, 1), interval_weeks=7, count=3)
        self.assertEqual(len(dates), 3)
        self.assertGreater(calc_annual_farrier_cost(45.0, 10.0, 7)["estimated_annual_eur"], 400)
        self.assertTrue(check_speculation_tax_de(purchase_date=date(2015, 1, 1), sale_date=date(2026, 1, 1))["tax_free"])
        self.assertFalse(check_speculation_tax_de(purchase_date=date(2022, 1, 1), sale_date=date(2026, 1, 1), self_occupied_years=0)["tax_free"])
        self.assertEqual(match_rent_payment(950.0, 800.0)["status"], "rueckstand")


if __name__ == "__main__":
    unittest.main()
