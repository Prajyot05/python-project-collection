from django.shortcuts import render

from apps.home.models import Product

# Create your views here.
def addProduct(request):
    return render(request, "product.html")

def saveProduct(request):
    print("Data: " + request.POST["name"])
    p = Product()
    p.name = request.POST["name"]
    p.desc = request.POST["description"]
    p.price = request.POST["price"]
    p.save()
    return render(request, "home.html")

def viewProducts(request):
    products = request
    return render(request, "home.html", {"data": products})

def editProduct(request, id):
    product = Product.objects.get(id=id)
    return render(request, "editProduct.html")

def deleteProduct(request, id):
    print("Data: ", request.POST["name"])