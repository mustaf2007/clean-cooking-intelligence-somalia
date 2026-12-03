import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Clean Cooking Intelligence | Somalia",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# All quantitative values below are transcribed from the supplied report.
VALUES = {
    "rural_firewood_pct": 55.8,
    "nomadic_firewood_pct": 94.3,
    "wood_kg_day": 7.0,
    "wood_load_kg_trip": 20.0,
    "collection_hours_min": 500,
    "collection_hours_max": 760,
    "lunch_saved_hours_min": 200,
    "lunch_saved_hours_max": 380,
    "lunch_kwh_min": 0.52,
    "lunch_kwh_max": 0.82,
    "lunch_fuel_share_min": 40,
    "lunch_fuel_share_max": 50,
    "trips_week": 2.45,
}

THEMES = {
    "Institutional navy": {
        "bg": "#F3F6FA", "surface": "#FFFFFF", "surface2": "#EAF0F7",
        "text": "#14263D", "muted": "#64748B", "primary": "#153B63",
        "accent": "#168A8A", "accent2": "#D18B36", "border": "#DCE4EE",
        "plot": "plotly_white",
    },
    "Sustainable teal": {
        "bg": "#F1F7F5", "surface": "#FFFFFF", "surface2": "#E5F1ED",
        "text": "#17352F", "muted": "#647B74", "primary": "#176B5B",
        "accent": "#269A83", "accent2": "#C58B3C", "border": "#D7E7E1",
        "plot": "plotly_white",
    },
    "Warm neutral": {
        "bg": "#F7F4EF", "surface": "#FFFFFF", "surface2": "#EFE8DE",
        "text": "#302A24", "muted": "#786F65", "primary": "#574536",
        "accent": "#A56B3F", "accent2": "#71856A", "border": "#E6DED2",
        "plot": "simple_white",
    },
    "Midnight": {
        "bg": "#101827", "surface": "#172235", "surface2": "#202E44",
        "text": "#E8EEF7", "muted": "#A5B3C7", "primary": "#8DB7E5",
        "accent": "#55C5B4", "accent2": "#E5B56A", "border": "#34435A",
        "plot": "plotly_dark",
    },
}

SOURCE_ROWS = [
    ["Mainly firewood, rural households", "55.8%", "2022 Somalia Integrated Household Budget Survey, as cited", "2"],
    ["Mainly firewood, nomadic households", "94.3%", "2022 Somalia Integrated Household Budget Survey, as cited", "2"],
    ["Household firewood consumption", "≈7 kg/day", "UNHCR Ethiopia, Gambella refugee camps", "3"],
    ["Load carried per trip", "≈20 kg", "UNHCR Ethiopia, Gambella refugee camps", "3"],
    ["Collection time", "500–760 hours/year", "Boerrigter estimate; WP-2026-01, equation 2", "5"],
    ["Weekly collection time", "10–15 hours/week", "Boerrigter estimate", "5"],
    ["Potential time saved", "200–380 hours/year", "Boerrigter estimate; MECS and WP-2026-01", "7"],
    ["Electric lunch cooking energy", "0.52–0.82 kWh", "MECS (2026), Somali e-Cookbook", "7"],
    ["Lunch share of fuel", "40–50%", "Boerrigter estimate", "7"],
]

REFERENCES = [
    "Ali, D.A., Mohamud, M.A. & Tuyiragize, R. (2026). Determinants of household energy choices in Somalia. International Journal of Energy Economics and Policy, 16(1).",
    "UNHCR Ethiopia. Access to energy: safeguarding refugee women and girls.",
    "Oxfam America (2011). Fleeing famine and drought in Somalia.",
    "UNFPA Somalia (2024). Gender-based violence brief, January–July 2024.",
    "ACTED & WOCCA (2018). Safety audit, Baidoa.",
    "MECS (2026). Cooking with Power: the Somali e-Cookbook.",
    "Boerrigter, W. (2026). eCooking on Somali minigrids. Dalka Capital Working Paper WP-2026-01.",
]

def metric_card(label, value, note, accent):
    st.markdown(
        f"""<div class="metric-card">
        <div class="metric-accent" style="background:{accent}"></div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
        </div>""",
        unsafe_allow_html=True,
    )

def chart_layout(fig, theme, height=370):
    fig.update_layout(
        template=theme["plot"],
        height=height,
        margin=dict(l=18, r=18, t=28, b=18),
        font=dict(family="Arial, sans-serif", color=theme["text"], size=12),
        paper_bgcolor=theme["surface"],
        plot_bgcolor=theme["surface"],
        hoverlabel=dict(font_size=12),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
    )
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(gridcolor=theme["border"], zeroline=False)
    return fig

with st.sidebar:
    st.markdown("### CLEAN COOKING")
    st.caption("SOMALIA · POLICY INTELLIGENCE")
    st.divider()
    theme_name = st.selectbox("Appearance", list(THEMES.keys()), index=0)
    theme = THEMES[theme_name]
    st.divider()
    sections = [
        "Executive overview",
        "Household energy profile",
        "Time and economic burden",
        "Clean cooking transition",
        "Gender and protection",
        "Scenario explorer",
        "Methodology and sources",
    ]
    section = st.radio("DASHBOARD SECTIONS", sections, index=0)
    st.divider()
    st.markdown("**Report attribution**")
    st.caption("Wilfred Boerrigter\nCo-founder, Dalka Capital")
    st.caption("Evidence-led briefing · Somalia")

st.markdown(
    f"""<style>
    :root {{
      --app-bg:{theme['bg']}; --surface:{theme['surface']}; --surface2:{theme['surface2']};
      --ink:{theme['text']}; --muted:{theme['muted']}; --primary:{theme['primary']};
      --accent:{theme['accent']}; --border:{theme['border']};
    }}
    .stApp {{ background:var(--app-bg); color:var(--ink); }}
    [data-testid="stHeader"] {{ background:transparent; }}
    [data-testid="stSidebar"] {{ background:var(--surface); border-right:1px solid var(--border); }}
    [data-testid="stSidebar"] * {{ color:var(--ink); }}
    .block-container {{ padding-top:2rem; padding-bottom:3rem; max-width:1440px; }}
    h1,h2,h3,h4 {{ color:var(--ink)!important; letter-spacing:-.025em; }}
    p,li,label {{ color:var(--ink); }}
    .brandline {{ color:var(--primary); font-size:.72rem; font-weight:800; letter-spacing:.16em; text-transform:uppercase; }}
    .hero {{ background:linear-gradient(115deg,var(--surface),var(--surface2)); border:1px solid var(--border);
       border-radius:18px; padding:28px 32px; margin:8px 0 22px 0; }}
    .hero h1 {{ font-size:2.15rem; line-height:1.15; margin:.45rem 0 .55rem 0; }}
    .hero p {{ color:var(--muted); font-size:1rem; max-width:900px; margin:0; }}
    .hero-tag {{ display:inline-block; padding:5px 10px; border-radius:20px; background:var(--surface2);
       color:var(--primary); font-size:.7rem; font-weight:800; letter-spacing:.08em; text-transform:uppercase; }}
    .metric-card {{ background:var(--surface); border:1px solid var(--border); border-radius:14px;
       padding:18px 18px 16px 18px; min-height:142px; position:relative; box-shadow:0 3px 12px rgba(20,38,61,.035); }}
    .metric-accent {{ height:4px; width:38px; border-radius:4px; margin-bottom:14px; }}
    .metric-label {{ color:var(--muted); font-size:.78rem; font-weight:700; letter-spacing:.035em; }}
    .metric-value {{ color:var(--ink); font-size:1.75rem; font-weight:800; margin:7px 0 4px 0; letter-spacing:-.04em; }}
    .metric-note {{ color:var(--muted); font-size:.72rem; line-height:1.4; }}
    .section-kicker {{ color:var(--accent); font-size:.72rem; font-weight:800; letter-spacing:.14em; text-transform:uppercase; }}
    .insight {{ background:var(--surface); border:1px solid var(--border); border-left:4px solid var(--accent);
       border-radius:10px; padding:15px 17px; min-height:108px; }}
    .insight strong {{ color:var(--ink); display:block; margin-bottom:5px; }}
    .insight span {{ color:var(--muted); font-size:.88rem; }}
    .source-note {{ color:var(--muted); font-size:.78rem; }}
    .footer {{ border-top:1px solid var(--border); padding-top:16px; margin-top:28px; color:var(--muted); font-size:.76rem; }}
    div[data-testid="stAlert"] {{ border-radius:12px; }}
    div[data-testid="stMetric"] {{ background:var(--surface); border:1px solid var(--border); padding:14px; border-radius:12px; }}
    .stButton>button, .stDownloadButton>button {{ border-radius:9px; font-weight:700; }}
    </style>""",
    unsafe_allow_html=True,
)

st.markdown(
    """<div class="hero">
    <div class="brandline">Somalia · Household energy · Gender · Productive time</div>
    <h1>Clean Cooking Intelligence</h1>
    <p>A policy and research briefing on the hidden time costs of firewood collection and the potential role of lunch-time electric cooking.</p>
    <div style="margin-top:16px"><span class="hero-tag">Evidence brief</span>&nbsp;&nbsp;<span class="hero-tag">Source-led estimates</span></div>
    </div>""",
    unsafe_allow_html=True,
)
st.caption("Primary report: Wilfred Boerrigter, Co-founder of Dalka Capital · Interactive presentation of the report's figures and cited evidence")

if section == "Executive overview":
    st.markdown('<div class="section-kicker">01 / Executive overview</div>', unsafe_allow_html=True)
    st.subheader("The policy question")
    st.markdown("Firewood may have no cash price at the point of collection, but the report highlights a substantial unpaid time burden and associated protection concerns. It proposes lunch-time electric cooking as a practical starting point for a clean-cooking transition, aligned with peak solar availability.")
    cols = st.columns(4)
    cards = [
        ("Annual collection time", "500–760 hrs", "Per household · report estimate", theme["primary"]),
        ("Potential time saved", "200–380 hrs", "Per household per year · estimate", theme["accent"]),
        ("Daily wood use", "≈7 kg", "Household figure from cited camp evidence", theme["accent2"]),
        ("Energy per electric lunch", "0.52–0.82 kWh", "Electric pressure cooker · MECS", theme["primary"]),
    ]
    for col, card in zip(cols, cards):
        with col: metric_card(*card)
    st.markdown("")
    left, right = st.columns([1.2, 1])
    with left:
        st.markdown("#### Firewood remains central in the cited household groups")
        df = pd.DataFrame({"Household group":["Rural","Nomadic"],"Mainly firewood (%)":[55.8,94.3]})
        fig = px.bar(df, x="Household group", y="Mainly firewood (%)", text="Mainly firewood (%)",
                     color="Household group", color_discrete_sequence=[theme["primary"],theme["accent"]], range_y=[0,110])
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside", marker_line_width=0)
        fig.update_layout(showlegend=False, yaxis_title="Households cooking mainly with firewood (%)", xaxis_title="")
        st.plotly_chart(chart_layout(fig,theme,350), use_container_width=True)
        st.markdown('<div class="source-note">Source: 2022 Somalia Integrated Household Budget Survey, as cited in the report. Urban values are not supplied.</div>', unsafe_allow_html=True)
    with right:
        st.markdown("#### What the evidence points to")
        st.markdown(f'<div class="insight"><strong>Unpriced household time</strong><span>Estimated 500–760 hours per year are spent collecting firewood per household.</span></div><br><div class="insight"><strong>Potential transition opportunity</strong><span>Moving lunch to electric cooking is estimated to save 200–380 hours annually.</span></div><br><div class="insight"><strong>Evidence must be interpreted carefully</strong><span>The report describes the figures as order-of-magnitude estimates; much supporting evidence comes from camps, not Somali villages.</span></div>', unsafe_allow_html=True)

elif section == "Household energy profile":
    st.markdown('<div class="section-kicker">02 / Household energy profile</div>', unsafe_allow_html=True)
    st.subheader("Reported reliance on firewood")
    st.markdown("The report cites the 2022 Somalia Integrated Household Budget Survey for rural and nomadic households.")
    df = pd.DataFrame({"Household group":["Rural","Nomadic"],"Mainly firewood (%)":[55.8,94.3]})
    fig = px.bar(df, x="Household group", y="Mainly firewood (%)", text="Mainly firewood (%)",
                 color="Household group", color_discrete_sequence=[theme["primary"],theme["accent"]], range_y=[0,110])
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Households cooking mainly with firewood (%)")
    st.plotly_chart(chart_layout(fig,theme,420), use_container_width=True)
    st.metric("Difference between reported groups", "38.5 percentage points", help="94.3% nomadic minus 55.8% rural.")
    st.warning("This is not a complete national fuel-mix profile. The supplied report excerpt does not quantify urban households or the use of alternative fuels.")

elif section == "Time and economic burden":
    st.markdown('<div class="section-kicker">03 / Time and economic burden</div>', unsafe_allow_html=True)
    st.subheader("The hidden time cost of firewood collection")
    st.markdown("The report estimates 500–760 hours per household each year, or approximately 10–15 hours per week.")
    cols = st.columns(3)
    for col, card in zip(cols, [
        ("Annual time", "500–760 hrs", "Per household · annual estimate", theme["primary"]),
        ("Weekly time", "10–15 hrs", "Per household · approximate", theme["accent"]),
        ("Trips per week", "2.45", "Assumption used in the report's calculation", theme["accent2"]),
    ]):
        with col: metric_card(*card)
    df = pd.DataFrame({"Estimate":["Lower estimate","Upper estimate"],"Hours per year":[500,760]})
    fig = px.bar(df, x="Estimate", y="Hours per year", text="Hours per year",
                 color="Estimate", color_discrete_sequence=[theme["accent"],theme["primary"]])
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Hours per household per year", yaxis_range=[0,850])
    st.plotly_chart(chart_layout(fig,theme,350), use_container_width=True)
    st.markdown("#### Collection context cited in the report")
    a,b = st.columns(2)
    with a: metric_card("Daily household wood use", "≈7 kg", "UNHCR Ethiopia · Gambella refugee camps", theme["accent2"])
    with b: metric_card("Load carried per trip", "≈20 kg", "UNHCR Ethiopia · Gambella refugee camps", theme["primary"])
    st.caption("The cited load and collection accounts are from refugee/camp contexts and should not be treated as nationally representative measurements.")

elif section == "Clean cooking transition":
    st.markdown('<div class="section-kicker">04 / Clean cooking transition</div>', unsafe_allow_html=True)
    st.subheader("Why the report starts with lunch")
    st.markdown("The report proposes moving only lunch to an electric pressure cooker. Lunch is described as the main Somali meal and coincides with the period when solar output peaks.")
    cols = st.columns(3)
    for col, card in zip(cols, [
        ("Potential time saved", "200–380 hrs", "Per household per year · estimate", theme["accent"]),
        ("Energy per lunch", "0.52–0.82 kWh", "Electric pressure cooker · MECS", theme["primary"]),
        ("Lunch fuel share", "40–50%", "Report estimate", theme["accent2"]),
    ]):
        with col: metric_card(*card)
    df = pd.DataFrame({"Measure":["Collection time · midpoint","Potential time saved · midpoint"],"Hours":[630,290]})
    fig = px.bar(df, x="Measure", y="Hours", text="Hours", color="Measure",
                 color_discrete_sequence=[theme["primary"],theme["accent"]])
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Hours per household per year")
    st.plotly_chart(chart_layout(fig,theme,350), use_container_width=True)
    st.info("These midpoints illustrate the order of magnitude; they are not measured before-and-after results.")
    st.markdown("**What is not quantified in the supplied report:** electricity tariffs, appliance costs, affordability, grid reliability, adoption rates and verified household-level impacts. These would be needed for an investment-grade cost-benefit assessment.")

elif section == "Gender and protection":
    st.markdown('<div class="section-kicker">05 / Gender and protection</div>', unsafe_allow_html=True)
    st.subheader("The burden is not only financial")
    st.markdown("The report states that firewood collection is unpaid and carried out almost entirely by women and girls. It also cites protection concerns associated with travelling away from home to collect firewood.")
    st.warning("The supplied evidence is qualitative and geographically specific; it does not establish a nationally representative prevalence rate.")
    st.markdown("#### Evidence cited in the report")
    items = [
        ("UNFPA Somalia · January–July 2024", "The report says risks to women and children collecting firewood were recorded in every village assessed in one Somali state."),
        ("ACTED & WOCCA · 2018", "A safety audit of 35 sites in Baidoa found related concerns."),
        ("Oxfam America · 2011", "An account from Hilaweyn camp, Dollo Ado, described a collection trip from 7 a.m. to 1 p.m., with three hours to reach the wood."),
    ]
    for title, body in items:
        st.markdown(f'<div class="insight"><strong>{title}</strong><span>{body}</span></div><br>', unsafe_allow_html=True)
    st.caption("These sources differ in date, geography and population and should not be combined into a single prevalence statistic.")

elif section == "Scenario explorer":
    st.markdown('<div class="section-kicker">06 / Scenario explorer</div>', unsafe_allow_html=True)
    st.subheader("Explore illustrative household time savings")
    st.markdown("Adjust the report-referenced ranges to explore arithmetic implications. This is a sensitivity tool, not a forecast, programme target or impact evaluation.")
    left,right = st.columns(2)
    with left:
        annual_hours = st.slider("Annual firewood collection hours", 500, 760, 630, 10)
        saved_hours = st.slider("Potential hours saved by electric lunch cooking", 200, 380, 290, 10)
    with right:
        household_count = st.number_input("Illustrative participating households", min_value=1, max_value=10000000, value=1000, step=100)
        adoption = st.slider("Assumed participation", 0, 100, 100, 5)
    if saved_hours > annual_hours:
        st.error("Potential hours saved cannot exceed the selected annual collection time.")
    else:
        participating = household_count * adoption / 100
        remaining = annual_hours - saved_hours
        reduction = saved_hours / annual_hours * 100
        cols = st.columns(4)
        vals = [
            ("Hours saved / household", f"{saved_hours:,.0f}", "Scenario input", theme["accent"]),
            ("Time reduction", f"{reduction:.1f}%", "Share of selected collection time", theme["primary"]),
            ("Remaining hours", f"{remaining:,.0f}", "Per household per year", theme["accent2"]),
            ("Aggregate hours saved", f"{saved_hours*participating:,.0f}", "Across assumed participating households", theme["primary"]),
        ]
        for col, card in zip(cols, vals):
            with col: metric_card(*card)
        scenario = pd.DataFrame({
            "Category":["Current collection time","Potential time saved","Remaining collection time"],
            "Hours per household":[annual_hours,saved_hours,remaining],
        })
        fig = px.bar(scenario, x="Category", y="Hours per household", text="Hours per household",
                     color="Category", color_discrete_sequence=[theme["primary"],theme["accent"],theme["accent2"]])
        fig.update_traces(textposition="outside")
        fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Hours per household per year")
        st.plotly_chart(chart_layout(fig,theme,360), use_container_width=True)
        st.download_button("Download scenario data (CSV)", scenario.to_csv(index=False).encode("utf-8"),
                           "clean_cooking_scenario.csv", "text/csv")
        st.caption("Aggregate result = selected hours saved × illustrative household count × assumed participation. Household count and participation are user-defined assumptions, not source data.")

else:
    st.markdown('<div class="section-kicker">07 / Methodology and sources</div>', unsafe_allow_html=True)
    st.subheader("How the annual time estimate is constructed")
    st.latex(r"2.45\ trips/week \times 4\text{–}6\ hours/trip \times 52\ weeks/year")
    st.markdown("This calculation gives 509.6–764.4 hours per year, rounded in the report to 500–760 hours.")
    source_df = pd.DataFrame(SOURCE_ROWS, columns=["Indicator","Reported value","Source / note","PDF page"])
    st.dataframe(source_df, use_container_width=True, hide_index=True)
    st.download_button("Download source indicator register (CSV)", source_df.to_csv(index=False).encode("utf-8"),
                       "clean_cooking_source_register.csv", "text/csv")
    st.markdown("#### References listed in the report")
    for ref in REFERENCES:
        st.markdown(f"- {ref}")
    st.markdown("#### Interpretation notes")
    st.markdown("- The report describes the figures as order-of-magnitude estimates; much supporting evidence comes from camps rather than Somali villages.\n- Survey percentages are reported for rural and nomadic households only; this is not a full national breakdown.\n- The supplied PDF does not include raw household records, district-level observations or the calculation workbook.\n- Scenario totals depend on user-entered household counts and participation assumptions.\n- Bibliographic details should be checked against original publications before formal citation.")

st.markdown(
    f"""<div class="footer">
    <strong>Clean Cooking Intelligence · Somalia</strong><br>
    Based on Wilfred Boerrigter's <em>Clean Cooking · Somalia</em> report and the references listed therein.
    This dashboard is an independent presentation of source material for policy discussion; it is not an official publication or endorsement by the World Bank, IMF, or any other institution.
    <br><br>Appearance selected: {theme_name} · Figures are source-derived unless explicitly labelled as illustrative scenario assumptions.
    </div>""",
    unsafe_allow_html=True,
)
