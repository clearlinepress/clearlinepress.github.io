/**
 * Clearline Press — Open-Source US Reference Arithmetic Formulas (2026–2027)
 * Interactive Browser Calculators: https://clearlinepress.com/
 * License: MIT · Educational arithmetic reference (not personalized tax, legal, financial, or investment advice).
 */

export function splitMileageDeduction2026(janJunMiles, julDecMiles) {
  const h1 = Math.max(0, Number(janJunMiles) || 0) * 0.725;
  const h2 = Math.max(0, Number(julDecMiles) || 0) * 0.760;
  return {
    h1Deduction: Number(h1.toFixed(2)),
    h2Deduction: Number(h2.toFixed(2)),
    totalDeduction: Number((h1 + h2).toFixed(2)),
  };
}

export function safeDeferredInterestPromoPayment(promoBalance, monthsRemaining, retroactiveAprPct = 29.99, promoDurationMonths = 12) {
  const safeMonths = Math.max(1, (Number(monthsRemaining) || 1) - 1);
  const safeMonthly = (Number(promoBalance) || 0) / safeMonths;
  const safeBiweekly = (safeMonthly * 12) / 26;
  const cliffInterest = (Number(promoBalance) || 0) * ((Number(retroactiveAprPct) || 0) / 100) * ((Number(promoDurationMonths) || 12) / 12);
  return {
    safeMonths,
    safeMonthlyPayment: Number(safeMonthly.toFixed(2)),
    safeBiweeklyW2Transfer: Number(safeBiweekly.toFixed(2)),
    retroactiveInterestAtRisk: Number(cliffInterest.toFixed(2)),
  };
}

export function weddingVenuePlusPlusDecoder(foodBeverageQuote, serviceChargePct = 22.0, stateSalesTaxPct = 8.25, taxOnServiceCharge = true) {
  const sub = Number(foodBeverageQuote) || 0;
  const svc = sub * ((Number(serviceChargePct) || 0) / 100);
  const taxable = taxOnServiceCharge ? sub + svc : sub;
  const tax = taxable * ((Number(stateSalesTaxPct) || 0) / 100);
  const total = sub + svc + tax;
  return {
    quotedSubtotal: Number(sub.toFixed(2)),
    mandatoryServiceCharge: Number(svc.toFixed(2)),
    stateSalesTax: Number(tax.toFixed(2)),
    trueOutTheDoorTotal: Number(total.toFixed(2)),
  };
}
