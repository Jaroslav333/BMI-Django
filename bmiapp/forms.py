from django import forms 

class BmiCalculatorForm(forms.Form):
    weight = forms.FloatField(required=True, widget=forms.NumberInput(attrs={'placeholder':'weight (kg)'}))
    height = forms.FloatField(required=True, widget=forms.NumberInput(attrs={'placeholder':'height (m)'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class':'bg-black px-[2px] py-[4px] rounded-md focus:outline-none pl-1.5'})
