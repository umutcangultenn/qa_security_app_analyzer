import sys
import json
import os
from core.page_analyzer import PageAnalyzer
from core.test_generator import TestGenerator
from core.security_checker import SecurityChecker
from core.risk_analyzer import RiskAnalyzer
from runners.simple_runner import UITestRunner, SecurityRunner

def main():
    print("\n🛡️  AI Destekli Güvenlik & QA Analizörü Başlatılıyor...\n")
    
    # Mock HTML Content (Simüle edilmiş sayfa)
    html_content = """
    <html>
        <body>
            <h1>Giriş Sayfası</h1>
            <form action="/login" method="GET"> <!-- GÜVENLİK HATASI: GET -->
                <label>Kullanıcı Adı:</label>
                <input type="text" name="username" required>
                <label>Şifre:</label>
                <input type="password" name="password" required>
                <input type="submit" value="Giriş">
            </form>
            
            <form action="/newsletter" method="POST">
                <label>Abone Ol:</label>
                <input type="email" name="email">
                <input type="hidden" name="campaign_id" value="123"> <!-- GÜVENLİK HATASI: CSRF yok -->
                <button>Gönder</button>
            </form>
        </body>
    </html>
    """
    
    # 1. Sayfa Analizi
    print("[1/5] Sayfa Yapısı Analiz Ediliyor...")
    analyzer = PageAnalyzer(html_content)
    forms = analyzer.analyze()
    print(f" -> {len(forms)} form bulundu.")

    # 2. Test Üretimi
    print("[2/5] yapay Zeka Test Senaryoları Üretiyor...")
    generator = TestGenerator()
    test_plan = generator.generate_tests(forms)
    print(f" -> {len(test_plan['positive_scenarios'])} pozitif, {len(test_plan['negative_scenarios'])} negatif senaryo üretildi.")

    # 3. Güvenlik Kontrolleri
    print("[3/5] Güvenlik Taraması Yapılıyor...")
    checker = SecurityChecker()
    security_findings = checker.check_security(forms)
    print(f" -> {len(security_findings)} potansiyel bulgu tespit edildi.")

    # 4. Simülasyon
    print("[4/5] Risk Analizi ve Simülasyon Çalışıyor...")
    ui_runner = UITestRunner()
    test_results = ui_runner.run_tests(test_plan)
    
    sec_runner = SecurityRunner()
    final_security_findings = sec_runner.run_checks(security_findings)

    # 5. Risk Hesaplama
    print("[5/5] Rapor Oluşturuluyor...")
    risk_analyzer = RiskAnalyzer()
    combined_report = risk_analyzer.analyze_risks(test_results, final_security_findings)
    
    # Raporları Kaydet
    os.makedirs('reports', exist_ok=True)
    
    # JSON Raporu
    with open('reports/combined_report.json', 'w', encoding='utf-8') as f:
        json.dump(combined_report, f, indent=4, ensure_ascii=False)
    
    print("\n✅ Analiz Tamamlandı!")
    print("\n=== AI UZMAN GÖRÜŞÜ ===")
    print(combined_report['ai_insight'])
    print(f"\nRisk Skoru: {combined_report['overall_risk_score']}/100 ({combined_report['security_status']})")
    
    if combined_report['critical_issues']:
        print("\n🚨 KRİTİK BULGULAR:")
        for issue in combined_report['critical_issues']:
            print(f" - {issue}")
            
    print("\nTam rapor: reports/combined_report.json")

if __name__ == "__main__":
    main()
