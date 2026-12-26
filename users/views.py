from django.shortcuts import render

# Create your views here.
def users_page(request):
    data={
        "users":[
            {
                "id": 1,
                "name":"madhu",
                "Date_of_birth":25,
                "Gender":"F",
                
            },
            {
                "id": 2,
                "name":"Prem",
                "Date_of_birth":25,
                "Gender":"M",
                            
                        }
                        
            
            
        ]
        
    }
       
        
        
    return render(request,"users.html",context=data)
