from django.shortcuts import render
from .forms import BmiCalculatorForm
from .models import Bmi
from django.db.models import Avg, Max, Min 

def index(request):
    # Statistics
    num_users = Bmi.objects.all().count()
    all_users = Bmi.objects.all()
    avg_bmi = all_users.aggregate(Avg('result'))
    avg_bmi_value = round(avg_bmi['result__avg'], 2)
    max_bmi = all_users.aggregate(Max('result'))
    min_bmi = all_users.aggregate(Min('result'))

    # Categorie counter
    underweight = Bmi.objects.filter(category='Underweight').count()
    normal_weight = Bmi.objects.filter(category='Normal weight').count()
    overweight = Bmi.objects.filter(category='Overweight').count()
    obese = Bmi.objects.filter(category='Obese').count()
    extrem_obese = Bmi.objects.filter(category='Extremely obese').count()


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
        'num_users': num_users,
        'avg_bmi_value':avg_bmi_value,
        'max_bmi':max_bmi,
        'min_bmi':min_bmi,
        'underweight':underweight,
        'normal_weight':normal_weight,
        'overweight':overweight,
        'obese':obese,
        'extrem_obese':extrem_obese,

    })