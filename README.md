# Stock AI Bookie

Streamlit calculator for estimating a Zerodha Kite OCO GTT target price after delivery charges, STT, GST, stamp duty, SEBI turnover fees, and DP charges.

## Run Locally

```powershell
pip install -r requirements.txt
streamlit run app.py
```

## Host Online for Free with Streamlit Community Cloud

1. Create a private GitHub repository named `stock-ai-bookie`.
2. Upload these files to the repository:
   - `app.py`
   - `requirements.txt`
   - `README.md`
3. Go to [share.streamlit.io](https://share.streamlit.io/).
4. Sign in with GitHub.
5. Click **New app**.
6. Select the repository, branch, and `app.py` as the main file.
7. Click **Deploy**.
8. Copy the live Streamlit URL after deployment.

## Android App Wrapper Settings

Use WebintoApp, Median.co, or another trusted web-to-app wrapper after the Streamlit URL is live.

Recommended configuration:

- App Name: `Stock AI Bookie`
- Developer Name: `SAMEER.M advocate, trichy`
- Website URL: your live Streamlit URL
- Package Name: `com.sameerm.stockaibookie`
- Orientation: portrait
- Internet Permission: enabled
- Output Format: `.aab` for Play Store, `.apk` for direct install/testing

The wrapper service will generate the Android package after your web app is online.
