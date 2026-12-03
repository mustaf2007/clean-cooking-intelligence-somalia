import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Clean Cooking Intelligence | Somalia", page_icon="🔥", layout="wide")

# Source-derived evidence transcribed from the supplied 10-page PDF.
EVIDENCE = {
    "rural_firewood_pct": 55.8, "nomadic_firewood_pct": 94.3,
    "wood_kg_day": 7.0, "wood_load_kg_trip": 20.0,
    "collection_hours_min": 500, "collection_hours_max": 760,
    "lunch_saved_hours_min": 200, "lunch_saved_hours_max": 380,
    "lunch_kwh_min": 0.52, "lunch_kwh_max": 0.82,
    "lunch_fuel_share_min": 40, "lunch_fuel_share_max": 50,
    "trips_week": 2.45, "hours_trip_min": 4, "hours_trip_max": 6, "weeks_year": 52,
}

THEMES = {
    "Light": {"bg":"#F4F7FA","surface":"#FFFFFF","text":"#172B45","muted":"#60738A","primary":"#173B63","secondary":"#168A8A","accent":"#D69B42","border":"#DCE5ED","plot":"plotly_white","grid":"#E7EDF2","sidebar":"#102B49"},
    "Blue": {"bg":"#F7F8FA","surface":"#FFFFFF","text":"#202B38","muted":"#687786","primary":"#245B8F","secondary":"#238A83","accent":"#C58A3A","border":"#E1E6EB","plot":"plotly_white","grid":"#E9EDF1","sidebar":"#183A5A"},
    "Green": {"bg":"#F2F7F4","surface":"#FFFFFF","text":"#18352F","muted":"#60766E","primary":"#155B50","secondary":"#299B83","accent":"#D39A43","border":"#D8E7DF","plot":"plotly_white","grid":"#E3EEE8","sidebar":"#123F39"},
    "Dark": {"bg":"#101923","surface":"#172432","text":"#EAF0F5","muted":"#A6B5C3","primary":"#78A9D8","secondary":"#50C4B2","accent":"#E5B45D","border":"#2C3D4D","plot":"plotly_dark","grid":"#2A3B4B","sidebar":"#0B141D"},
    "Sand": {"bg":"#F8F4EC","surface":"#FFFCF6","text":"#382F25","muted":"#786B5B","primary":"#76543A","secondary":"#66836B","accent":"#C18A4A","border":"#E9DFD0","plot":"plotly_white","grid":"#EEE5D8","sidebar":"#493A2C"},
}
THEME_NAME = "Light"
THEME = THEMES[THEME_NAME]

def style_chart(fig):
    fig.update_layout(template=THEME["plot"], paper_bgcolor=THEME["surface"], plot_bgcolor=THEME["surface"],
        font=dict(family="Inter, Segoe UI, sans-serif", color=THEME["text"], size=13),
        margin=dict(l=18, r=18, t=30, b=18), xaxis_gridcolor=THEME["grid"], yaxis_gridcolor=THEME["grid"],
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=THEME["text"])))
    return fig

with st.sidebar:
    st.markdown("### CLEAN COOKING INTELLIGENCE")
    st.caption("SOMALIA · POLICY & EVIDENCE")
    THEME_NAME = st.selectbox("Appearance", ["Light", "Dark", "Green", "Blue", "Sand"], index=0, help="Choose a visual palette for the dashboard. This changes the page, sidebar, metric cards and charts.")
    THEME = THEMES[THEME_NAME]
    st.divider()
    st.header("Explore the evidence")
    page_icons = {
        "5-minute briefing": "🧭",
        "Explore the evidence": "📊",
        "Time and economic burden": "⏱️",
        "Clean cooking transition": "⚡",
        "Gender and protection": "🛡️",
        "Scenario explorer": "🎛️",
        "Sources and methodology": "📚",
    }
    page = st.radio(
        "Dashboard section",
        list(page_icons.keys()),
        format_func=lambda item: f"{page_icons[item]}  {item}",
    )
    st.divider()
    st.caption("Primary report: Wilfred Boerrigter, *Clean Cooking · Somalia* (Dalka Capital).")


st.markdown(f"""<style>
.stApp {{ background: {THEME["bg"]}; color: {THEME["text"]}; }}
[data-testid="stSidebar"] {{ background: {THEME["sidebar"]}; }}
[data-testid="stSidebar"] * {{ color: #F4F7FA !important; }}
[data-testid="stSidebar"] div[data-baseweb="select"] > div {{ background: rgba(255,255,255,.10); border-color: rgba(255,255,255,.24); }}
[data-testid="stSidebar"] input {{ color: #FFFFFF !important; }}
[data-testid="stSidebar"] [role="radiogroup"] label {{ color: #F4F7FA !important; }}
.block-container {{ max-width: 1440px; padding-top: 2.1rem; padding-bottom: 3rem; }}
[data-testid="stMetric"] {{ background: {THEME["surface"]}; border: 1px solid {THEME["border"]}; border-radius: 13px; padding: 17px 18px; box-shadow: 0 2px 10px rgba(20,40,60,.035); }}
[data-testid="stMetricLabel"] {{ color: {THEME["muted"]}; font-size: .82rem; }}
[data-testid="stMetricValue"] {{ color: {THEME["primary"]}; font-weight: 700; }}
hr {{ border-color: {THEME["border"]}; }}
.hero {{ background: linear-gradient(115deg, {THEME["sidebar"]}, {THEME["primary"]}); border-radius: 18px; padding: 28px 32px; margin: 0 0 22px 0; color: #FFFFFF; }}
.hero .eyebrow {{ letter-spacing: .14em; text-transform: uppercase; font-size: .72rem; opacity: .78; font-weight: 700; }}
.hero h1 {{ color: #FFFFFF; font-size: clamp(1.8rem, 3vw, 2.65rem); line-height: 1.12; margin: 9px 0 10px 0; }}
.hero p {{ color: #E2EAF1; max-width: 900px; margin: 0; font-size: 1rem; }}
.section-kicker {{ color: {THEME["secondary"]}; font-size: .72rem; font-weight: 800; letter-spacing: .13em; text-transform: uppercase; }}
[data-testid="stDataFrame"] {{ border: 1px solid {THEME["border"]}; border-radius: 12px; overflow: hidden; }}
</style>
<div class="hero"><div class="eyebrow">Somalia · Clean cooking · Policy intelligence</div><h1>Clean Cooking Intelligence</h1><p>Evidence, household time burdens and the potential role of electric cooking — presented for research, policy dialogue and investment discussion.</p></div>""", unsafe_allow_html=True)
st.caption("Evidence synthesis based on Wilfred Boerrigter, *Clean Cooking · Somalia* | Independent research presentation")
st.caption("Evidence note: this is a synthesis of the cited report, not a new survey. The figures are order-of-magnitude estimates; much supporting evidence comes from camps rather than Somali villages.")



if page == "5-minute briefing":
    st.markdown('<div class="section-kicker">A five-minute route through the report</div>', unsafe_allow_html=True)
    st.subheader("🧭 The message in five steps")
    st.markdown("🔥 The report reframes firewood as an energy source with a hidden household cost: unpaid collection time and protection risks. Its proposed entry point is deliberately narrow — move lunch, not every meal, to electric cooking.")
    k1,k2,k3,k4 = st.columns(4)
    k1.metric("🏡 Rural households mainly using firewood", "55.8%", "2022 survey, as cited")
    k2.metric("🐪 Nomadic households mainly using firewood", "94.3%", "2022 survey, as cited")
    k3.metric("⏱️ Annual collection time", "500–760 hrs", "Per household; author estimate")
    k4.metric("⚡ Potential annual time saved", "200–380 hrs", "Lunch shifted to electric cooking; estimate")
    st.divider()
    t1,t2,t3,t4,t5 = st.tabs(["🔥 01 · The hidden cost", "⏱️ 02 · The time burden", "🛡️ 03 · Who carries it", "⚡ 04 · Why lunch", "🔎 05 · Evidence limits"])
    with t1:
        st.markdown("### Firewood is not free when time is the payment")
        st.markdown("📊 The cited 2022 national household survey reports that **55.8% of 🏡 rural** and **94.3% of 🐪 nomadic households** cooked mainly with firewood.")
        fuel_df = pd.DataFrame({"Household group":["🏡 Rural","🐪 Nomadic"],"Mainly firewood (%)":[55.8,94.3]})
        fuel_fig = px.bar(fuel_df, x="Household group", y="Mainly firewood (%)", text="Mainly firewood (%)", range_y=[0,105], color="Household group", color_discrete_sequence=[THEME["secondary"],THEME["primary"]])
        fuel_fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside", hovertemplate="%{x}: %{y:.1f}%<extra></extra>")
        fuel_fig.update_layout(showlegend=False, height=330, yaxis_title="Share of households (%)")
        st.plotly_chart(style_chart(fuel_fig), use_container_width=True)
        st.caption("📚 Source: Ali, Mohamud & Tuyiragize (2026), Somalia Integrated Household Budget Survey 2022, as cited on page 2. The report excerpt does not provide an urban comparison.")
    with t2:
        st.markdown("### The household pays in hours")
        a,b = st.columns(2)
        a.metric("⏱️ Estimated annual collection", "500–760 hours", "About 10–15 hours each week")
        b.metric("🔄 Collection assumption", "2.45 trips/week", "Each trip estimated at 4–6 hours")
        time_df = pd.DataFrame({"Estimate":["Lower","Upper"],"Hours per year":[500,760]})
        time_fig = px.bar(time_df, x="Estimate", y="Hours per year", text="Hours per year", color="Estimate", color_discrete_sequence=[THEME["secondary"],THEME["primary"]])
        time_fig.update_traces(textposition="outside", hovertemplate="%{x} estimate: %{y:,} hours/year<extra></extra>")
        time_fig.update_layout(showlegend=False, height=300, yaxis_title="Hours per household per year")
        st.plotly_chart(style_chart(time_fig), use_container_width=True)
        st.caption("🧮 Author estimate in WP-2026-01, equation 2: 2.45 trips/week × 4–6 hours/trip × 52 weeks. The arithmetic gives 509.6–764.4 hours, rounded in the report to 500–760.")
    with t3:
        st.markdown("### The burden is gendered — and can involve protection risks")
        st.markdown("👩‍🌾 The report says collection is unpaid and done **almost entirely by women and girls**. 🛡️ It also cites protection risks when women and children travel far from home to collect firewood.")
        st.warning("⚠️ This is qualitative evidence, not a national prevalence rate.")
        st.markdown("- **UNFPA Somalia (Jan–Jul 2024):** risks were recorded in every village assessed in one Somali state.\n- **ACTED & WOCCA (2018):** a safety audit covered 35 sites in Baidoa.\n- **Oxfam America (2011):** a woman interviewed in Hilaweyn camp, Dollo Ado, described a collection journey lasting from morning to afternoon.")
        st.caption("⚠️ The sources differ in date, location and population. They should not be combined into a single national statistic.")
    with t4:
        st.markdown("### The proposed starting point is lunch — not full electrification")
        a,b,c = st.columns(3)
        a.metric("🌱 Potential time saved", "200–380 hrs/year", "Per household; estimate")
        b.metric("⚡ Electric pressure cooker", "0.52–0.82 kWh", "Per lunch")
        c.metric("🍲 Lunch share of fuel", "40–50%", "Author estimate")
        st.markdown("☀️ The report’s logic is that lunch is the main Somali meal and coincides with peak solar output. Moving only lunch to an electric pressure cooker is presented as a practical first step.")
        st.caption("📚 Sources: MECS (2026), Somali eCookbook; Boerrigter, WP-2026-01. This is an estimate, not a measured before-and-after result.")
    with t5:
        st.markdown("### What can — and cannot — be concluded")
        st.success("✓ The report makes a case for examining lunch-time electric cooking as a targeted way to reduce unpaid firewood-collection time.")
        st.markdown("⚠️ **It does not establish:**")
        st.markdown("- 🌍 A nationally representative estimate of firewood collection time across Somali villages.\n- 🔌 Actual adoption, affordability or reliability of electric cooking.\n- 📉 Verified household-level savings after implementation.\n- 💼 A full investment case, tariff model or cost-benefit analysis.")
        st.warning("⚠️ The report explicitly describes the figures as order-of-magnitude only; most supporting data come from camps, not Somali villages.")
    with st.expander("🧮 Read the calculation and source details"):
        st.latex(r"2.45\ trips/week \times 4\text{–}6\ hours/trip \times 52\ weeks/year")
        st.markdown("The calculation produces 509.6–764.4 hours/year; the report rounds this to 500–760. The 200–380 hours potentially saved is a separate author estimate associated with shifting lunch to electric cooking.")
        st.caption("📖 Primary source: Wilfred Boerrigter, *Clean Cooking · Somalia*, pages 2–10; working paper WP-2026-01 is referenced by the report.")
elif page == "Explore the evidence":
    st.subheader("📊 How common is firewood cooking in the cited survey?")
    st.markdown("📊 The report cites the 2022 Somalia Integrated Household Budget Survey for the share of rural and nomadic households cooking mainly with firewood.")
    df = pd.DataFrame({"Household group":["Rural","Nomadic"],"Mainly firewood (%)":[55.8,94.3]})
    fig = px.bar(df, x="Household group", y="Mainly firewood (%)", text="Mainly firewood (%)", range_y=[0,105], color="Household group", color_discrete_sequence=[THEME["secondary"],THEME["primary"]])
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.metric("📈 Difference between reported groups", "38.5 percentage points", help="94.3% 🐪 nomadic minus 55.8% 🏡 rural.")
    st.warning("⚠️ This is not a complete national fuel-mix profile: urban households and alternative fuels are not quantified in the supplied PDF.")

elif page == "Time and economic burden":
    st.subheader("⏱️ What does free firewood cost in time?")
    st.markdown("⏱️ The report estimates 500–760 hours per year per household, equivalent to approximately 10–15 hours each week.")
    a,b,c = st.columns(3)
    a.metric("🕒 Annual hours", "500–760")
    b.metric("📅 Weekly hours", "10–15")
    c.metric("🪵 Trips per week (assumption)", "2.45")
    fig = go.Figure(go.Bar(x=["Low estimate","High estimate"], y=[500,760], marker_color=[THEME["secondary"],THEME["primary"]], text=["500 hrs","760 hrs"], textposition="outside"))
    fig.update_layout(yaxis_title="Hours per household per year", yaxis=dict(range=[0,850]), showlegend=False, height=350)
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.subheader("🪵 Reported physical collection context")
    p,q = st.columns(2)
    p.metric("🪵 Estimated daily household wood use", "≈7 kg")
    q.metric("🏋️ Reported load carried per trip", "≈20 kg")
    st.caption("⚠️ The 20 kg load and collection-time account are from refugee/camp contexts and should not be treated as nationally representative measurements.")

elif page == "Clean cooking transition":
    st.subheader("⚡ Start with lunch — not full electrification")
    st.markdown("⚡ The report argues that moving only lunch to an electric pressure cooker could save an estimated 200–380 hours annually. ☀️ It links this intervention to the main Somali meal and the period when solar output peaks.")
    a,b,c = st.columns(3)
    a.metric("🌱 Potential time saved", "200–380 hrs/year")
    b.metric("🔌 EPC energy per lunch", "0.52–0.82 kWh")
    c.metric("🍲 Lunch share of fuel", "40–50%", "Report estimate")
    midpoint = pd.DataFrame({"Measure":["Annual collection hours (midpoint)","Potential hours saved (midpoint)"],"Hours":[630,290]})
    fig = px.bar(midpoint, x="Measure", y="Hours", text="Hours", color="Measure", color_discrete_sequence=[THEME["primary"],THEME["secondary"]])
    fig.update_layout(showlegend=False, height=350)
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.caption("ℹ️ Midpoints illustrate scale only; this is not a measured before-and-after evaluation.")
    st.markdown("- 🎯 The intervention is partial fuel substitution, not a claim that all cooking shifts to electricity.\n- ⚠️ The PDF does not provide electricity tariffs, appliance costs, affordability, grid reliability, or measured adoption rates.\n- 📊 Those variables are needed for a full cost-benefit or investment model.")

elif page == "Gender and protection":
    st.subheader("🛡️ Who carries the burden?")
    st.markdown("👩‍🌾 The report states that firewood collection is unpaid and done almost entirely by women and girls. 🛡️ It also cites protection concerns when women and children travel far from home to collect firewood.")
    st.warning("⚠️ The source provides qualitative protection evidence, not a quantified national prevalence estimate.")
    st.markdown("📚 **Evidence cited in the report**")
    st.markdown("- UNFPA Somalia GBV brief (January–July 2024): risks were recorded in every village assessed in one Somali state.\n- ACTED & WOCCA (2018): a safety audit of 35 sites in Baidoa found related concerns.\n- Oxfam America (2011): an account from Hilaweyn camp, Dollo Ado, described a collection trip taking from 7 a.m. to 1 p.m., with three hours to reach the wood.")
    st.caption("⚠️ These sources have different dates, geographies and populations; they should not be combined into one prevalence statistic.")

elif page == "Scenario explorer":
    st.subheader("🎛️ Explore the potential time-saving range")
    st.markdown("🎛️ Adjust the report-referenced ranges to explore arithmetic implications. This is a sensitivity tool, not a forecast or impact evaluation.")
    left,right = st.columns(2)
    with left:
        annual_hours = st.slider("Annual firewood collection hours", 500, 760, 630, 10)
        saved_hours = st.slider("Potential hours saved by electric lunch cooking", 200, 380, 290, 10)
    with right:
        household_count = st.number_input("Illustrative number of households", min_value=1, max_value=10000000, value=1000, step=100)
        adoption = st.slider("Illustrative participation (%)", 0, 100, 100, 5)
    realized = household_count * adoption / 100
    remaining = annual_hours - saved_hours
    reduction = saved_hours / annual_hours * 100
    a,b,c,d = st.columns(4)
    a.metric("⏳ Hours saved / household", f"{saved_hours:,.0f}")
    b.metric("📉 Time reduction", f"{reduction:.1f}%")
    c.metric("⌛ Remaining hours / household", f"{remaining:,.0f}")
    d.metric("🌍 Aggregate hours saved", f"{saved_hours*realized:,.0f}")
    scenario = pd.DataFrame({"Category":["Current collection time","Potential time saved","Remaining collection time"],"Hours per household":[annual_hours,saved_hours,remaining]})
    fig = px.bar(scenario, x="Category", y="Hours per household", text="Hours per household", color="Category", color_discrete_sequence=[THEME["primary"],THEME["secondary"],THEME["accent"]])
    fig.update_layout(showlegend=False, height=380)
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.caption("🧮 Aggregate result = selected hours saved × illustrative household count × assumed participation. Household count and participation are user-defined scenario assumptions, not source data.")
    st.download_button("⬇️ Download scenario as CSV", scenario.to_csv(index=False).encode("utf-8"), "clean_cooking_scenario.csv", "text/csv")

elif page == "Sources and methodology":
    st.subheader("📚 Sources and methodology")
    st.markdown("🧮 **Annual collection-time estimate**")
    st.latex(r"2.45\ trips/week \times 4\text{–}6\ hours/trip \times 52\ weeks/year")
    st.markdown("📌 This gives 509.6–764.4 hours/year arithmetically, which the report rounds to 500–760 hours/year.")
    data = [
        ["Mainly firewood, rural households","55.8%","2022 Somalia Integrated Household Budget Survey, as cited"],
        ["Mainly firewood, nomadic households","94.3%","2022 Somalia Integrated Household Budget Survey, as cited"],
        ["Household wood consumption","≈7 kg/day","UNHCR Ethiopia, Gambella refugee camps"],
        ["Load carried per trip","≈20 kg","UNHCR Ethiopia, Gambella refugee camps"],
        ["Collection time","500–760 hours/year","Boerrigter estimate; WP-2026-01, equation 2"],
        ["Weekly collection time","10–15 hours/week","Boerrigter estimate"],
        ["Potential time saved","200–380 hours/year","Boerrigter estimate; MECS and WP-2026-01"],
        ["Electric lunch cooking energy","0.52–0.82 kWh","MECS (2026), Somali eCookbook"],
        ["Lunch share of fuel","40–50%","Boerrigter estimate"],
    ]
    source_register = pd.DataFrame(data,columns=["Indicator","Value","Source / note"])
    st.dataframe(source_register, use_container_width=True, hide_index=True)
    st.download_button("⬇️ Download evidence register (CSV)", source_register.to_csv(index=False).encode("utf-8"), "clean_cooking_evidence_register.csv", "text/csv")
    st.subheader("🔎 References listed in the PDF")
    refs = [
        "📊 Ali, D.A., Mohamud, M.A. & Tuyiragize, R. (2026). Determinants of household energy choices in Somalia. International Journal of Energy Economics and Policy, 16(1).",
        "🪵 UNHCR Ethiopia. Access to energy: safeguarding refugee women and girls.",
        "🕒 Oxfam America (2011). Fleeing famine and drought in Somalia.",
        "🛡️ UNFPA Somalia (2024). Gender-based violence brief, January–July 2024.",
        "📍 ACTED & WOCCA (2018). Safety audit, Baidoa.",
        "⚡ MECS (2026). Cooking with Power: the Somali e-Cookbook.",
        "📄 Boerrigter, W. (2026). eCooking on Somali minigrids. Dalka Capital Working Paper WP-2026-01.",
    ]
    for ref in refs: st.markdown(f"- {ref}")
    st.markdown("⚠️ **Evidence limitations**\n\n- 🧭 The report says the figures are order-of-magnitude estimates and much supporting evidence comes from camps rather than Somali villages.\n- 📊 Survey percentages are reported for 🏡 rural and 🐪 nomadic households only; this is not a full national breakdown.\n- 📂 The supplied PDF does not contain raw household records, district-level values, or the calculation workbook.\n- 🎛️ Scenario totals depend on user-entered household counts and participation assumptions.")

st.divider()
st.caption("Independent policy and research dashboard · Not an official publication or endorsement of the World Bank, IMF, or any other institution. Clean Cooking Intelligence – Somalia | Based on Wilfred Boerrigter’s *Clean Cooking · Somalia* report and its cited references. Figures are source-derived unless explicitly labelled as user-defined scenario assumptions.")
