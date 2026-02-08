"""
AI Engine - SecureTest AI Analysis Engine

Enterprise-grade web application security and quality assurance 
analysis powered by artificial intelligence.
"""

import os
import json
from typing import Generator, Dict, List, Optional
from dataclasses import dataclass, field

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


@dataclass
class AnalysisStep:
    """Represents a single analysis step with findings."""
    step_number: int
    title: str
    status: str
    details: List[str]
    findings: List[Dict] = None


class AIEngine:
    """
    SecureTest AI Analysis Engine
    
    Provides comprehensive security and QA analysis capabilities:
    - OWASP Top 10 vulnerability detection
    - Form security validation
    - Test scenario generation
    - Risk assessment and scoring
    - Remediation guidance
    """
    
    SYSTEM_PROMPT = """You are SecureTest AI, a professional web application security and QA analyst.

Your responsibilities:
1. Analyze web page structures (forms, inputs, authentication flows)
2. Identify security vulnerabilities (OWASP Top 10)
3. Evaluate input validation and data handling
4. Generate comprehensive test scenarios
5. Provide actionable remediation recommendations

Analysis Guidelines:
- Be thorough but concise
- Prioritize findings by severity (CRITICAL > HIGH > MEDIUM > LOW)
- Provide specific, actionable recommendations
- Use professional, technical language
- Never generate actual attack payloads

Response Format (JSON):
{
  "steps": [
    {
      "title": "Step description",
      "details": ["Detail 1", "Detail 2"],
      "findings": [
        {
          "severity": "CRITICAL|HIGH|MEDIUM|LOW",
          "issue": "Issue description",
          "recommendation": "Remediation guidance"
        }
      ]
    }
  ],
  "summary": "Executive summary",
  "risk_score": 0-100,
  "test_scenarios": [
    {"name": "Test name", "type": "positive|negative|security", "description": "Description"}
  ]
}
"""

    SKILL_PROMPTS = {
        "security_audit": """Perform a comprehensive security audit focusing on:
- Authentication mechanisms
- Session management
- Input validation
- CSRF protection
- XSS vulnerabilities
- SQL injection risks
- Security headers
- Sensitive data exposure""",
        
        "form_analysis": """Analyze all forms on the page:
- Form methods (GET/POST)
- Input field types and validation
- Hidden fields and tokens
- Button actions
- Autocomplete settings
- Required field handling""",
        
        "test_generation": """Generate comprehensive test scenarios:
- Positive tests (valid inputs)
- Negative tests (invalid inputs)
- Boundary tests (edge cases)
- Security tests (injection, XSS)
- Authentication tests
- Authorization tests""",
        
        "risk_assessment": """Create a detailed risk assessment:
- Overall risk score (0-100)
- Risk breakdown by category
- Business impact analysis
- Likelihood estimation
- Prioritized remediation roadmap"""
    }

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = None
        self.simulation_mode = False
        
        if OPENAI_AVAILABLE and self.api_key:
            try:
                self.client = OpenAI(api_key=self.api_key)
            except Exception:
                self.simulation_mode = True
        else:
            self.simulation_mode = True
    
    def analyze(self, user_message: str, html_content: Optional[str] = None) -> Generator[AnalysisStep, None, None]:
        """
        Execute analysis based on user request.
        
        Args:
            user_message: User's analysis request
            html_content: Optional HTML content to analyze
            
        Yields:
            AnalysisStep: Progressive analysis results
        """
        # Detect skill type
        skill_type = self._detect_skill(user_message)
        
        if self.simulation_mode:
            yield from self._simulate_analysis(user_message, html_content, skill_type)
        else:
            yield from self._real_analysis(user_message, html_content, skill_type)
    
    def _detect_skill(self, message: str) -> str:
        """Detect which skill to apply based on user message."""
        message_lower = message.lower()
        
        if any(w in message_lower for w in ["security", "vulnerability", "audit", "owasp"]):
            return "security_audit"
        elif any(w in message_lower for w in ["form", "input", "field"]):
            return "form_analysis"
        elif any(w in message_lower for w in ["test", "scenario", "generate"]):
            return "test_generation"
        elif any(w in message_lower for w in ["risk", "score", "assessment"]):
            return "risk_assessment"
        else:
            return "security_audit"  # Default
    
    def _real_analysis(self, user_message: str, html_content: Optional[str], skill_type: str) -> Generator[AnalysisStep, None, None]:
        """Execute analysis using OpenAI API."""
        
        yield AnalysisStep(
            step_number=1,
            title="Initializing Analysis Engine",
            status="running",
            details=["Connecting to GPT-4 model..."]
        )
        
        try:
            skill_context = self.SKILL_PROMPTS.get(skill_type, "")
            
            messages = [
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": f"""
{skill_context}

User Request: {user_message}

HTML Content (truncated): 
{html_content[:5000] if html_content else 'No HTML provided'}
"""}
            ]
            
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=messages,
                temperature=0.2,
                max_tokens=2500
            )
            
            yield AnalysisStep(
                step_number=1,
                title="Analysis Engine Ready",
                status="done",
                details=["Connected to GPT-4", f"Skill: {skill_type.replace('_', ' ').title()}"]
            )
            
            content = response.choices[0].message.content
            
            try:
                json_start = content.find('{')
                json_end = content.rfind('}') + 1
                if json_start >= 0 and json_end > json_start:
                    result = json.loads(content[json_start:json_end])
                    
                    for i, step in enumerate(result.get("steps", []), start=2):
                        yield AnalysisStep(
                            step_number=i,
                            title=step.get("title", "Analysis Step"),
                            status="done",
                            details=step.get("details", []),
                            findings=step.get("findings", [])
                        )
                    
                    yield AnalysisStep(
                        step_number=len(result.get("steps", [])) + 2,
                        title="Analysis Complete",
                        status="done",
                        details=[
                            f"Risk Score: {result.get('risk_score', 'N/A')}/100",
                            f"Summary: {result.get('summary', 'Analysis complete')}"
                        ]
                    )
                else:
                    yield AnalysisStep(
                        step_number=2,
                        title="AI Response",
                        status="done",
                        details=[content[:500]]
                    )
            except json.JSONDecodeError:
                yield AnalysisStep(
                    step_number=2,
                    title="AI Response",
                    status="done",
                    details=[content[:500]]
                )
                
        except Exception as e:
            yield AnalysisStep(
                step_number=1,
                title="Error",
                status="error",
                details=[f"API Error: {str(e)}"]
            )
    
    def _simulate_analysis(self, user_message: str, html_content: Optional[str], skill_type: str) -> Generator[AnalysisStep, None, None]:
        """Simulation mode for demo purposes."""
        
        import time
        
        # Step 1: Initialize
        yield AnalysisStep(
            step_number=1,
            title="Initializing Analysis",
            status="running",
            details=["Running in simulation mode (no API key configured)"]
        )
        time.sleep(0.4)
        
        yield AnalysisStep(
            step_number=1,
            title="Analysis Engine Ready",
            status="done",
            details=["Simulation mode active", f"Skill: {skill_type.replace('_', ' ').title()}"]
        )
        
        # Step 2: Page Analysis
        yield AnalysisStep(
            step_number=2,
            title="Scanning Page Structure",
            status="running",
            details=["Parsing HTML content..."]
        )
        time.sleep(0.6)
        
        yield AnalysisStep(
            step_number=2,
            title="Page Structure Analyzed",
            status="done",
            details=[
                "Detected 2 forms",
                "Found 8 input fields",
                "Identified 3 submit buttons",
                "Located 2 external script references"
            ]
        )
        
        # Step 3: Security Analysis
        yield AnalysisStep(
            step_number=3,
            title="Executing Security Checks",
            status="running",
            details=["Running OWASP Top 10 analysis..."]
        )
        time.sleep(0.8)
        
        findings = []
        
        if skill_type == "security_audit":
            findings = [
                {
                    "severity": "HIGH",
                    "issue": "Missing CSRF Token",
                    "recommendation": "Implement anti-CSRF tokens on all state-changing forms"
                },
                {
                    "severity": "MEDIUM",
                    "issue": "Autocomplete enabled on sensitive fields",
                    "recommendation": "Add autocomplete='off' to password and credit card fields"
                },
                {
                    "severity": "LOW",
                    "issue": "Missing Content-Security-Policy header",
                    "recommendation": "Implement CSP to prevent XSS attacks"
                }
            ]
        elif skill_type == "form_analysis":
            findings = [
                {
                    "severity": "MEDIUM",
                    "issue": "Form uses GET method for sensitive data",
                    "recommendation": "Change to POST method to prevent URL parameter exposure"
                },
                {
                    "severity": "LOW",
                    "issue": "No client-side validation on email field",
                    "recommendation": "Add HTML5 pattern validation or JavaScript validation"
                }
            ]
        
        yield AnalysisStep(
            step_number=3,
            title="Security Analysis Complete",
            status="done",
            details=[
                "CSRF token check: Failed",
                "XSS protection: Partial",
                "SQL injection: Not detected",
                "Authentication: Standard implementation"
            ],
            findings=findings
        )
        
        # Step 4: Test Generation
        yield AnalysisStep(
            step_number=4,
            title="Generating Test Scenarios",
            status="running",
            details=["Creating test cases..."]
        )
        time.sleep(0.5)
        
        yield AnalysisStep(
            step_number=4,
            title="Test Scenarios Generated",
            status="done",
            details=[
                "3 positive test scenarios",
                "5 negative test scenarios",
                "4 security test scenarios",
                "2 boundary test scenarios"
            ]
        )
        
        # Step 5: Summary
        risk_score = 45 if findings else 20
        
        yield AnalysisStep(
            step_number=5,
            title="Analysis Complete",
            status="done",
            details=[
                f"Risk Score: {risk_score}/100 (Moderate)",
                f"Total Findings: {len(findings)}",
                "Detailed report generated",
                "Remediation roadmap available"
            ]
        )


def get_ai_engine(api_key: Optional[str] = None) -> AIEngine:
    """Factory function for AIEngine singleton."""
    return AIEngine(api_key)
