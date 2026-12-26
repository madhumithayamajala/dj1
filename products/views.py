from django.shortcuts import render
from django.template.context_processors import request
from django.http import HttpResponse
from django.http.response import HttpResponse, HttpResponseBase
from urllib.request import Request
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.


def home_page(request):
    return render(request, "index.html", {"name": "Madhu"})


def product_page(request):
    products = {
        "products": [
            {
                "id": 14,
                "name": "Pandi",
                "category": "Flowers",
                "price": "100",
                "discount": 10,
                "discount_value": "percentage",
            },
            {
                "id": 1,
                "name": "Flowers 6 Bulltes",
                "category": "Flowers",
                "price": "100",
                "discount": 43,
                "discount_value": "flat",
            },
            {
                "id": 2,
                "name": "Gun36 Bulltes",
                "category": "Guns",
                "price": "100",
                "discount": 10,
                "discount_value": "percentage",
            },
            {
                "id": 3,
                "name": "Gun 1l̥ Bulltes",
                "category": "Food",
                "price": "100",
                "discount": 10,
                "discount_value": "percentage",
            },
        ],
    }
    return render(request, "products.html", context=products)


def product_detail(request, name):
    print("Printing Requs", request)

    print("Printing Requs", request.method)
    print("Printing Requs", name)

    data = {"name": name}

    return render(request, "product_detail.html", context=data)


class Pandi(APIView):
    def get(self, request, format=None):
        """
        Return a list of all users.
        """

        usernames = [
            {"id": 2, "name": "ss"},
            {"id": 3, "name": "ss"},
        ]
        return Response(usernames)
