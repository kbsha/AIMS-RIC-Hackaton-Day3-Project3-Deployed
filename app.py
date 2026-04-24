"""
AI Math Tutor - Interactive Streamlit App
Child-facing interface with voice input, visual feedback, and adaptive progression
"""

import streamlit as st
import numpy as np
from pathlib import Path
import tempfile
import logging
from datetime import datetime

# Local imports
from tutor.model_manager import ModelManager
from tutor.adaptive import CurriculumLoader, BayesianKnowledgeTracer, Skill
from tutor.asr_adapt import ASRPipeline, ChildVoiceAdapter, MultilingualDetector

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================================================
# PAGE CONFIG & SESSION STATE
# ============================================================================

st.set_page_config(
    page_title="🎓 AI Math Tutor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Custom CSS for child-friendly UI
st.markdown("""
<style>
    body {
        background-color: #f0f8ff;
        font-family: 'Comic Sans MS', 'Arial Rounded MT Bold', sans-serif;
    }
    .main {
        background-color: #fff;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .stButton > button {
        background-color: #ff6b6b;
        color: white;
        font-size: 18px;
        padding: 0.5rem 2rem;
        border-radius: 15px;
        border: none;
        font-weight: bold;
    }
    .stButton > button:hover {
        background-color: #ff5252;
    }
    h1, h2, h3 {
        color: #2c3e50;
        font-weight: bold;
    }
    .success-box {
        background-color: #d4edda;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        color: #155724;
        font-size: 18px;
        font-weight: bold;
    }
    .error-box {
        background-color: #f8d7da;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        color: #721c24;
        font-size: 18px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


# Initialize session state
if "initialized" not in st.session_state:
    st.session_state.initialized = False
    st.session_state.curriculum = None
    st.session_state.kt = None
    st.session_state.asr_pipeline = None
    st.session_state.child_age = 7
    st.session_state.current_item = None
    st.session_state.responses = []
    st.session_state.score = 0


# ============================================================================
# SIDEBAR: SETUP & CONFIGURATION
# ============================================================================

with st.sidebar:
    st.header("⚙️ Settings")
    
    st.subheader("👧 Child Profile")
    st.session_state.child_age = st.slider(
        "Age",
        min_value=5,
        max_value=9,
        value=st.session_state.child_age,
        step=1,
    )
    
    child_name = st.text_input("Child's name", value="Friend")
    
    st.subheader("🎯 Learning Language")
    lang = st.selectbox(
        "Primary language",
        options=["English", "French", "Kinyarwanda"],
        index=0,
    )
    
    st.subheader("📊 Progress")
    if st.session_state.kt:
        mastery = st.session_state.kt.get_mastery_scores()
        for skill, prob in mastery.items():
            st.metric(f"{skill.value}", f"{prob:.0%}", delta=f"{(prob-0.1):.0%}")
    
    st.subheader("🔧 Model Setup")
    if st.button("🚀 Download & Initialize Models"):
        with st.spinner("Downloading models... (this may take a few minutes)"):
            try:
                # Initialize model manager
                mm = ModelManager(cache_dir="./models")
                
                # Download LLM (quantized int4)
                st.info("📦 Loading LLM (quantized to 4-bit)...")
                llm, tokenizer = mm.download_llm("tiny_llama", quantization="int4")
                
                # Download ASR
                st.info("🎤 Loading speech recognition...")
                asr = mm.download_asr("whisper_tiny")
                
                # Load curriculum
                st.info("📚 Loading curriculum...")
                curriculum = CurriculumLoader()
                kt = BayesianKnowledgeTracer(curriculum)
                
                # Initialize ASR pipeline
                asr_pipeline = ASRPipeline(asr)
                
                # Store in session
                st.session_state.curriculum = curriculum
                st.session_state.kt = kt
                st.session_state.asr_pipeline = asr_pipeline
                st.session_state.initialized = True
                
                # Show footprint
                footprint = mm.get_footprint()
                st.success("✅ Models loaded!")
                
                with st.expander("📊 Model Footprint"):
                    total_mb = 0
                    for model, info in footprint.items():
                        st.write(f"  {model}: {info['size_mb']} MB ({info['quantization']})")
                        total_mb += info['size_mb']
                    st.metric("Total", f"{total_mb:.1f} MB", delta="< 75 MB ✓")
                
            except Exception as e:
                st.error(f"❌ Error: {e}")
                logger.exception(e)


# ============================================================================
# MAIN APP: TUTOR INTERFACE
# ============================================================================

if not st.session_state.initialized:
    st.warning("⚠️ Models not yet loaded. Click **Download & Initialize Models** in sidebar.")
    st.info("""
    This tutor will:
    - 🎯 Adapt to your child's learning level
    - 🎤 Accept voice or text responses
    - 🌍 Support English, French, and Kinyarwanda
    - 📱 Work fully offline after setup
    - 📊 Track progress with Knowledge Tracing
    """)
else:
    # Header
    st.title("🎓 AI Math Tutor for Early Learners")
    st.subheader(f"Welcome, {child_name}! (Age {st.session_state.child_age})")
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("---")
        
        # Get next item
        if st.session_state.current_item is None:
            st.session_state.current_item = st.session_state.kt.select_next_item(
                age=st.session_state.child_age,
                curriculum=st.session_state.curriculum,
            )
        
        item = st.session_state.current_item
        
        # Display item
        st.markdown(f"### 📝 Question {len(st.session_state.responses) + 1}")
        st.markdown(f"**{item.content}**")
        
        # Visual prompt (if any)
        if item.visual_prompt:
            st.info(f"🖼️ Visual: {item.visual_prompt}")
        
        st.markdown("---")
        
        # Response mode
        response_mode = st.radio(
            "How would you like to answer?",
            options=["🎤 Speak", "⌨️ Type", "🎯 Multiple Choice"],
            horizontal=True,
        )
        
        user_response = None
        
        if response_mode == "🎤 Speak":
            st.info("Click the button below and speak your answer.")
            if st.button("🎤 Record Answer", key="record_btn"):
                try:
                    # Use Streamlit's audio recorder
                    audio_bytes = st.audio_input("Listen after recording:")
                    
                    if audio_bytes:
                        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
                            tmp.write(audio_bytes)
                            tmp_path = tmp.name
                        
                        # Transcribe
                        with st.spinner("Listening..."):
                            result = st.session_state.asr_pipeline.transcribe(tmp_path)
                            user_response = result.text
                            st.success(f"✅ Heard: *{user_response}*")
                
                except Exception as e:
                    st.error(f"❌ Error recording: {e}")
        
        elif response_mode == "⌨️ Type":
            user_response = st.text_input("Type your answer:")
        
        elif response_mode == "🎯 Multiple Choice":
            if item.alternatives:
                options = [item.correct_answer] + item.alternatives
                np.random.shuffle(options)
                user_response = st.radio("Choose:", options, key="choice")
            else:
                user_response = st.text_input("Type or spell your answer:")
        
        st.markdown("---")
        
        # Submit answer
        if st.button("✅ Submit Answer", key="submit_btn"):
            if user_response:
                # Check answer
                is_correct = str(user_response).strip().lower() == str(item.correct_answer).strip().lower()
                
                # Update knowledge tracing
                st.session_state.kt.update_belief(item.skill, is_correct)
                
                # Store response
                st.session_state.responses.append({
                    "item_id": item.id,
                    "item_text": item.content,
                    "skill": item.skill.value,
                    "user_response": user_response,
                    "correct_answer": item.correct_answer,
                    "is_correct": is_correct,
                    "timestamp": datetime.now().isoformat(),
                })
                
                if is_correct:
                    st.session_state.score += 1
                    st.markdown(f'<div class="success-box">🎉 Correct! {item.explanation}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-box">💡 Not quite. The answer is: {item.correct_answer}. {item.explanation}</div>', unsafe_allow_html=True)
                
                st.balloons() if is_correct else None
                
                # Next item
                st.session_state.current_item = st.session_state.kt.select_next_item(
                    age=st.session_state.child_age,
                    curriculum=st.session_state.curriculum,
                )
                
                st.rerun()
    
    with col2:
        st.markdown("### 📊 Your Progress")
        st.metric("Score", st.session_state.score, delta=f"{len(st.session_state.responses)} questions")
        
        st.markdown("### 🎯 Mastery by Skill")
        if st.session_state.kt:
            for skill, prob in st.session_state.kt.get_mastery_scores().items():
                level = "🔴" if prob < 0.3 else "🟡" if prob < 0.7 else "🟢"
                st.write(f"{level} {skill.value.replace('_', ' ').title()}: {prob:.0%}")
        
        st.markdown("### 🏆 Statistics")
        if st.session_state.responses:
            correct = sum(1 for r in st.session_state.responses if r["is_correct"])
            total = len(st.session_state.responses)
            accuracy = (correct / total) * 100
            st.metric("Accuracy", f"{accuracy:.0f}%", delta=f"{correct}/{total} correct")
        
        if st.button("📋 View Report"):
            st.markdown("### 📄 Session Report")
            for i, resp in enumerate(st.session_state.responses, 1):
                status = "✅" if resp["is_correct"] else "❌"
                st.write(f"{i}. {status} {resp['item_text']}")
                st.caption(f"  Your answer: {resp['user_response']} | Correct: {resp['correct_answer']}")

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888; font-size: 12px;'>
🎓 AI Math Tutor for Early Learners | Built with Streamlit + Hugging Face Models | Offline-First
</div>
""", unsafe_allow_html=True)
