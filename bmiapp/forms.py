from django import forms 

class BmiCalculatorForm(forms.Form):
    weight = forms.FloatField(required=True)
    height = forms.FloatField(required=True) 
