# Clean Cooking Intelligence – Somalia

An interactive policy and research dashboard based on Wilfred Boerrigter's *Clean Cooking · Somalia* report (Co-founder, Dalka Capital). The application presents the report's figures, estimates and cited evidence in a structured briefing format.

## Dashboard features

- Five-minute guided briefing that communicates the report's core argument in five steps
- Evidence exploration, time burden, gender and protection, lunch-time electric cooking, scenario analysis and methodology
- Household firewood-use profile
- Annual and weekly time-burden estimates
- Lunch-time electric cooking transition evidence
- Gender and protection context
- Interactive, clearly labelled scenario explorer
- Methodology, source register and CSV downloads
- Unified visual system combining institutional policy presentation, research-first evidence communication, and clean-energy transition styling
- Four selectable appearance themes: Institutional policy briefing, Research evidence-first, Energy transition sustainability, and Midnight presentation
- Consistent KPI cards, chart typography, spacing, colour hierarchy, source register, and downloadable evidence data

## Design system\n\nThe default Institutional theme is designed for formal policy and donor briefings. The Research theme emphasizes editorial clarity and source traceability. The Energy Transition theme uses a sustainability-led palette for clean-cooking and energy discussions. Midnight is available for presentation environments. All themes share the same information hierarchy and chart styling; changing appearance does not alter the underlying evidence or calculations.\n\n## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Connect GitHub at https://share.streamlit.io/.
2. Select this repository and the `main` branch.
3. Set the app file to `app.py`.
4. Deploy. Subsequent commits to `main` should trigger app updates through Streamlit Community Cloud.

## Attribution and evidence limitations

Primary report: Wilfred Boerrigter, *Clean Cooking · Somalia* (Dalka Capital). Additional references listed in the report include Ali, Mohamud & Tuyiragize (2026), UNHCR Ethiopia, Oxfam America (2011), UNFPA Somalia (2024), ACTED & WOCCA (2018), MECS (2026), and Boerrigter's working paper WP-2026-01.

Values are transcribed from the supplied report and its cited-source descriptions. This repository does not include underlying household microdata or district-level observations. The report explicitly cautions that the figures are order-of-magnitude estimates and that much supporting evidence comes from camps rather than Somali villages. The scenario explorer is illustrative, not a forecast or impact evaluation. Bibliographic details should be checked against original publications before formal citation.

Annual firewood collection estimate: 2.45 trips/week × 4–6 hours/trip × 52 weeks/year = 509.6–764.4 hours/year, rounded in the report to 500–760 hours/year.

## Institutional use

The visual presentation is designed for policy dialogue and stakeholder briefings. It is not an official publication or endorsement by the World Bank, IMF, or any other institution.
