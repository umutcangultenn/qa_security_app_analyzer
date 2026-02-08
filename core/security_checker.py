from typing import List, Dict
from .page_analyzer import FormElement

class SecurityChecker:
    def check_security(self, forms: List[FormElement]) -> List[Dict]:
        findings = []
        
        for i, form in enumerate(forms):
            form_ref = f"Form (action={form.action})"
            
            # --- Kontrol 1: Güvensiz Metot (GET kullanimi) ---
            if form.method == 'get':
                # Eğer şifre alanı varsa GET kullanımı KRİTİK bir hatadır
                has_password = any(inp.type == 'password' for inp in form.inputs)
                if has_password:
                    findings.append({
                        "severity": "CRITICAL",
                        "component": form_ref,
                        "issue": "Şifre formu GET metodu kullanıyor",
                        "recommendation": "Kritik veri sızıntısını önlemek için formu POST metoduna çevirin. URL loglarında şifreler görünebilir."
                    })
                else:
                    findings.append({
                        "severity": "LOW",
                        "component": form_ref,
                        "issue": "Form GET metodu kullanıyor",
                        "recommendation": "Durum değiştiren işlemler (silme, güncelleme) yapılıyorsa CSRF riskine karşı POST kullanılmalı."
                    })

            # --- Kontrol 2: Eksik CSRF Token ---
            hidden_inputs = [inp.name.lower() for inp in form.inputs if inp.type == 'hidden']
            csrf_candidates = ['csrf', 'token', 'authenticity_token', 'nonce', '__viewstate']
            if not any(token in name for name in hidden_inputs for token in csrf_candidates):
                findings.append({
                    "severity": "HIGH",
                    "component": form_ref,
                    "issue": "Potansiyel CSRF Token eksikliği",
                    "recommendation": "Form gönderimlerinde Cross-Site Request Forgery saldırılarını önlemek için Anti-CSRF token ekleyin."
                })

            # --- Kontrol 3: Hassas Alanlarda Autocomplete ---
            for inp in form.inputs:
                if inp.type == 'password':
                    findings.append({
                        "severity": "MEDIUM",
                        "component": f"Giriş Alanı: {inp.name} ({form_ref})",
                        "issue": "Şifre alanı tespit edildi",
                        "recommendation": "Tarayıcıların şifreyi güvensiz saklamaması için 'autocomplete=new-password' veya uygun bir değer kullanıldığından emin olun."
                    })
                    
            # --- Kontrol 4: Rate Limiting İhtiyacı ---
            if any(k in form.action.lower() for k in ['login', 'signin', 'giris', 'uye', 'auth']):
                findings.append({
                    "severity": "INFO",
                    "component": form_ref,
                    "issue": "Giriş formu tespit edildi - Rate Limiting gerekliliği",
                    "recommendation": "Kaba kuvvet (Brute Force) saldırılarını engellemek için bu formda Rate Limiting veya Captcha uygulandığını doğrulayın."
                })

        return findings
