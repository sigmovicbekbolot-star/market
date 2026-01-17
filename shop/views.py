from django.shortcuts import render

def home(request):
    return render(request, 'store/product_list.html')
