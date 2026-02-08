from bs4 import BeautifulSoup
from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class InputField:
    name: str
    type: str
    id: Optional[str] = None
    required: bool = False
    
@dataclass
class FormElement:
    action: str
    method: str
    inputs: List[InputField] = field(default_factory=list)
    buttons: List[str] = field(default_factory=list)

class PageAnalyzer:
    def __init__(self, html_content: str):
        self.soup = BeautifulSoup(html_content, 'html.parser')

    def analyze(self) -> List[FormElement]:
        forms_data = []
        forms = self.soup.find_all('form')
        
        for form in forms:
            form_obj = FormElement(
                action=form.get('action', ''),
                method=form.get('method', 'get').lower()
            )
            
            # Find inputs
            for inp in form.find_all('input'):
                input_obj = InputField(
                    name=inp.get('name', ''),
                    type=inp.get('type', 'text'),
                    id=inp.get('id'),
                    required=inp.has_attr('required')
                )
                form_obj.inputs.append(input_obj)
            
            # Find selects as inputs
            for sel in form.find_all('select'):
                input_obj = InputField(
                    name=sel.get('name', ''),
                    type='select',
                    id=sel.get('id'),
                    required=sel.has_attr('required')
                )
                form_obj.inputs.append(input_obj)

            # Find buttons
            for btn in form.find_all('button'):
                form_obj.buttons.append(btn.get_text(strip=True))
            for inp_btn in form.find_all('input', type=['submit', 'button']):
                form_obj.buttons.append(inp_btn.get('value', 'Submit'))

            forms_data.append(form_obj)
            
        return forms_data
