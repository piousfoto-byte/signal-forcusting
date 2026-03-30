# Forex Trading Signal AI Agent - Specification

## 1. Project Overview

**Project Name:** ForexSignalAI  
**Type:** Streamlit Web Application with AI Chatbot  
**Core Functionality:** An AI-powered forex trading signal generator with interactive chatbot interface that provides buy/sell signals, market analysis, and trading recommendations for major currency pairs.  
**Target Users:** Forex traders seeking automated signal generation and market insights.

---

## 2. UI/UX Specification

### Layout Structure

**Page Configuration:**
- Single page application with sidebar navigation
- Wide layout mode (fluid container)
- Page title: "ForexSignalAI - Smart Trading Signals"

**Sections:**
1. **Header** - Logo, title, and live market status
2. **Main Content Area** - Split into:
   - Chat interface (left/main)
   - Signal panel (right sidebar on desktop, collapsible on mobile)
3. **Footer** - Disclaimer and risk warning

### Visual Design

**Color Palette:**
- Background: `#0D1117` (dark navy)
- Card Background: `#161B22` (slightly lighter navy)
- Primary Accent: `#00D4AA` (teal/mint green - for buy signals)
- Secondary Accent: `#FF6B6B` (coral red - for sell signals)
- Neutral: `#8B949E` (muted gray)
- Text Primary: `#F0F6FC` (off-white)
- Text Secondary: `#8B949E` (muted gray)
- Border: `#30363D` (subtle dark gray)

**Typography:**
- Font Family: "JetBrains Mono" for numbers/signals, "Inter" for text
- Headings: 24px bold
- Body: 14px regular
- Signal Numbers: 18px bold monospace

**Spacing:**
- Container padding: 20px
- Card padding: 16px
- Element gap: 12px

**Visual Effects:**
- Cards with subtle glow on hover
- Smooth transitions (0.3s ease)
- Pulse animation for live signals
- Gradient accents on buttons

### Components

1. **Chat Messages**
   - User messages: Right-aligned, `#1F2937` background
   - Bot messages: Left-aligned, `#161B22` background with accent border
   - Timestamp display
   - Signal badges (BUY/SELL/NEUTRAL)

2. **Signal Card**
   - Currency pair display (e.g., EUR/USD)
   - Signal type (BUY/SELL)
   - Entry price, Take Profit, Stop Loss
   - Confidence percentage
   - Timeframe indicator

3. **Input Field**
   - Text input with placeholder "Ask about forex pairs..."
   - Send button with icon

4. **Sidebar**
   - Current signals list
   - Quick action buttons
   - Settings toggle

---

## 3. Functionality Specification

### Core Features

1. **AI Chatbot**
   - Natural language queries about forex pairs
   - Ask for signals on specific pairs (EUR/USD, GBP/USD, USD/JPY, etc.)
   - Ask about market conditions
   - Explain trading signals

2. **Signal Generation**
   - Generate trading signals for major pairs:
     - EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CHF, USD/CAD
   - Include: Entry price, Take Profit, Stop Loss
   - Confidence score (0-100%)
   - Timeframe (H1, H4, D1)

3. **Market Analysis**
   - Current price display
   - Support/Resistance levels
   - Trend direction
   - Volatility indicator

4. **Interactive UI**
   - Clear chat history
   - Copy signals to clipboard
   - Download signals as CSV

### User Interactions

- Type query in chat input
- Click send or press Enter to submit
- Click signal card to get detailed analysis
- Toggle sidebar for quick signals

### Data Handling

- Simulated real-time price data (for demo purposes)
- Chat history stored in session state
- Signals generated using technical analysis logic

### Edge Cases

- Invalid currency pair query → Suggest valid pairs
- Empty input → Show helpful prompt
- Error in signal generation → Graceful error message

---

## 4. Acceptance Criteria

1. ✅ Streamlit app launches without errors
2. ✅ Chat interface accepts user input and displays responses
3. ✅ Signal generation works for all major currency pairs
4. ✅ Visual design matches color palette specification
5. ✅ Responsive layout works on desktop and mobile
6. ✅ All buttons and interactions function correctly
7. ✅ Risk disclaimer is visible
8. ✅ No console errors on page load
