import streamlit as st


APP_NAME = "Stock AI Bookie"
DEVELOPER_NAME = "SAMEER.M advocate, trichy"
SUPPORT_EMAIL = "adv.sameer.m@gmail.com"


def round_to_tick(price: float, tick_size: float = 0.05) -> float:
    return round(price / tick_size) * tick_size


def calculate_trade_target(
    quantity: int,
    buy_price: float,
    target_profit: float,
    stop_loss_cushion: float = 0.0275,
) -> dict[str, float]:
    gross_buy_value = quantity * buy_price

    buy_stt = gross_buy_value * 0.001
    buy_stamp = gross_buy_value * 0.00015
    buy_exchange = gross_buy_value * 0.0000345
    buy_sebi = gross_buy_value * 0.0000001
    buy_gst = (buy_exchange + buy_sebi) * 0.18
    total_buy_charges = buy_stt + buy_stamp + buy_exchange + buy_sebi + buy_gst

    dp_charges = 13.50
    approx_sell_price = buy_price + (target_profit / quantity)

    for _ in range(5):
        gross_sell_value = quantity * approx_sell_price
        sell_stt = gross_sell_value * 0.001
        sell_exchange = gross_sell_value * 0.0000345
        sell_sebi = gross_sell_value * 0.0000001
        sell_gst = (sell_exchange + sell_sebi + dp_charges) * 0.18
        total_sell_charges = (
            sell_stt + sell_exchange + sell_sebi + dp_charges + sell_gst
        )

        total_friction = total_buy_charges + total_sell_charges
        approx_sell_price = buy_price + ((target_profit + total_friction) / quantity)

    final_target_price = round_to_tick(approx_sell_price)
    final_gross_sell = quantity * final_target_price
    actual_gross_profit = final_gross_sell - gross_buy_value

    final_sell_stt = final_gross_sell * 0.001
    final_sell_exchange = final_gross_sell * 0.0000345
    final_sell_sebi = final_gross_sell * 0.0000001
    final_sell_gst = (final_sell_exchange + final_sell_sebi + dp_charges) * 0.18
    final_total_sell_charges = (
        final_sell_stt + final_sell_exchange + final_sell_sebi + dp_charges + final_sell_gst
    )

    final_total_taxes = total_buy_charges + final_total_sell_charges
    final_net_profit = actual_gross_profit - final_total_taxes
    recommended_stop_loss = round_to_tick(buy_price * (1 - stop_loss_cushion))

    return {
        "gross_buy_value": gross_buy_value,
        "final_target_price": final_target_price,
        "recommended_stop_loss": recommended_stop_loss,
        "final_gross_sell": final_gross_sell,
        "final_total_taxes": final_total_taxes,
        "final_net_profit": final_net_profit,
    }


st.set_page_config(
    page_title=APP_NAME,
    page_icon="📈",
    layout="centered",
)

st.markdown(
    """
    <style>
    .main-title {
        font-size: 36px;
        font-weight: 800;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 5px;
    }
    .subtitle {
        font-size: 16px;
        color: #555555;
        text-align: center;
        margin-bottom: 25px;
    }
    .developer-footer {
        text-align: center;
        background-color: #F3F4F6;
        padding: 15px;
        border-radius: 8px;
        margin-top: 40px;
        border: 1px solid #E5E7EB;
    }
    .developer-text {
        font-size: 14px;
        font-weight: 700;
        color: #1F2937;
        margin: 0;
    }
    .developer-sub {
        font-size: 12px;
        color: #4B5563;
        margin: 3px 0 0 0;
    }
    .box-output {
        background-color: #F0FDF4;
        border-left: 5px solid #16A34A;
        padding: 20px;
        border-radius: 5px;
        margin-top: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(f'<div class="main-title">📈 {APP_NAME}</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Automated Zerodha Kite OCO GTT Target Calculator</div>',
    unsafe_allow_html=True,
)

st.info(
    "💡 Enter your trade details below. The calculator factors in Indian market "
    "delivery charges, STT, GST, stamp duty, SEBI turnover fees, and estimated "
    "Zerodha delivery friction to estimate your target price."
)

with st.form(key="trade_form"):
    col1, col2 = st.columns(2)

    with col1:
        stock_name = st.text_input("🏷️ Stock Ticker Symbol", value="NESTLEIND")
        quantity = st.number_input("📦 Total Quantity", min_value=1, value=124, step=1)

    with col2:
        buy_price = st.number_input(
            "💰 Your Buy Price (₹)",
            min_value=0.05,
            value=1418.80,
            step=0.05,
            format="%.2f",
        )
        target_profit = st.number_input(
            "🎯 Desired Net Profit (₹)",
            min_value=1.0,
            value=2500.0,
            step=10.0,
            format="%.2f",
        )

    submit_button = st.form_submit_button(label="⚡ Run Trading Calculator")

if submit_button:
    stock_name = stock_name.upper().strip() or "SELECTED STOCK"
    result = calculate_trade_target(quantity, buy_price, target_profit)

    st.markdown(
        f"""
        <div class="box-output">
            <h3 style="color: #16A34A; margin-top: 0;">🤖 Output for {stock_name}</h3>
            <p><b>🎯 Target Trigger Price:</b>
                <span style="font-size: 20px; color: #16A34A; font-weight: 700;">
                    ₹{result["final_target_price"]:,.2f}
                </span>
            </p>
            <p><b>🛡️ Recommended Stop-Loss:</b>
                <span style="font-size: 16px; color: #DC2626; font-weight: 700;">
                    ₹{result["recommended_stop_loss"]:,.2f}
                </span>
            </p>
            <hr style="border: 0.5px solid #E5E7EB;">
            <table style="width: 100%; font-size: 14px; color: #374151;">
                <tr>
                    <td>Gross Buying Value</td>
                    <td style="text-align: right;">₹{result["gross_buy_value"]:,.2f}</td>
                </tr>
                <tr>
                    <td>Gross Selling Value</td>
                    <td style="text-align: right;">₹{result["final_gross_sell"]:,.2f}</td>
                </tr>
                <tr>
                    <td>Total Taxes & Regulatory Charges</td>
                    <td style="text-align: right; color: #DC2626;">
                        ₹{result["final_total_taxes"]:,.2f}
                    </td>
                </tr>
                <tr style="font-weight: 700; color: #16A34A;">
                    <td>💰 Clear Cash In-Pocket</td>
                    <td style="text-align: right;">₹{result["final_net_profit"]:,.2f}</td>
                </tr>
            </table>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.success(
        "📝 Zerodha Kite steps: open Holdings, select the stock, create GTT, "
        "choose OCO, then enter the target and stop-loss values above."
    )

st.caption(
    "This calculator is an estimate for planning purposes. Verify charges and order "
    "details with your broker before placing any trade."
)

st.markdown(
    f"""
    <div class="developer-footer">
        <p class="developer-text">⚖️ Developed under the banner: "{APP_NAME}"</p>
        <p class="developer-sub">👨‍💼 Developed by: <b>{DEVELOPER_NAME}</b></p>
        <p class="developer-sub">✉️ Support Contact:
            <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
