from django.shortcuts import render

# Create your views here.

def AmazonPrime(request):
    return render(request,'index.html')