<div align="center">

# SecureTest AI

**Intelligent Web Application Security & Quality Assurance Analysis**

[![Python](https://img.shields.io/badge/Python-3.8+-3776ab?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-ff4b4b?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-412991?style=flat-square&logo=openai&logoColor=white)](https://openai.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[Features](#features) • [Installation](#installation) • [Usage](#usage) • [Architecture](#architecture) • [Contributing](#contributing)

</div>

---

## Overview

SecureTest AI is an enterprise-grade web application analysis platform that combines artificial intelligence with proven security methodologies. The platform automates security vulnerability detection, test scenario generation, and risk assessment—enabling development teams to identify and remediate issues early in the software development lifecycle.

Built for security engineers, QA professionals, and development teams, SecureTest AI provides actionable insights through an intuitive conversational interface.

---

## Features

### Security Analysis
- **OWASP Top 10 Detection** — Automated scanning for common web vulnerabilities
- **Form Security Validation** — CSRF token verification, method analysis, input sanitization checks
- **Authentication Assessment** — Session management, credential handling, secure transmission

### Quality Assurance
- **Automated Test Generation** — Create positive, negative, and boundary test scenarios
- **Input Field Analysis** — Validation rules, data type verification, required field checks
- **Functional Coverage** — Comprehensive test case generation for form-based workflows

### Risk Intelligence
- **Quantified Risk Scoring** — 0-100 scale assessment with severity breakdown
- **Prioritized Remediation** — Actionable recommendations ordered by business impact
- **Executive Reporting** — Clear, non-technical summaries for stakeholder communication

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/securetest-ai.git
cd securetest-ai

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

### Configuration

For AI-powered analysis, configure your OpenAI API key:

```bash
# Option 1: Environment variable
export OPENAI_API_KEY=sk-your-key-here

# Option 2: Create .env file
cp .env.example .env
# Edit .env with your API key
```

> **Note:** The platform operates in simulation mode without an API key, providing representative results for demonstration purposes.

---

## Usage

### Web Interface

Access the application at `http://localhost:8501` after starting the Streamlit server.

**Example Commands:**
- `Analyze http://example.com for security vulnerabilities`
- `Generate test scenarios for the login form`
- `Perform a comprehensive security audit`
- `Create a risk assessment report`

### Programmatic Access

```python
from core.ai_engine import get_ai_engine

engine = get_ai_engine(api_key="sk-...")

for step in engine.analyze("Analyze http://target.com"):
    print(f"{step.title}: {step.details}")
    if step.findings:
        for finding in step.findings:
            print(f"  [{finding['severity']}] {finding['issue']}")
```

---

## Architecture

```
securetest-ai/
├── app.py                 # Streamlit web interface
├── core/
│   ├── ai_engine.py       # AI analysis engine
│   ├── page_analyzer.py   # HTML parsing and structure analysis
│   ├── security_checker.py # Security rule engine
│   ├── test_generator.py  # Test scenario generator
│   └── risk_analyzer.py   # Risk scoring and assessment
├── utils/
│   └── network.py         # HTTP client utilities
└── runners/
    └── simple_runner.py   # Test execution framework
```

### Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| AI Engine | OpenAI GPT-4 |
| HTML Parsing | BeautifulSoup4 |
| HTTP Client | Requests |

---

## Security Considerations

SecureTest AI is designed as an **analysis tool**, not a penetration testing framework.

- No active exploitation is performed
- No malicious payloads are transmitted
- All analysis is passive and read-only
- Results should be validated by security professionals

**Important:** Only use this tool on systems you own or have explicit authorization to test.

---

## Roadmap

- [ ] PDF report generation
- [ ] API endpoint scanning
- [ ] CI/CD pipeline integration
- [ ] Custom rule definitions
- [ ] Multi-page crawling
- [ ] Compliance mapping (PCI-DSS, GDPR)

---

## Contributing

Contributions are welcome. Please read our contributing guidelines before submitting pull requests.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/enhancement`)
3. Commit your changes (`git commit -m 'Add enhancement'`)
4. Push to the branch (`git push origin feature/enhancement`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

<div align="center">

**SecureTest AI** — Empowering teams to build secure applications.

</div>
