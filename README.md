# Clean Cooking Intelligence – Somalia

An interactive Streamlit policy and research dashboard based on Wilfred Boerrigter’s *Clean Cooking · Somalia* report (Co-founder, Dalka Capital). It restructures the report’s figures, estimates and cited evidence into an accessible analytical interface.

## Run locally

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
3. Set the app file to `app.py` and deploy.

## Attribution and evidence limits

Primary report: Wilfred Boerrigter, *Clean Cooking · Somalia* (Dalka Capital). Other references listed in the report are Ali, Mohamud & Tuyiragize (2026), UNHCR Ethiopia, Oxfam America (2011), UNFPA Somalia (2024), ACTED & WOCCA (2018), MECS (2026), and Boerrigter’s working paper WP-2026-01.

Values are transcribed from the supplied report and its cited-source descriptions; this repository does not include underlying household-level microdata or district-level observations. The report explicitly cautions that the estimates are order-of-magnitude only and that much supporting evidence comes from camps rather than Somali villages. The interactive scenario is illustrative, not measured impact. Bibliographic details should be checked against original publications before formal citation.

Annual firewood collection estimate: 2.45 trips/week × 4–6 hours/trip × 52 weeks/year = 509.6–764.4 hours/year, rounded in the report to 500–760 hours/year.
