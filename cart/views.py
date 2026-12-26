from django.shortcuts import render
from django.template.context_processors import request

# Create your views here.
def cart_page(request):
    data={
        "carts":[
            {
                 "id":1,
                 "name":"madhu",
                 "category":"dress",
                 "price":"500",   
            },
            {
                             "id":2,
                             "name":"prem",
                             "category":"gun",
                             "price":"500",   
                        }
            
            
            
            
        ]
    }
    return render(request,"cart.html",context=data) 
