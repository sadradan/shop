from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    context = {'name':'sadra', 'age':16, 'friends': ['ali', 'nima', 'reza', 'saman']}
    return render(request, template_name='home/index.html', context=context)

def contact(request):
    return HttpResponse("this is contact-us page")