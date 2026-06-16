import streamlit as st
import time

# 1. Page Configuration
st.set_page_config(
    page_title="The Mentor's Gauntlet | UMK",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Secure Token Initialization
# Pulls directly from Streamlit Advanced Secrets. Falls back to default for local testing.
SECURE_TOKEN = st.secrets.get("ACCESS_TOKEN", "UMK_EDUPRENEUR_2026")

# 3. Game Session State Architecture
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "current_level" not in st.session_state:
    st.session_state.current_level = 1  # Level 1: Kitchen Trap, Level 2: LumiGlow, Level 3: Win
if "game_score" not in st.session_state:
    st.session_state.game_score = 0
if "revenue_status" not in st.session_state:
    st.session_state.revenue_status = "RM 1,000 - RM 5,000 /mo"
if "time_allocation" not in st.session_state:
    st.session_state.time_allocation = "90% Manual Logistics / 10% Marketing"
if "burnout_risk" not in st.session_state:
    st.session_state.burnout_risk = "High"
if "last_action_time" not in st.session_state:
    st.session_state.last_action_time = 0.0

# --- SECURITY ACCESS LAYER GATEWAY ---
if not st.session_state.authenticated:
    st.title("🔒 Security Access Layer")
    st.subheader("The Mentor's Gauntlet: Transitioning to Digital Growth Advisors")
    st.caption("Universiti Malaysia Kelantan — Al-Driven Digital Scaffolding Framework")
    
    st.divider()
    
    # Input field utilizing password masking
    input_token = st.text_input("Enter Advisor Authentication Token:", type="password")
    
    if st.button("Authenticate Session", use_container_width=True):
        if input_token == SECURE_TOKEN:
            st.session_state.authenticated = True
            st.success("Session authenticated successfully.")
            time.sleep(0.5)
            st.rerun()
        else:
            st.error("Access Denied: Invalid Advisor Token.")

# --- ACTIVE INTERACTIVE GAMEPLAY INTERFACE ---
else:
    st.title("🎯 The Mentor's Gauntlet")
    st.caption("Operating System: Al-Driven Student Enterprise Architecture v1.2")
    
    # Sidebar control center to reset game context safely
    with st.sidebar:
        st.header("🔄 Game Controller")
        if st.button("Reset Simulation State"):
            st.session_state.current_level = 1
            st.session_state.game_score = 0
            st.session_state.revenue_status = "RM 1,000 - RM 5,000 /mo"
            st.session_state.time_allocation = "90% Manual Logistics / 10% Marketing"
            st.session_state.burnout_risk = "High"
            st.rerun()

    # DYNAMIC TELEMETRY LAYER
    st.markdown("### 📊 Telemetry Layer Dashboard")
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    
    with metric_col1:
        st.metric(label="Current Level Location", value=f"Stage {st.session_state.current_level} / 2")
    with metric_col2:
        st.metric(label="Student Revenue Status", value=st.session_state.revenue_status)
    with metric_col3:
        st.metric(label="Founder Time Split", value=st.session_state.time_allocation)
    with metric_col4:
        st.metric(label="Advisor Score Engine", value=f"{st.session_state.game_score} PTS")
        
    st.divider()

    # 🎮 SIMULATION LEVEL 1: THE HOME KITCHEN TRAP
    if st.session_state.current_level == 1:
        st.subheader("🔍 Simulation 1: The Home Kitchen Trap")
        st.warning("**Subject Profile:** Rural Kelantan Solo Edupreneur selling Traditional Crafts (Wau/Batik) & Homemade Sambal.")
        
        st.info(
            "**Critical Diagnostic:** Student is stuck in Survival Mode. "
            "They are spending 90% of their production lifecycle manual laboring over packing and logistics, leaving only 10% for scalable brand building."
        )
        
        # Scenario Decisions Array Matrix
        level_1_choice = st.radio(
            "As their Digital Growth Advisor, how do you fix this asset blockage?",
            [
                "Option A: Advise taking an unproductive high-interest loan to scale manual raw material inventory and hire family.",
                "Option B: Advise shutting down operational elements completely to protect final year university examination scores.",
                "Option C: Advise pausing production to establish a Digital Twin using Canva Magic Edit, WhatsApp Automation bots, and Nano-influencers."
            ]
        )
        
        if st.button("Commit Advisory Decision", use_container_width=True):
            # Basic Anti-Automation/Spam Check 
            current_time = time.time()
            if current_time - st.session_state.last_action_time < 1.0:
                st.warning("Rate limit flag: Slow down and re-verify your dataset parameters.")
            else:
                st.session_state.last_action_time = current_time
                
                if level_1_choice is None:
                    st.error("You must make an active decision selection before processing calculations.")
                elif "Option C" in level_1_choice:
                    st.session_state.game_score += 100
                    st.session_state.revenue_status = "RM 5,000 - RM 10,000 /mo"
                    st.session_state.time_allocation = "20% Automations / 80% Niche Marketing"
                    st.session_state.current_level = 2
                    st.success("🎉 PATHWAY CRACKED! Digital twins and low-data automation channels successfully cleared logistics latency blocks! Advancing to Stage 2...")
                    time.sleep(2.5)
                    st.rerun()
                elif "Option A" in level_1_choice:
                    st.error("❌ OVERHEAD LIQUIDITY FAILURE: Student venture suffered high overhead debt collapse. Capital dried with zero scalability gains.")
                elif "Option B" in level_1_choice:
                    st.error("❌ MANDATE TERMINATION: Mission aborted. Failed the UMK Job-Creator educational mandate.")

    # 🎮 SIMULATION LEVEL 2: THE LUMIGLOW SCALING LADDER
    elif st.session_state.current_level == 2:
        st.subheader("🔍 Simulation 2: The LumiGlow Scaling Ladder (The 24x Multiplier)")
        st.warning("**Subject Profile:** Agro-Based Skincare Venture Team. Amira (Marketing), Syafiq (Ops), Wen Jun (Shopee CRM).")
        
        st.info(
            "**Critical Diagnostic:** Scaling from 50 to 1,200 units/week requires an immediate 24x operational capacity explosion. "
            "Manual tracking and brute force content development are bottlenecking growth."
        )
        
        level_2_choice = st.radio(
            "How does your team design an automated content and data infrastructure strategy to scale securely?",
            [
                "Option A: Instruct the founder to execute manual processing tasks and create 10 manual social videos everyday.",
                "Option B: Retain an expensive custom freelance tech developer by burning through the entire RM1,500 startup cash reserves.",
                "Option C: Launch a Layered Offer Model using zero-marginal-cost digital products ($RM39$ Hooks Guide) reinvested straight into automated TikTok Spark Ads."
            ]
        )
        
        if st.button("Commit Advisory Decision", use_container_width=True):
            if level_2_choice is None:
                st.error("You must make an active decision selection before processing calculations.")
            elif "Option C" in level_2_choice:
                st.session_state.game_score += 150
                st.session_state.revenue_status = "RM 100,000+ /mo Asset"
                st.session_state.time_allocation = "Fully Optimized AI Operating System"
                st.session_state.current_level = 3
                st.success("🎉 MISSION SUCCESS! Digital product asset layering generated 100% margin funding loops to fuel growth engines automatically!")
                time.sleep(2.5)
                st.rerun()
            elif "Option A" in level_2_choice:
                st.error("❌ BURNER EVENT DETECTED: The core developer and creative resources experienced extreme developer burnout.")
            elif "Option B" in level_2_choice:
                st.error("❌ CAPITAL DEPLETION: Liquid runway dried to zero. Venture collapsed before deploying tools or code assets.")

    # 🎉 VICTORY SCREEN
    elif st.session_state.current_level == 3:
        st.balloons()
        st.center_header = st.header("🏆 GAUNTLET COMPLETED SUCCESSFULLY!")
        st.subheader(f"Total Digital Resilience Evaluation Score: {st.session_state.game_score} / 250 PTS")
        
        st.success(
            "**Advisory Output Achieved:** Your target enterprise has transitioned cleanly into an asset-backed engine. "
            "The team graduates with an investor-ready Pitch Deck and an optimized digital revenue funnel framework."
        )
        st.info("💡 *'Don't teach them how to find a job. Teach them how to create one.'* Use the sidebar menu controller if you want to rerun this advisor simulation suite.")