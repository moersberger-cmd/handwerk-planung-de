# handwerk-planung-de

Abhängigkeitsfreie Rechen- und Prüfmodule (Python & JavaScript/ESM) für Handwerksbetriebe, Werkstätten und Immobilienverwaltung in Deutschland:

- **EU-Vergabeschwellenwerte 2026/2027 (`check_eu_threshold`):** Prüft netto nach GWB/VgV/SektVO/KonzVgV, ob eine Ausschreibung europaweit oder national (UVgO / VOB/A) vergeben wird
- **CNC- & Werkstatt-Kapazitätsrechnung (`estimate_cnc_delivery`):** Rüstzeit + Stückzeit × Losgröße gegen freie Tageskapazität und frühester Werktag-Liefertermin
- **Hufbearbeitungs-Zyklus & Jahreskosten (`plan_farrier_schedule`, `calc_annual_farrier_cost`):** Serientermine im 6- bis 8-Wochen-Rhythmus
- **Spekulationssteuer-Fristenprüfung (`check_speculation_tax_de`):** 10-Jahres-Frist und Eigennutzungsausnahme nach § 23 Abs. 1 Satz 1 Nr. 1 EStG
- **Mieteingangs-Abgleich (`match_rent_payment`):** Erkennt pünktliche Vollzahlung, Teilzahlung (Rückstand) und Überzahlung
- **Gewerk-Bemusterungs-Vorlagen (`bemusterung_gewerke.json`):** 5 strukturierte Handwerks-Kategorien

Passende Web-Anwendungen aus dem gleichen Haus:
- [Zuschlag](https://zuschlag.moersbergerit.de/) – Öffentliche Ausschreibungen für kleine Betriebe finden und einschätzen
- [FertigungsHeld](https://fertigungsheld.moersbergerit.de/) – Kapazitätsplanung und Liefertermin-Prüfung für kleine CNC- und Metallwerkstätten
- [HufHeld](https://hufheld.moersbergerit.de/) – Touren-, Termin- und Kundenverwaltung für Hufschmiede und Hufpfleger
- [AuswahlHeld](https://auswahlheld.moersbergerit.de/) – Digitale Bemusterung und Sonderwunsch-Freigabe ohne Kundenkonto
- [Bauakte](https://bauakte.moersbergerit.de/) – Baustellendokumentation vor Verdeckung und Gewerkübergabe
- [FreigabeHeld](https://freigabeheld.moersbergerit.de/) – Druckfreigabe und Korrekturabzug per Link ohne Kundenkonto
- [VerwalterHeld](https://verwalterheld.moersbergerit.de/) – Laufende Mieteingänge, Rückstände und Betriebskosten
- [ImmoHeld](https://immoheld.moersbergerit.de/) – Haus- und Wohnungsverkauf ohne Makler

## Python-Beispiel

```python
from datetime import date
from handwerk_planung import check_eu_threshold, estimate_cnc_delivery, check_speculation_tax_de

print(check_eu_threshold("klassisch_uebrige", "lieferung_dienstleistung", 250000))
print(estimate_cnc_delivery(start_date=date(2026, 12, 10), setup_min=45, cycle_min=12, qty=80, daily_capacity_min=420))
print(check_speculation_tax_de(purchase_date=date(2020, 6, 1), sale_date=date(2026, 12, 9), self_occupied_years=3))
```

## Tests ausführen

```bash
python3 -m unittest discover -s tests
node --test tests/test_handwerk.mjs
```

## Lizenz

MIT – siehe [`LICENSE`](LICENSE).
