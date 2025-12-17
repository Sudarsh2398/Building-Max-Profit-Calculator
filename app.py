import streamlit as st
import pandas as pd
# Building configuration
BUILDINGS = {
    "T": {"name": "Theatre", "time": 5, "earn": 1500, "color": "#8B5CF6"},
    "P": {"name": "Pub", "time": 4, "earn": 1000, "color": "#F59E0B"},
    "C": {"name": "Commercial Park", "time": 10, "earn": 2000, "color": "#10B981"},
}

def max_profit(n):
    dp = [0] * (n + 1)
    choice = [None] * (n + 1)

    for t in range(n - 1, -1, -1):
        best_profit = -1
        best_choice = None

        for b, info in BUILDINGS.items():
            build_time = info["time"]
            earn_rate = info["earn"]

            finish = t + build_time
            if finish > n:
                continue

            earn_now = (n - finish) * earn_rate
            total_profit = earn_now + dp[finish]

            if total_profit > best_profit:
                best_profit = total_profit
                best_choice = b

        dp[t] = best_profit
        choice[t] = best_choice

    t = 0
    counts = {"T": 0, "P": 0, "C": 0}

    while t < n and choice[t] is not None:
        b = choice[t]
        counts[b] += 1
        t += BUILDINGS[b]["time"]

    return dp[0], counts

# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: white;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .building-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 10px 0;
        border-left: 4px solid;
    }
    h1 {
        color: #1f2937;
        font-weight: 600;
    }
    h2, h3 {
        color: #374151;
    }
</style>
""", unsafe_allow_html=True)

# Page config
st.set_page_config(page_title="Building Profit Calculator", layout="wide")

st.title("Building Profit Calculator")
st.markdown("*Optimize your construction strategy for maximum profitability*")

# Sidebar
with st.sidebar:
    st.markdown("### Settings")
    n = st.number_input("Enter Time Units:", min_value=1, max_value=100, value=20, step=1)
    
    st.markdown("---")
    
    st.markdown("### Building Information")
    for key, val in BUILDINGS.items():
        st.markdown(f"""
        <div style="background: {val['color']}15; padding: 12px; border-radius: 8px; 
                    margin: 8px 0; border-left: 3px solid {val['color']};">
            <div style="font-size: 16px;"><strong>{val['name']}</strong></div>
            <div style="color: #6b7280; font-size: 14px; margin-top: 5px;">
                Build Time: {val['time']} units | Earn Rate: ${val['earn']}/unit
            </div>
        </div>
        """, unsafe_allow_html=True)

if n:
    earnings, counts = max_profit(n)
    
    # Main metrics with colors
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 20px; border-radius: 10px; text-align: center; color: white;">
            <div style="font-size: 14px; opacity: 0.9;">Total Earnings</div>
            <div style="font-size: 32px; font-weight: bold; margin-top: 8px;">${earnings:,}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style="background: {BUILDINGS['T']['color']}; 
                    padding: 20px; border-radius: 10px; text-align: center; color: white;">
            <div style="font-size: 14px; opacity: 0.9;">Theatres</div>
            <div style="font-size: 32px; font-weight: bold; margin-top: 8px;">{counts['T']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div style="background: {BUILDINGS['P']['color']}; 
                    padding: 20px; border-radius: 10px; text-align: center; color: white;">
            <div style="font-size: 14px; opacity: 0.9;">Pubs</div>
            <div style="font-size: 32px; font-weight: bold; margin-top: 8px;">{counts['P']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div style="background: {BUILDINGS['C']['color']}; 
                    padding: 20px; border-radius: 10px; text-align: center; color: white;">
            <div style="font-size: 14px; opacity: 0.9;">Parks</div>
            <div style="font-size: 32px; font-weight: bold; margin-top: 8px;">{counts['C']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Detailed breakdown
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("### Construction Breakdown")
        
        building_data = []
        for key in ['T', 'P', 'C']:
            if counts[key] > 0:
                info = BUILDINGS[key]
                total_time = counts[key] * info['time']
                building_data.append({
                    "Building": info['name'],
                    "Quantity": counts[key],
                    "Time Required": f"{total_time} units",
                    "Earn Rate": f"${info['earn']}/unit"
                })
        
        if building_data:
            df = pd.DataFrame(building_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No buildings constructed for this time period")
    
    with col_right:
        st.markdown("### Statistics")
        
        total_buildings = sum(counts.values())
        time_used = sum(counts[k] * BUILDINGS[k]['time'] for k in counts)
        
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
            <div style="margin: 10px 0;">
                <strong>Total Buildings:</strong> {total_buildings}
            </div>
            <div style="margin: 10px 0;">
                <strong>Time Used:</strong> {time_used}/{n} units
            </div>
            <div style="margin: 10px 0;">
                <strong>Time Remaining:</strong> {n - time_used} units
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        progress_pct = time_used / n if n > 0 else 0
        st.progress(progress_pct)
        st.caption(f"{int(progress_pct * 100)}% of time utilized")