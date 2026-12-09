/**
 * Zero-dependency planning utilities for German crafts, tenders, CNC workshops, and property management (ESM).
 */

export const EU_THRESHOLDS_2026_2027 = {
  "klassisch_bund:bau": 5404000,
  "klassisch_bund:lieferung_dienstleistung": 140000,
  "klassisch_uebrige:bau": 5404000,
  "klassisch_uebrige:lieferung_dienstleistung": 216000,
  "sektoren:bau": 5404000,
  "sektoren:lieferung_dienstleistung": 432000,
  "konzession:konzession": 5404000,
};

export function checkEuThreshold(sector, contractType, netValueEur) {
  const threshold = EU_THRESHOLDS_2026_2027[`${sector}:${contractType}`];
  if (!threshold) throw new Error(`Unknown threshold key: ${sector}:${contractType}`);
  const euWide = netValueEur >= threshold;
  return {
    euWideTenderRequired: euWide,
    regime: euWide ? "EU-weit (GWB/VgV/SektVO)" : "National (UVgO/VOB/A)",
    thresholdEurNet: threshold,
    netValueEur,
    validPeriod: "2026-2027",
  };
}

export function matchRentPayment(expectedEur, receivedEur) {
  const diff = Math.round((receivedEur - expectedEur) * 100) / 100;
  const status = Math.abs(diff) < 0.01 ? "bezahlt" : diff < 0 ? "rueckstand" : "ueberzahlung";
  return { status, expectedEur, receivedEur, differenceEur: diff };
}
