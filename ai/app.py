import streamlit as st
import yfinance as yf
import pandas_ta as ta

# পেজ সেটআপ
st.set_page_config(page_title="Gold AI Signal", page_icon="💰")

st.title("🌟 Gold Trading AI Assistant")
st.write("XAU/USD লাইভ মার্কেট এনালাইসিস")

# গোল্ড ডাটা ফাংশন
def get_gold_data():
    # GC=F হলো গোল্ডের আন্তর্জাতিক সিম্বল
    df = yf.download(tickers='GC=F', period='2d', interval='15m')
    return df

try:
    data = get_gold_data()
    
    if not data.empty:
        # টেকনিক্যাল ইনডিকেটর
        data['RSI'] = ta.rsi(data['Close'], length=14)
        
        last_price = round(float(data.iloc[-1]['Close']), 2)
        last_rsi = round(float(data.iloc[-1]['RSI']), 2)

        # ডিসপ্লে
        st.metric(label="Current Gold Price", value=f"${last_price}")
        st.write(f"**RSI Indicator:** {last_rsi}")

        st.divider()

        # এআই ডিসিশন বা সিগন্যাল
        st.subheader("📢 AI Trading Recommendation:")
        
        if last_rsi < 30:
            st.success("🚀 **BUY SIGNAL!** গোল্ড এখন অনেক সস্তা। দাম বাড়ার সম্ভাবনা বেশি।")
            st.balloons() # স্ক্রিনে আনন্দ উদযাপনের এনিমেশন হবে
        elif last_rsi > 70:
            st.error("📉 **SELL SIGNAL!** গোল্ড এখন অনেক দামী। দাম কমার সম্ভাবনা বেশি।")
        else:
            st.warning("⚖️ **NEUTRAL.** এখন কিনবেন না বা বেচবেন না। সঠিক সময়ের জন্য অপেক্ষা করুন।")

    else:
        st.error("ডাটা পাওয়া যাচ্ছে না। কিছুক্ষণ পর চেষ্টা করুন।")

except Exception as e:
    st.error(f"Error: {e}")

st.caption("সতর্কতা: এটি একটি এআই টুল। ট্রেড করার আগে অবশ্যই নিজের রিস্ক ম্যানেজমেন্ট চেক করুন।")