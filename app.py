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

st.title("Clean Cooking Intelligence – Somalia")
st.caption("Policy and research dashboard | Report by Wilfred Boerrigter, Co-founder, Dalka Capital")
st.info("This dashboard restructures the figures and evidence in Wilfred Boerrigter’s *Clean Cooking · Somalia* report. It is not an independent survey or impact evaluation. The report cautions that these are order-of-magnitude estimates and that much supporting evidence comes from camps rather than Somali villages.")

with st.sidebar:
    st.header("Explore the evidence")
    page = st.radio("Dashboard section", ["Executive overview", "Household energy profile", "Time and economic burden", "Clean cooking transition", "Gender and protection", "Scenario explorer", "Methodology and sources"])
    st.divider()
    st.caption("Primary report: Wilfred Boerrigter, *Clean Cooking · Somalia* (Dalka Capital).")

if page == "Executive overview":
    st.subheader("The central policy insight")
    st.markdown("The report argues that firewood may appear free in household energy models, while its collection imposes substantial unpaid time costs and protection risks. It proposes beginning the clean-cooking transition with lunch-time electric cooking, aligned with peak solar output.")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Annual collection time", "500–760 hrs", "Per household; report estimate")
    c2.metric("Potential annual time saved", "200–380 hrs", "Lunch moved to electric cooking; estimate")
    c3.metric("Daily wood use", "≈7 kg", "Household estimate in cited camp evidence")
    c4.metric("Electric lunch energy", "0.52–0.82 kWh", "Per Somali lunch on EPC")
    st.divider()
    st.subheader("Firewood as the main cooking fuel")
    df = pd.DataFrame({"Household group":["Rural", "Nomadic"], "Mainly firewood (%)":[55.8,94.3]})
    fig = px.bar(df, x="Household group", y="Mainly firewood (%)", text="Mainly firewood (%)", range_y=[0,105], color="Household group", color_discrete_sequence=["#D97706","#92400E"])
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(showlegend=False, height=380)
    st.plotly_chart(fig, use_container_width=True)
    st.caption("2022 Somalia Integrated Household Budget Survey figures as cited in the PDF. Urban values are not provided in this report excerpt.")
    a,b,c = st.columns(3)
    a.markdown("**Time burden**\n\n500–760 hours per year spent collecting firewood.")
    b.markdown("**Potential savings**\n\n200–380 hours per year saved by moving lunch to electric cooking.")
    c.markdown("**Evidence caution**\n\nThe report describes the figures as order-of-magnitude estimates; much supporting evidence comes from camps, not Somali villages.")

elif page == "Household energy profile":
    st.subheader("Household energy profile")
    st.markdown("The report cites the 2022 Somalia Integrated Household Budget Survey for the share of rural and nomadic households cooking mainly with firewood.")
    df = pd.DataFrame({"Household group":["Rural","Nomadic"],"Mainly firewood (%)":[55.8,94.3]})
    fig = px.bar(df, x="Household group", y="Mainly firewood (%)", text="Mainly firewood (%)", range_y=[0,105], color="Household group", color_discrete_sequence=["#D97706","#92400E"])
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)
    st.metric("Difference between reported groups", "38.5 percentage points", help="94.3% nomadic minus 55.8% rural.")
    st.warning("This is not a complete national fuel-mix profile: urban households and alternative fuels are not quantified in the supplied PDF.")

elif page == "Time and economic burden":
    st.subheader("The hidden time cost of firewood")
    st.markdown("The report estimates 500–760 hours per year per household, equivalent to approximately 10–15 hours each week.")
    a,b,c = st.columns(3)
    a.metric("Annual hours", "500–760")
    b.metric("Weekly hours", "10–15")
    c.metric("Trips per week (assumption)", "2.45")
    fig = go.Figure(go.Bar(x=["Low estimate","High estimate"], y=[500,760], marker_color=["#D97706","#92400E"], text=["500 hrs","760 hrs"], textposition="outside"))
    fig.update_layout(yaxis_title="Hours per household per year", yaxis=dict(range=[0,850]), showlegend=False, height=350)
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Reported physical collection context")
    p,q = st.columns(2)
    p.metric("Estimated daily household wood use", "≈7 kg")
    q.metric("Reported load carried per trip", "≈20 kg")
    st.caption("The 20 kg load and collection-time account are from refugee/camp contexts and should not be treated as nationally representative measurements.")

elif page == "Clean cooking transition":
    st.subheader("The proposed entry point: lunch")
    st.markdown("The report argues that moving only lunch to an electric pressure cooker could save an estimated 200–380 hours annually. It links this intervention to the main Somali meal and the period when solar output peaks.")
    a,b,c = st.columns(3)
    a.metric("Potential time saved", "200–380 hrs/year")
    b.metric("EPC energy per lunch", "0.52–0.82 kWh")
    c.metric("Lunch share of fuel", "40–50%", "Report estimate")
    midpoint = pd.DataFrame({"Measure":["Annual collection hours (midpoint)","Potential hours saved (midpoint)"],"Hours":[630,290]})
    fig = px.bar(midpoint, x="Measure", y="Hours", text="Hours", color="Measure", color_discrete_sequence=["#92400E","#16A34A"])
    fig.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Midpoints illustrate scale only; this is not a measured before-and-after evaluation.")
    st.markdown("- The intervention is partial fuel substitution, not a claim that all cooking shifts to electricity.\n- The PDF does not provide electricity tariffs, appliance costs, affordability, grid reliability, or measured adoption rates.\n- Those variables are needed for a full cost-benefit or investment model.")

elif page == "Gender and protection":
    st.subheader("Gendered time burden and protection risks")
    st.markdown("The report states that firewood collection is unpaid and done almost entirely by women and girls. It also cites protection concerns when women and children travel far from home to collect firewood.")
    st.warning("The source provides qualitative protection evidence, not a quantified national prevalence estimate.")
    st.markdown("**Evidence cited in the report**")
    st.markdown("- UNFPA Somalia GBV brief (January–July 2024): risks were recorded in every village assessed in one Somali state.\n- ACTED & WOCCA (2018): a safety audit of 35 sites in Baidoa found related concerns.\n- Oxfam America (2011): an account from Hilaweyn camp, Dollo Ado, described a collection trip taking from 7 a.m. to 1 p.m., with three hours to reach the wood.")
    st.caption("These sources have different dates, geographies and populations; they should not be combined into one prevalence statistic.")

elif page == "Scenario explorer":
    st.subheader("Interactive annual time-savings scenario")
    st.markdown("Adjust the report-referenced ranges to explore arithmetic implications. This is a sensitivity tool, not a forecast or impact evaluation.")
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
    a.metric("Hours saved / household", f"{saved_hours:,.0f}")
    b.metric("Time reduction", f"{reduction:.1f}%")
    c.metric("Remaining hours / household", f"{remaining:,.0f}")
    d.metric("Aggregate hours saved", f"{saved_hours*realized:,.0f}")
    scenario = pd.DataFrame({"Category":["Current collection time","Potential time saved","Remaining collection time"],"Hours per household":[annual_hours,saved_hours,remaining]})
    fig = px.bar(scenario, x="Category", y="Hours per household", text="Hours per household", color="Category", color_discrete_sequence=["#92400E","#16A34A","#D97706"])
    fig.update_layout(showlegend=False, height=380)
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Aggregate result = selected hours saved × illustrative household count × assumed participation. Household count and participation are user-defined scenario assumptions, not source data.")
    st.download_button("Download scenario as CSV", scenario.to_csv(index=False).encode("utf-8"), "clean_cooking_scenario.csv", "text/csv")

else:
    st.subheader("Methodology, assumptions and source register")
    st.markdown("**Annual collection-time estimate**")
    st.latex(r"2.45\ trips/week \times 4\text{–}6\ hours/trip \times 52\ weeks/year")
    st.markdown("This gives 509.6–764.4 hours/year arithmetically, which the report rounds to 500–760 hours/year.")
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
    st.dataframe(pd.DataFrame(data,columns=["Indicator","Value","Source / note"]), use_container_width=True, hide_index=True)
    st.subheader("References listed in the PDF")
    refs = [
        "Ali, D.A., Mohamud, M.A. & Tuyiragize, R. (2026). Determinants of household energy choices in Somalia. International Journal of Energy Economics and Policy, 16(1).",
        "UNHCR Ethiopia. Access to energy: safeguarding refugee women and girls.",
        "Oxfam America (2011). Fleeing famine and drought in Somalia.",
        "UNFPA Somalia (2024). Gender-based violence brief, January–July 2024.",
        "ACTED & WOCCA (2018). Safety audit, Baidoa.",
        "MECS (2026). Cooking with Power: the Somali e-Cookbook.",
        "Boerrigter, W. (2026). eCooking on Somali minigrids. Dalka Capital Working Paper WP-2026-01.",
    ]
    for ref in refs: st.markdown(f"- {ref}")
    st.markdown("**Evidence limitations**\n\n- The report says the figures are order-of-magnitude estimates and much supporting evidence comes from camps rather than Somali villages.\n- Survey percentages are reported for rural and nomadic households only; this is not a full national breakdown.\n- The supplied PDF does not contain raw household records, district-level values, or the calculation workbook.\n- Scenario totals depend on user-entered household counts and participation assumptions.")

st.divider()
st.caption("Clean Cooking Intelligence – Somalia | Based on Wilfred Boerrigter’s *Clean Cooking · Somalia* report and its cited references. Figures are source-derived unless explicitly labelled as user-defined scenario assumptions.")
