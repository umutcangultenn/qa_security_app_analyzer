from typing import Dict, List

class RiskAnalyzer:
    def analyze_risks(self, test_results: Dict, security_findings: List[Dict]) -> Dict:
        """
        Simülasyon sonuçlarını ve güvenlik bulgularını birleştirerek genel risk skorunu hesaplar.
        """
        combined_report = {
            "overall_risk_score": 0,  # 0-100
            "qa_status": "STABIL",
            "security_status": "GUVENLI",
            "critical_issues": [],
            "warnings": [],
            "ai_insight": "" # Yapay zeka görüşü
        }
        
        # 1. Güvenlik Bulgularını Değerlendir
        high_severity_count = 0
        medium_severity_count = 0
        
        for finding in security_findings:
            prefix = "[GÜVENLİK]"
            if finding['severity'] == "CRITICAL":
                high_severity_count += 2
                combined_report['critical_issues'].append(f"{prefix} {finding['issue']} - {finding['recommendation']}")
            elif finding['severity'] == "HIGH":
                high_severity_count += 1
                combined_report['critical_issues'].append(f"{prefix} {finding['issue']}")
            elif finding['severity'] == "MEDIUM":
                medium_severity_count += 1
                combined_report['warnings'].append(f"{prefix} {finding['issue']}")
            elif finding['severity'] == "INFO":
                combined_report['warnings'].append(f"[BİLGİ] {finding['issue']}")

        
        # 2. QA (Test) Sonuçlarını Değerlendir
        failed_tests = test_results.get('failed_tests', 0)
        
        if failed_tests > 0:
            combined_report['qa_status'] = "KARARSIZ (UNSTABLE)"
            combined_report['warnings'].append(f"[TEST] {failed_tests} fonksiyonel test senaryosu başarısız oldu.")
        
        # 3. Risk Skoru Hesapla
        # Strateji: Güvenlik açıkları skoru hızla yükseltir.
        risk_score = (high_severity_count * 25) + (medium_severity_count * 10) + (failed_tests * 5)
        combined_report['overall_risk_score'] = min(risk_score, 100)
        
        # 4. Final Durum Belirleme
        if risk_score > 50:
            combined_report['security_status'] = "KRİTİK RİSK"
        elif risk_score > 20:
            combined_report['security_status'] = "ORTA SEVİYE RİSK"
        else:
            combined_report['security_status'] = "DÜŞÜK RİSK"

        # 5. AI Insight (Yapay Zeka Görüşü Simülasyonu)
        combined_report['ai_insight'] = self._generate_ai_insight(risk_score, combined_report['qa_status'], combined_report['critical_issues'])
            
        return combined_report

    def _generate_ai_insight(self, score: int, qa_status: str, critical_issues: List[str]) -> str:
        """Basit bir kural tabanlı uzman sistem simülasyonu."""
        if score > 80:
            return "⚠️ Uygulama yayınlanamaz durumda! Çok sayıda kritik güvenlik açığı tespit edildi. Öncelikle CSRF ve Şifre güvenliği konularına odaklanılmalı."
        elif score > 50:
            return "⛔ Ciddi güvenlik riskleri mevcut. Fonksiyonel olarak çalışsa bile bu haliyle canlı ortama alınması tehlikeli. Kritik bulguları düzeltin."
        elif "UNSTABLE" in qa_status:
            return "🔧 Güvenlik seviyesi kabul edilebilir ancak uygulama fonksiyonel olarak hatalı. Kullanıcı deneyimi sorunları çözülmeden yayınlanmamalı."
        elif score > 10:
            return "✅ Uygulama genel olarak güvenli görünüyor ancak bazı iyileştirmeler (best-practice) gerekli. Uyarıları dikkate alarak planlı bir güncelleme yapılabilir."
        else:
            return "🚀 Mükemmel! Uygulama hem güvenli hem de stabil görünüyor. Yayına almaya hazır."
