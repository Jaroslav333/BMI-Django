from django.shortcuts import render
from .forms import BmiCalculatorForm
from .models import Bmi

def index(request):
    result = ''
    bmi_category = ''
    if request.method == 'POST':
        form = BmiCalculatorForm(request.POST)
        if form.is_valid():
            weight = form.cleaned_data['weight']
            height = form.cleaned_data['height']
            result = round(weight / height**2, 2)

            if result < 18.5:
                bmi_category = 'Underweight'
            elif result < 24.9:
                bmi_category = 'Normal weight'
            elif result < 29.9:
                bmi_category = 'Overweight'
            elif result < 34.9:
                bmi_category = 'Obese'
            elif result > 34.9:
                bmi_category = 'Extremely obese'

            bmi_item = Bmi(
                result = result,
                category = bmi_category
            )
            bmi_item.save()
            
    else:
        form = BmiCalculatorForm() 
    return render(request, 'bmiapp/index.html', {
        'form':form,
        'result':result,
        'bmi_category':bmi_category,
    })