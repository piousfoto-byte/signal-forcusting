import streamlit as st
import random
import pandas as pd
from datetime import datetime
import time

st.set_page_config(
    page_title="ForexSignalAI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

MAJOR_PAIRS = {
    "EUR/USD": {"base": 1.0850, "volatility": 0.0012},
    "GBP/USD": {"base": 1.2650, "volatility": 0.0015},
    "USD/JPY": {"base": 149.50, "volatility": 0.008},
    "AUD/USD": {"base": 0.6580, "volatility": 0.0009},
    "USD/CHF": {"base": 0.8820, "volatility": 0.0007},
    "USD/CAD": {"base": 1.3580, "volatility": 0.0008},
    "EUR/GBP": {"base": 0.8580, "volatility": 0.0006},
    "EUR/JPY": {"base": 162.20, "volatility": 0.010},
}

SIGNAL_TYPES = ["BUY", "SELL", "NEUTRAL"]
TIMEFRAMES = ["H1", "H4", "D1"]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "current_signals" not in st.session_state:
    st.session_state.current_signals = []

def get_current_price(pair):
    if pair in MAJOR_PAIRS:
        base = MAJOR_PAIRS[pair]["base"]
        vol = MAJOR_PAIRS[pair]["volatility"]
        return round(base + random.uniform(-vol, vol), 4) if base > 100 else round(base + random.uniform(-vol, vol), 5)
    return None

def generate_signal(pair):
    if pair not in MAJOR_PAIRS:
        return None
    
    signal_type = random.choice(SIGNAL_TYPES)
    current_price = get_current_price(pair)
    spread = MAJOR_PAIRS[pair]["volatility"] * 10
    
    if signal_type == "BUY":
        entry = round(current_price + spread, 5)
        tp = round(entry + (entry * 0.005), 5)
        sl = round(entry - (entry * 0.003), 5)
    elif signal_type == "SELL":
        entry = round(current_price - spread, 5)
        tp = round(entry - (entry * 0.005), 5)
        sl = round(entry + (entry * 0.003), 5)
    else:
        entry = current_price
        tp = round(entry + (entry * 0.002), 5)
        sl = round(entry - (entry * 0.002), 5)
    
    return {
        "pair": pair,
        "type": signal_type,
        "entry": entry,
        "tp": tp,
        "sl": sl,
        "confidence": random.randint(65, 95),
        "timeframe": random.choice(TIMEFRAMES),
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

def analyze_market(pair):
    signal = generate_signal(pair)
    trend = random.choice(["Bullish", "Bearish", "Neutral"])
    volatility = random.choice(["Low", "Medium", "High"])
    
    base = MAJOR_PAIRS[pair]["base"]
    vol = MAJOR_PAIRS[pair]["volatility"]
    
    return {
        "pair": pair,
        "current_price": get_current_price(pair),
        "trend": trend,
        "volatility": volatility,
        "support": round(base - (base * vol * 3), 5),
        "resistance": round(base + (base * vol * 3), 5),
        "signal": signal
    }

def process_message(message):
    message_lower = message.lower()
    response = ""
    
    for pair in MAJOR_PAIRS:
        if pair.replace("/", "").lower() in message_lower or pair.replace("/", " ").lower() in message_lower:
            analysis = analyze_market(pair)
            st.session_state.current_signals = [analysis["signal"]]
            
            response = f"**📊 Analysis for {pair}**\n\n"
            response += f"**Current Price:** {analysis['current_price']}\n"
            response += f"**Trend:** {analysis['trend']}\n"
            response += f"**Volatility:** {analysis['volatility']}\n"
            response += f"**Support:** {analysis['support']}\n"
            response += f"**Resistance:** {analysis['resistance']}\n\n"
            
            sig = analysis["signal"]
            emoji = "🟢" if sig["type"] == "BUY" else ("🔴" if sig["type"] == "SELL" else "⚪")
            response += f"**Signal:** {emoji} **{sig['type']}**\n"
            response += f"- Entry: {sig['entry']}\n"
            response += f"- Take Profit: {sig['tp']}\n"
            response += f"- Stop Loss: {sig['sl']}\n"
            response += f"- Confidence: {sig['confidence']}%\n"
            response += f"- Timeframe: {sig['timeframe']}"
            return response
    
    if any(word in message_lower for word in ["hello", "hi", "hey", "start"]):
        return "👋 Hello! I'm your Forex Trading AI Assistant. Ask me about any major currency pair (e.g., EUR/USD, GBP/USD, USD/JPY) to get trading signals and market analysis!"
    
    elif "all" in message_lower and "signal" in message_lower:
        signals = []
        for pair in MAJOR_PAIRS:
            signals.append(generate_signal(pair))
        st.session_state.current_signals = signals
        
        response = "📈 **All Trading Signals**\n\n"
        for sig in signals:
            emoji = "🟢" if sig["type"] == "BUY" else ("🔴" if sig["type"] == "SELL" else "⚪")
            response += f"{emoji} **{sig['pair']}:** {sig['type']} @ {sig['entry']} | TP: {sig['tp']} | SL: {sig['sl']} | {sig['confidence']}%\n"
        return response
    
    elif "help" in message_lower:
        return "💡 **How to use me:**\n\n- Ask for a specific pair: 'What's the signal for EUR/USD?'\n- Get all signals: 'Show me all signals'\n- Ask about analysis: 'Analyze GBP/USD'\n- I support: EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CHF, USD/CAD, EUR/GBP, EUR/JPY"
    
    else:
        return "🤔 I didn't understand that. Try asking about a currency pair like 'EUR/USD signal' or type 'help' for more options."

def add_message(role, content):
    st.session_state.chat_history.append({
        "role": role,
        "content": content,
        "timestamp": datetime.now().strftime("%H:%M")
    })

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');

.stApp {
    background: #0D1117;
    font-family: 'Inter', sans-serif;
}

.main-header {
    background: linear-gradient(135deg, #161B22 0%, #1F2937 100%);
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 20px;
    border: 1px solid #30363D;
}

.main-header h1 {
    color: #F0F6FC;
    font-size: 28px;
    margin: 0;
    display: flex;
    align-items: center;
    gap: 12px;
}

.main-header p {
    color: #8B949E;
    margin: 8px 0 0 0;
}

.chat-container {
    background: #161B22;
    border-radius: 16px;
    padding: 20px;
    border: 1px solid #30363D;
    min-height: 400px;
    max-height: 500px;
    overflow-y: auto;
}

.chat-message {
    padding: 12px 16px;
    border-radius: 12px;
    margin-bottom: 12px;
    animation: fadeIn 0.3s ease;
}

.chat-message.user {
    background: #1F2937;
    margin-left: 60px;
    border: 1px solid #374151;
}

.chat-message.bot {
    background: #161B22;
    margin-right: 60px;
    border-left: 3px solid #00D4AA;
}

.chat-message .timestamp {
    font-size: 10px;
    color: #6B7280;
    margin-top: 4px;
}

.signal-card {
    background: linear-gradient(135deg, #1F2937 0%, #161B22 100%);
    border-radius: 12px;
    padding: 16px;
    margin: 8px 0;
    border: 1px solid #30363D;
    transition: all 0.3s ease;
}

.signal-card:hover {
    border-color: #00D4AA;
    box-shadow: 0 0 20px rgba(0, 212, 170, 0.1);
    transform: translateY(-2px);
}

.signal-card.buy {
    border-left: 4px solid #00D4AA;
}

.signal-card.sell {
    border-left: 4px solid #FF6B6B;
}

.signal-card.neutral {
    border-left: 4px solid #8B949E;
}

.signal-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-weight: 600;
    font-size: 12px;
    font-family: 'JetBrains Mono', monospace;
}

.signal-badge.buy {
    background: rgba(0, 212, 170, 0.2);
    color: #00D4AA;
}

.signal-badge.sell {
    background: rgba(255, 107, 107, 0.2);
    color: #FF6B6B;
}

.signal-badge.neutral {
    background: rgba(139, 148, 158, 0.2);
    color: #8B949E;
}

.stTextInput > div > div > input {
    background: #1F2937;
    border: 1px solid #30363D;
    color: #F0F6FC;
    border-radius: 8px;
    padding: 12px 16px;
}

.stTextInput > div > div > input:focus {
    border-color: #00D4AA;
    box-shadow: 0 0 0 2px rgba(0, 212, 170, 0.2);
}

.stButton > button {
    background: linear-gradient(135deg, #00D4AA 0%, #00B894 100%);
    color: #0D1117;
    border: none;
    border-radius: 8px;
    padding: 12px 24px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 20px rgba(0, 212, 170, 0.4);
}

.sidebar-content {
    background: #161B22;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #30363D;
}

.price-display {
    font-family: 'JetBrains Mono', monospace;
    font-size: 24px;
    font-weight: 700;
    color: #F0F6FC;
}

.confidence-bar {
    height: 8px;
    background: #30363D;
    border-radius: 4px;
    overflow: hidden;
    margin-top: 8px;
}

.confidence-fill {
    height: 100%;
    border-radius: 4px;
    transition: width 0.5s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.6; }
}

.live-indicator {
    display: inline-block;
    width: 8px;
    height: 8px;
    background: #00D4AA;
    border-radius: 50%;
    animation: pulse 2s infinite;
    margin-right: 8px;
}

.disclaimer {
    background: rgba(255, 107, 107, 0.1);
    border: 1px solid rgba(255, 107, 107, 0.3);
    border-radius: 8px;
    padding: 12px;
    margin-top: 20px;
    font-size: 12px;
    color: #FF6B6B;
}

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #161B22;
}

::-webkit-scrollbar-thumb {
    background: #30363D;
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: #484F58;
}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("""
    <div class="main-header">
        <h1>📈 ForexSignalAI</h1>
        <p><span class="live-indicator"></span>AI-Powered Trading Signals & Market Analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    chat_container = st.container()
    
    with chat_container:
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        
        for msg in st.session_state.chat_history:
            role_class = "user" if msg["role"] == "user" else "bot"
            st.markdown(f'''
            <div class="chat-message {role_class}">
                {msg["content"]}
                <div class="timestamp">{msg["timestamp"]}</div>
            </div>
            ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with st.form(key="chat_form", clear_on_submit=True):
        col_input, col_btn = st.columns([5, 1])
        with col_input:
            user_input = st.text_input("chat_input", placeholder="Ask about forex pairs...", key="user_input")
        with col_btn:
            submit_btn = st.form_submit_button("Send ➤")
    
    if submit_btn and user_input.strip():
        add_message("user", user_input)
        with st.spinner("Analyzing markets..."):
            time.sleep(0.5)
            response = process_message(user_input)
        add_message("bot", response)
        st.rerun()

with col2:
    st.markdown("### 📊 Active Signals")
    
    if not st.session_state.current_signals:
        for pair in ["EUR/USD", "GBP/USD", "USD/JPY"]:
            sig = generate_signal(pair)
            st.session_state.current_signals.append(sig)
    
    for sig in st.session_state.current_signals[:5]:
        signal_class = sig["type"].lower()
        badge_class = sig["type"].lower()
        
        st.markdown(f'''
        <div class="signal-card {signal_class}">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                <span style="font-weight: 600; color: #F0F6FC; font-size: 16px;">{sig["pair"]}</span>
                <span class="signal-badge {badge_class}">{sig["type"]}</span>
            </div>
            <div style="font-family: 'JetBrains Mono', monospace; font-size: 13px; color: #8B949E;">
                <div style="display: flex; justify-content: space-between;">
                    <span>Entry:</span>
                    <span style="color: #F0F6FC;">{sig["entry"]}</span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span>TP:</span>
                    <span style="color: #00D4AA;">{sig["tp"]}</span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span>SL:</span>
                    <span style="color: #FF6B6B;">{sig["sl"]}</span>
                </div>
            </div>
            <div class="confidence-bar">
                <div class="confidence-fill" style="width: {sig["confidence"]}%; background: {'#00D4AA' if sig['type']=='BUY' else ('#FF6B6B' if sig['type']=='SELL' else '#8B949E')};"></div>
            </div>
            <div style="display: flex; justify-content: space-between; margin-top: 8px; font-size: 11px; color: #8B949E;">
                <span>Confidence: {sig["confidence"]}%</span>
                <span>{sig["timeframe"]}</span>
            </div>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown("---")
    
    if st.button("🔄 Refresh Signals", use_container_width=True):
        st.session_state.current_signals = []
        st.rerun()
    
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

st.markdown("""
<div class="disclaimer">
    ⚠️ <strong>RISK DISCLAIMER:</strong> Trading forex involves substantial risk. Past performance does not guarantee future results. 
    This AI provides signals for informational purposes only. Always conduct your own analysis and manage risk properly.
</div>
""", unsafe_allow_html=True)
