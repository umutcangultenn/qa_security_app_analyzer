import streamlit as st
import time
import re
from typing import List, Dict, Generator
from dataclasses import dataclass

st.set_page_config(
    page_title="SecureTest",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =============================================================================
# MOCK DATA ENGINE (Temporary - Remove when AI is ready)
# =============================================================================

@dataclass
class AnalysisStep:
    step_number: int
    title: str
    status: str
    details: List[str]
    findings: List[Dict] = None

def mock_analyze(query: str) -> Generator[AnalysisStep, None, None]:
    """Mock analysis that returns realistic test data."""
    
    # Step 1: Initialization
    yield AnalysisStep(
        step_number=1,
        title="Initializing Security Scan",
        status="running",
        details=["Configuring scan parameters..."]
    )
    time.sleep(0.5)
    
    yield AnalysisStep(
        step_number=1,
        title="Scan Configured",
        status="done",
        details=[
            "Target validated",
            "Scan profile: Full Security Audit",
            "Rate limit: 100 req/s"
        ]
    )
    
    # Step 2: Page Analysis
    yield AnalysisStep(
        step_number=2,
        title="Analyzing Page Structure",
        status="running",
        details=["Parsing DOM elements..."]
    )
    time.sleep(0.6)
    
    yield AnalysisStep(
        step_number=2,
        title="Structure Analysis Complete",
        status="done",
        details=[
            "Forms detected: 3",
            "Input fields: 12",
            "External scripts: 4",
            "API endpoints: 7"
        ]
    )
    
    # Step 3: Security Checks
    yield AnalysisStep(
        step_number=3,
        title="Running Security Checks",
        status="running",
        details=["Checking OWASP Top 10..."]
    )
    time.sleep(0.8)
    
    yield AnalysisStep(
        step_number=3,
        title="Security Scan Complete",
        status="done",
        details=["Completed 47 security checks"],
        findings=[
            {
                "severity": "HIGH",
                "issue": "Missing CSRF Protection",
                "recommendation": "Implement anti-CSRF tokens on forms"
            },
            {
                "severity": "MEDIUM",
                "issue": "Insecure Cookie Configuration",
                "recommendation": "Add HttpOnly and Secure flags"
            },
            {
                "severity": "LOW",
                "issue": "Missing X-Content-Type-Options",
                "recommendation": "Add header: X-Content-Type-Options: nosniff"
            }
        ]
    )
    
    # Step 4: Test Generation
    yield AnalysisStep(
        step_number=4,
        title="Generating Test Cases",
        status="running",
        details=["Creating test scenarios..."]
    )
    time.sleep(0.5)
    
    yield AnalysisStep(
        step_number=4,
        title="Test Cases Ready",
        status="done",
        details=[
            "Positive tests: 8",
            "Negative tests: 12",
            "Security tests: 6",
            "Edge cases: 4"
        ]
    )
    
    # Step 5: Summary
    yield AnalysisStep(
        step_number=5,
        title="Analysis Complete",
        status="done",
        details=[
            "Risk Score: 62/100 (Medium)",
            "Critical findings: 1",
            "Total tests generated: 30",
            "Estimated fix time: 4 hours"
        ]
    )

# =============================================================================
# PROFESSIONAL UI STYLES
# =============================================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

:root {
    --bg-dark: #0f0f0f;
    --bg-card: #1a1a1a;
    --bg-hover: #252525;
    --text-white: #ffffff;
    --text-gray: #888888;
    --text-muted: #555555;
    --accent-blue: #3b82f6;
    --accent-purple: #8b5cf6;
    --border-color: #2a2a2a;
    --success: #22c55e;
    --warning: #f59e0b;
    --danger: #ef4444;
}

* {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
}

/* Main App */
.stApp, .main, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background: var(--bg-dark) !important;
}

.main .block-container {
    max-width: 900px;
    padding: 40px 24px 140px;
    margin: 0 auto;
}

/* Hide Streamlit Elements */
#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"] {
    display: none !important;
}

/* Header */
.app-header {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 20px 0 40px;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 40px;
}

.app-logo {
    width: 40px;
    height: 40px;
    background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple));
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
}

.app-title {
    font-size: 22px;
    font-weight: 600;
    color: var(--text-white);
    letter-spacing: -0.5px;
}

.app-badge {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    padding: 4px 10px;
    border-radius: 12px;
    font-size: 11px;
    color: var(--text-gray);
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Welcome Section */
.welcome-box {
    text-align: center;
    padding: 60px 20px;
}

.welcome-icon {
    font-size: 48px;
    margin-bottom: 24px;
}

.welcome-title {
    font-size: 28px;
    font-weight: 600;
    color: var(--text-white);
    margin-bottom: 12px;
    letter-spacing: -0.5px;
}

.welcome-desc {
    font-size: 15px;
    color: var(--text-gray);
    max-width: 400px;
    margin: 0 auto;
    line-height: 1.6;
}

/* Quick Actions */
.actions-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 40px;
}

.action-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 20px 16px;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s ease;
}

.action-card:hover {
    background: var(--bg-hover);
    border-color: var(--accent-blue);
    transform: translateY(-2px);
}

.action-icon {
    font-size: 24px;
    margin-bottom: 10px;
}

.action-label {
    font-size: 13px;
    font-weight: 500;
    color: var(--text-white);
}

.action-desc {
    font-size: 11px;
    color: var(--text-muted);
    margin-top: 4px;
}

/* Info Panel */
.info-panel {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 24px;
    margin-top: 30px;
}

.info-panel h4 {
    color: var(--text-white);
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 16px;
}

.info-panel p, .info-panel li {
    color: var(--text-gray);
    font-size: 13px;
    line-height: 1.7;
}

.info-panel ul {
    padding-left: 20px;
    margin: 12px 0;
}

.info-panel code {
    background: var(--bg-hover);
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 12px;
    color: var(--accent-blue);
}

/* Chat Messages */
.msg-user {
    display: flex;
    justify-content: flex-end;
    margin: 20px 0;
}

.msg-bubble {
    background: var(--accent-blue);
    color: white;
    padding: 12px 18px;
    border-radius: 18px 18px 4px 18px;
    max-width: 70%;
    font-size: 14px;
    line-height: 1.5;
}

.msg-ai {
    display: flex;
    gap: 12px;
    margin: 24px 0;
    align-items: flex-start;
}

.msg-avatar {
    width: 32px;
    height: 32px;
    background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple));
    border-radius: 8px;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    color: white;
    font-weight: 600;
}

.msg-content {
    flex: 1;
}

/* Step Cards */
.step-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 10px;
    padding: 16px 18px;
    margin: 12px 0;
}

.step-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 8px;
}

.step-badge {
    width: 24px;
    height: 24px;
    background: var(--accent-blue);
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    font-weight: 600;
    color: white;
}

.step-title {
    font-size: 14px;
    font-weight: 500;
    color: var(--text-white);
}

.step-details {
    margin-left: 36px;
    font-size: 13px;
    color: var(--text-gray);
    line-height: 1.6;
}

/* Findings */
.finding-card {
    border-left: 3px solid var(--danger);
    background: rgba(239, 68, 68, 0.08);
    padding: 12px 14px;
    margin: 8px 0 8px 36px;
    border-radius: 0 8px 8px 0;
}

.finding-card.high { border-color: var(--danger); background: rgba(239, 68, 68, 0.08); }
.finding-card.medium { border-color: var(--warning); background: rgba(245, 158, 11, 0.08); }
.finding-card.low { border-color: var(--success); background: rgba(34, 197, 94, 0.08); }

.finding-severity {
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 4px;
}

.finding-card.high .finding-severity { color: var(--danger); }
.finding-card.medium .finding-severity { color: var(--warning); }
.finding-card.low .finding-severity { color: var(--success); }

.finding-issue {
    font-size: 13px;
    font-weight: 500;
    color: var(--text-white);
    margin-bottom: 4px;
}

.finding-rec {
    font-size: 12px;
    color: var(--text-gray);
}

/* Chat Input */
div[data-testid="stChatInput"] {
    position: fixed;
    bottom: 24px;
    left: 50%;
    transform: translateX(-50%);
    width: 100%;
    max-width: 700px;
    padding: 0 20px;
    z-index: 1000;
}

div[data-testid="stChatInput"] > div {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 16px !important;
    padding: 4px !important;
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.4) !important;
}

div[data-testid="stChatInput"] textarea,
div[data-testid="stChatInput"] input,
[data-baseweb="textarea"],
[data-baseweb="base-input"] {
    background: var(--bg-card) !important;
    background-color: var(--bg-card) !important;
    border: none !important;
    color: var(--text-white) !important;
    font-size: 14px !important;
    padding: 12px 16px !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: var(--text-muted) !important;
}

div[data-testid="stChatInput"] button {
    background: var(--accent-blue) !important;
    border: none !important;
    border-radius: 10px !important;
    width: 36px !important;
    height: 36px !important;
    margin: 4px !important;
}

div[data-testid="stChatInput"] button svg {
    fill: white !important;
}

/* Streamlit Buttons */
.stButton > button {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 10px !important;
    color: var(--text-white) !important;
    padding: 12px 20px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    background: var(--bg-hover) !important;
    border-color: var(--accent-blue) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--bg-card) !important;
    border-right: 1px solid var(--border-color) !important;
}

section[data-testid="stSidebar"] * {
    color: var(--text-white) !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--text-muted); }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# SESSION STATE
# =============================================================================

if "messages" not in st.session_state:
    st.session_state.messages = []
if "show_info" not in st.session_state:
    st.session_state.show_info = False

# =============================================================================
# HEADER
# =============================================================================

st.markdown("""
<div class="app-header">
    <div class="app-logo">🔒</div>
    <span class="app-title">SecureTest</span>
    <span class="app-badge">Beta</span>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# WELCOME SCREEN
# =============================================================================

if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-box">
        <div class="welcome-icon">🛡️</div>
        <h1 class="welcome-title">Security Analysis & Testing</h1>
        <p class="welcome-desc">
            Analyze web applications for vulnerabilities, generate test cases, 
            and get actionable security recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick Action Buttons
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🔍 Scan URL", use_container_width=True, key="scan"):
            st.session_state.pending = "Analyze https://example.com for security vulnerabilities"
    
    with col2:
        if st.button("🛡️ Security Audit", use_container_width=True, key="audit"):
            st.session_state.pending = "Perform a comprehensive security audit"
    
    with col3:
        if st.button("📋 Generate Tests", use_container_width=True, key="tests"):
            st.session_state.pending = "Generate test cases for form validation"
    
    with col4:
        if st.button("ℹ️ Learn More", use_container_width=True, key="info"):
            st.session_state.show_info = not st.session_state.show_info
    
    # Info Panel
    if st.session_state.show_info:
        st.markdown("""
        <div class="info-panel">
            <h4>About SecureTest</h4>
            <p>SecureTest is a security analysis platform that helps developers identify vulnerabilities and generate comprehensive test cases.</p>
            
            <h4 style="margin-top: 20px;">Capabilities</h4>
            <ul>
                <li><strong>Security Scanning</strong> — OWASP Top 10 vulnerability detection</li>
                <li><strong>Form Analysis</strong> — Input validation and authentication testing</li>
                <li><strong>Test Generation</strong> — Automated positive, negative, and edge case tests</li>
                <li><strong>Risk Assessment</strong> — Prioritized findings with remediation guidance</li>
            </ul>
            
            <h4 style="margin-top: 20px;">Usage Examples</h4>
            <ul>
                <li><code>Analyze https://example.com</code></li>
                <li><code>Check login form for SQL injection</code></li>
                <li><code>Generate tests for payment flow</code></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# =============================================================================
# CHAT MESSAGES
# =============================================================================

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'''
        <div class="msg-user">
            <div class="msg-bubble">{msg["content"]}</div>
        </div>
        ''', unsafe_allow_html=True)
    else:
        st.markdown('<div class="msg-ai"><div class="msg-avatar">S</div><div class="msg-content">', unsafe_allow_html=True)
        
        for step in msg.get("steps", []):
            st.markdown(f'''
            <div class="step-card">
                <div class="step-header">
                    <div class="step-badge">{step["step_number"]}</div>
                    <span class="step-title">{step["title"]}</span>
                </div>
                <div class="step-details">
            ''', unsafe_allow_html=True)
            
            for detail in step.get("details", []):
                st.markdown(f"{detail}<br>", unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)
            
            for finding in step.get("findings") or []:
                sev = finding.get("severity", "LOW").lower()
                st.markdown(f'''
                <div class="finding-card {sev}">
                    <div class="finding-severity">{finding.get("severity", "")}</div>
                    <div class="finding-issue">{finding.get("issue", "")}</div>
                    <div class="finding-rec">{finding.get("recommendation", "")}</div>
                </div>
                ''', unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('</div></div>', unsafe_allow_html=True)

# =============================================================================
# CHAT INPUT
# =============================================================================

user_input = st.chat_input("Enter a URL or describe your security analysis request...")

# Handle pending action from buttons
if hasattr(st.session_state, 'pending') and st.session_state.pending:
    user_input = st.session_state.pending
    st.session_state.pending = None

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Run mock analysis
    ai_msg = {"role": "assistant", "steps": []}
    
    with st.spinner("Analyzing..."):
        for step in mock_analyze(user_input):
            ai_msg["steps"].append({
                "step_number": step.step_number,
                "title": step.title,
                "status": step.status,
                "details": step.details,
                "findings": step.findings
            })
    
    st.session_state.messages.append(ai_msg)
    st.rerun()

# =============================================================================
# SIDEBAR
# =============================================================================

with st.sidebar:
    st.markdown("### Settings")
    st.markdown("---")
    
    if st.button("🔄 New Session", use_container_width=True):
        st.session_state.messages = []
        st.session_state.show_info = False
        st.rerun()
    
    st.markdown("---")
    st.markdown("**Version:** 1.0.0-beta")
    st.markdown("**Mode:** Mock Data")
