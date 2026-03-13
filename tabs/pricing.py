# tabs/pricing.py
import streamlit as st


def render():
    st.header("💰 Pricing Plans")

    st.markdown(
        """
        <style>
        .pricing-card {
            border: 2px solid #e5e7eb;
            border-radius: 12px;
            padding: 20px 24px;
            margin-bottom: 12px;
            background: #ffffff;
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: relative;
        }
        .pricing-card.selected {
            border-color: #7c3aed;
            background: #faf5ff;
        }
        .pricing-card .badge {
            position: absolute;
            top: -12px;
            left: 50%;
            transform: translateX(-50%);
            background: #7c3aed;
            color: #ffffff;
            font-size: 11px;
            font-weight: 600;
            padding: 3px 12px;
            border-radius: 20px;
            white-space: nowrap;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .plan-left {
            display: flex;
            align-items: center;
            gap: 14px;
        }
        .plan-check {
            width: 22px;
            height: 22px;
            border-radius: 50%;
            border: 2px solid #7c3aed;
            background: #7c3aed;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 13px;
            flex-shrink: 0;
        }
        .plan-check.unselected {
            background: transparent;
            border-color: #d1d5db;
        }
        .plan-name {
            font-size: 14px;
            font-weight: 700;
            color: #111827;
            letter-spacing: 0.3px;
        }
        .plan-price-row {
            display: flex;
            align-items: baseline;
            gap: 8px;
            margin-top: 4px;
        }
        .plan-price-old {
            font-size: 13px;
            color: #9ca3af;
            text-decoration: line-through;
        }
        .plan-price-new {
            font-size: 18px;
            font-weight: 700;
            color: #111827;
        }
        .plan-bonus {
            margin-top: 5px;
            font-size: 12px;
            color: #22c55e;
            font-weight: 500;
        }
        .plan-right {
            text-align: right;
            flex-shrink: 0;
        }
        .plan-per-day-price {
            font-size: 20px;
            font-weight: 700;
            color: #111827;
        }
        .plan-per-day-label {
            font-size: 11px;
            color: #6b7280;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    plans = [
        {
            "name": "1-WEEK PLAN",
            "old_price": "$13.86",
            "new_price": "$6.93",
            "per_day": "$0.99",
            "selected": False,
            "popular": False,
            "bonus": None,
        },
        {
            "name": "4-WEEK PLAN",
            "old_price": "$39.99",
            "new_price": "$19.99",
            "per_day": "$0.66",
            "selected": True,
            "popular": True,
            "bonus": "🎁 Free: AI Study Cheat Sheet",
        },
        {
            "name": "12-WEEK PLAN",
            "old_price": "$79.99",
            "new_price": "$39.99",
            "per_day": "$0.45",
            "selected": False,
            "popular": False,
            "bonus": "🎁 Free: AI Study Cheat Sheet",
        },
    ]

    for plan in plans:
        selected_class = "selected" if plan["selected"] else ""
        check_class = "" if plan["selected"] else "unselected"
        check_mark = "✓" if plan["selected"] else ""

        badge_html = (
            '<div class="badge">⭐ Most Popular</div>' if plan["popular"] else ""
        )

        bonus_html = (
            f'<div class="plan-bonus">{plan["bonus"]}</div>'
            if plan["bonus"]
            else ""
        )

        card_html = f"""
        <div class="pricing-card {selected_class}">
            {badge_html}
            <div class="plan-left">
                <div class="plan-check {check_class}">{check_mark}</div>
                <div>
                    <div class="plan-name">{plan["name"]}</div>
                    <div class="plan-price-row">
                        <span class="plan-price-old">{plan["old_price"]}</span>
                        <span class="plan-price-new">{plan["new_price"]}</span>
                    </div>
                    {bonus_html}
                </div>
            </div>
            <div class="plan-right">
                <div class="plan-per-day-price">{plan["per_day"]}</div>
                <div class="plan-per-day-label">per day</div>
            </div>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)
