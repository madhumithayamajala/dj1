from django.shortcuts import render
from django.template.context_processors import request

# Create your views here.
def orders_page(request):
    data={
        "orders":[
            {
                "id":1,
                "category":"Dress",
                "price":500,
                "delivery":"Delivered"
                
                
            },
            {
              "id":2,
                 "category":"Gun",
                 "price":500,
                 "delivery":"Delivered"
                                
            }
            
            
        ]
    }
    return render(request,"orders.html",context=data)
