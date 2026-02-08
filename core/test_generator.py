from typing import List, Dict
from .page_analyzer import FormElement, InputField

class TestGenerator:
    def generate_tests(self, forms: List[FormElement]) -> Dict[str, List[Dict]]:
        test_plan = {
            "positive_scenarios": [],
            "negative_scenarios": []
        }
        
        for i, form in enumerate(forms):
            form_ref = f"Form #{i+1} ({form.action})"
            form_id = f"form_{i}_{form.action}"
            
            # --- Pozitif Testler ---
            # Senaryo: Geçerli verilerle form gönderimi
            valid_data = {}
            for inp in form.inputs:
                valid_data[inp.name] = self._get_valid_input(inp)
            
            test_plan["positive_scenarios"].append({
                "id": f"{form_id}_basarili_giris",
                "description": f"{form_ref}: Geçerli verilerle başarılı form gönderimi",
                "inputs": valid_data,
                "expected_result": "Form başarıyla gönderilmeli ve başarı mesajı/sayfası görülmeli."
            })
            
            # --- Negatif Testler ---
            # 1. Zorunlu Alan Kontrolü
            for inp in form.inputs:
                if inp.required:
                    invalid_data = valid_data.copy()
                    invalid_data[inp.name] = "" # Boş bırak
                    test_plan["negative_scenarios"].append({
                        "id": f"{form_id}_zorunlu_alan_{inp.name}",
                        "description": f"{form_ref}: Zorunlu alan boş bırakıldığında ({inp.name})",
                        "inputs": invalid_data,
                        "expected_result": f"'{inp.name}' alanı için doğrulama hatası görünmeli."
                    })

            # 2. Format Kontrolleri (Email, Sayı vb.)
            for inp in form.inputs:
                if inp.type == 'email':
                    invalid_data = valid_data.copy()
                    invalid_data[inp.name] = "gecersiz-email-formati"
                    test_plan["negative_scenarios"].append({
                        "id": f"{form_id}_gecersiz_email_{inp.name}",
                        "description": f"{form_ref}: Geçersiz e-posta formatı ({inp.name})",
                        "inputs": invalid_data,
                        "expected_result": "Geçerli bir e-posta adresi girilmesi gerektiği uyarısı alınmalı."
                    })
                elif inp.type == 'number':
                     invalid_data = valid_data.copy()
                     invalid_data[inp.name] = "abc"
                     test_plan["negative_scenarios"].append({
                        "id": f"{form_id}_gecersiz_sayi_{inp.name}",
                        "description": f"{form_ref}: Sayısal alana metin girişi ({inp.name})",
                        "inputs": invalid_data,
                        "expected_result": "Sadece sayısal değer kabul edilmeli."
                     })

            # 3. Güvenlik/Sınır Testleri (XSS Simülasyonu)
            text_inputs = [inp for inp in form.inputs if inp.type in ['text', 'textarea', 'search']]
            if text_inputs:
                xss_data = valid_data.copy()
                target_inp = text_inputs[0]
                xss_data[target_inp.name] = "<script>alert('Test')</script>"
                test_plan["negative_scenarios"].append({
                    "id": f"{form_id}_guvenlik_xss_kontrol",
                    "description": f"{form_ref}: Zararlı script giriş denemesi ({target_inp.name})",
                    "inputs": xss_data,
                    "expected_result": "Sistem girdiyi reddetmeli veya zararsız hale getirmeli (sanitize)."
                })

        return test_plan

    def _get_valid_input(self, inp: InputField) -> str:
        """Kullanıcı dostu varsayılan değerler üretir."""
        if inp.type == 'email':
            return "test_kullanici@ornek.com"
        elif inp.type == 'password':
            return "GucluSifre123!"
        elif inp.type == 'number':
            return "10"
        elif inp.type == 'tel':
            return "5551234567"
        elif inp.type == 'url':
            return "https://ornek.com"
        elif inp.type == 'date':
            return "2024-01-01"
        return "Test Verisi"
