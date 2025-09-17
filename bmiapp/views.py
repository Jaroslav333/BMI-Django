from django.shortcuts import render
from .forms import BmiCalculatorForm

def index(request):
    result = ''
    if request.method == 'POST':
        form = BmiCalculatorForm(request.POST)
        if form.is_valid():
            weight = form.cleaned_data['weight']
            height = form.cleaned_data['height']
            result = round(weight / height**2, 2)
    else:
        form = BmiCalculatorForm() 
    return render(request, 'bmiapp/index.html', {
        'form':form,
        'result':result,
    })