#!/usr/bin/env python3
"""
Clearline Press — Open-Source US Reference Arithmetic Formulas (2026–2027)
Official Interactive Web Calculators: https://clearlinepress.com/

Educational bookkeeping, household budgeting, lease, compensation, and venue fee
arithmetic reference functions (100% Python stdlib, zero external dependencies).
Notice: Not personalized tax, legal, financial, or investment advice.
"""
from __future__ import annotations


def split_mileage_deduction_2026(jan_jun_miles: float, jul_dec_miles: float) -> dict[str, float]:
    """Compute 2026 split standard business mileage ($0.725/mi H1 vs. $0.760/mi H2)."""
    h1 = max(0.0, float(jan_jun_miles)) * 0.725
    h2 = max(0.0, float(jul_dec_miles)) * 0.760
    return {
        "h1_deduction": round(h1, 2),
        "h2_deduction": round(h2, 2),
        "total_deduction": round(h1 + h2, 2),
    }


def reconcile_form_1099k_box1a(
    box1a_gross: float,
    marketplace_fees: float,
    refunds_returns: float,
    shipping_labels: float,
    sold_inventory_cogs: float,
) -> dict[str, float]:
    """Reconcile Form 1099-K Box 1a gross payments down to net Schedule C profit before mileage."""
    deductions = (
        max(0.0, float(marketplace_fees))
        + max(0.0, float(refunds_returns))
        + max(0.0, float(shipping_labels))
        + max(0.0, float(sold_inventory_cogs))
    )
    net_profit = float(box1a_gross) - deductions
    return {
        "box1a_gross": round(float(box1a_gross), 2),
        "total_offsets": round(deductions, 2),
        "net_schedule_c_before_mileage": round(net_profit, 2),
    }


def biweekly_2027_three_paycheck_months(first_friday_jan_day: int) -> list[str]:
    """
    Return the 3-paycheck months in calendar year 2027 for US Friday biweekly W-2 schedules.
    - Cycle A (first payday Friday Jan 1, 2027, often deposited Thu Dec 31, 2026): 3 bonus months (January, July, December).
    - Cycle B (first payday Friday Jan 8, 2027): 2 bonus months (April, October).
    """
    if first_friday_jan_day == 1:
        return ["January 2027 (Jan 1, 15, 29)", "July 2027 (Jul 2, 16, 30)", "December 2027 (Dec 3, 17, 31)"]
    if first_friday_jan_day == 8:
        return ["April 2027 (Apr 2, 16, 30)", "October 2027 (Oct 1, 15, 29)"]
    raise ValueError("first_friday_jan_day for 2027 Friday biweekly payroll must be 1 or 8")


def safe_deferred_interest_promo_payment(
    promo_balance: float,
    months_remaining: int,
    retroactive_apr_pct: float = 29.99,
    promo_duration_months: int = 12,
) -> dict[str, float]:
    """
    Compute the 1-billing-cycle-early monthly and biweekly W-2 payments required to clear
    a deferred-interest store-card promo before retroactive APR triggers on $1 remaining.
    """
    safe_months = max(1, int(months_remaining) - 1)
    safe_monthly = float(promo_balance) / safe_months
    safe_biweekly = (safe_monthly * 12.0) / 26.0
    approx_cliff_interest = float(promo_balance) * (float(retroactive_apr_pct) / 100.0) * (float(promo_duration_months) / 12.0)
    return {
        "safe_months": float(safe_months),
        "safe_monthly_payment": round(safe_monthly, 2),
        "safe_biweekly_w2_transfer": round(safe_biweekly, 2),
        "retroactive_interest_at_risk": round(approx_cliff_interest, 2),
    }


def net_effective_apartment_rent(
    advertised_base_rent: float,
    lease_term_months: int = 12,
    free_weeks_concession: float = 6.0,
    mandatory_monthly_fees: float = 115.0,
) -> dict[str, float]:
    """Compare Year-1 net-effective monthly rent after 'weeks free' concessions against Year-2 renewal base."""
    free_credit = (float(advertised_base_rent) * 12.0 / 52.0) * max(0.0, float(free_weeks_concession))
    year1_total = (float(advertised_base_rent) + float(mandatory_monthly_fees)) * int(lease_term_months) - free_credit
    net_effective_monthly = year1_total / max(1, int(lease_term_months))
    year2_cliff_monthly = float(advertised_base_rent) + float(mandatory_monthly_fees)
    return {
        "concession_credit": round(free_credit, 2),
        "year1_net_effective_monthly": round(net_effective_monthly, 2),
        "year2_renewal_baseline_monthly": round(year2_cliff_monthly, 2),
        "year2_monthly_payment_jump": round(year2_cliff_monthly - net_effective_monthly, 2),
    }


def three_year_merit_raise_erosion(
    current_w2_base: float,
    offered_merit_pct: float = 2.5,
    annual_cost_of_living_pct: float = 3.8,
) -> dict[str, float]:
    """Quantify 3-year cumulative purchasing-power gap when a W-2 merit raise trails inflation."""
    base = float(current_w2_base)
    merit_r = float(offered_merit_pct) / 100.0
    col_r = float(annual_cost_of_living_pct) / 100.0
    cum_gap = 0.0
    for yr in (1, 2, 3):
        offered_sal = base * ((1.0 + merit_r) ** yr)
        parity_sal = base * ((1.0 + col_r) ** yr)
        cum_gap += parity_sal - offered_sal
    return {
        "year1_annual_gap": round(base * (col_r - merit_r), 2),
        "three_year_cumulative_gap": round(cum_gap, 2),
    }


def wedding_venue_plus_plus_decoder(
    food_beverage_quote: float,
    service_charge_pct: float = 22.0,
    state_sales_tax_pct: float = 8.25,
    tax_on_service_charge: bool = True,
) -> dict[str, float]:
    """Decode US wedding venue '++' catering quotes (mandatory service charge + compounded state sales tax)."""
    sub = float(food_beverage_quote)
    svc = sub * (float(service_charge_pct) / 100.0)
    taxable_base = (sub + svc) if tax_on_service_charge else sub
    sales_tax = taxable_base * (float(state_sales_tax_pct) / 100.0)
    grand_total = sub + svc + sales_tax
    return {
        "quoted_subtotal": round(sub, 2),
        "mandatory_service_charge": round(svc, 2),
        "state_sales_tax": round(sales_tax, 2),
        "true_out_the_door_total": round(grand_total, 2),
        "effective_markup_pct": round(((grand_total / sub) - 1.0) * 100.0, 2) if sub > 0 else 0.0,
    }


if __name__ == "__main__":
    assert split_mileage_deduction_2026(10000, 10000)["total_deduction"] == 14850.00
    assert reconcile_form_1099k_box1a(31500, 4410, 1590, 3291, 13200)["net_schedule_c_before_mileage"] == 9009.00
    assert len(biweekly_2027_three_paycheck_months(1)) == 3
    assert len(biweekly_2027_three_paycheck_months(8)) == 2
    assert safe_deferred_interest_promo_payment(2200, 12)["safe_monthly_payment"] == 200.00
    assert wedding_venue_plus_plus_decoder(15000, 22.0, 8.25, True)["true_out_the_door_total"] == 19809.75
    print("ALL_REFERENCE_FORMULAS_VERIFIED_OK")
