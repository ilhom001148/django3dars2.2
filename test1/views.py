from django.shortcuts import render, redirect
from .models import House
# Create your views here.


def index(request):
    data = House.objects.all()
    context = {
        'uylar': data,
    }
    return render(request, 'index.html', context)



from django.shortcuts import render, get_object_or_404

def detail_house(request, id):
    uy = get_object_or_404(House, id=id)
    return render(request, 'detail_house.html', {'uy': uy})




def create_house(request):
    if request.method=='POST':
        title=request.POST['title']
        address=request.POST['address']
        price=request.POST['price']
        rooms=request.POST['rooms']
        area=request.POST['area']
        floor=request.POST['floor']
        desc=request.POST['desc']


        house=House.objects.create(
            title=title,
            address=address,
            price=price,
            rooms=rooms,
            area=area,
            floor=floor,
            desc=desc,
        )

        house.save()
        return redirect('index')
    return render(request,'create_house.html')




def update_house(request,id):
    house=House.objects.get(id=id)

    if request.method=="POST":
        house.title=request.POST['title']
        house.address = request.POST['address']
        house.price = request.POST['price']
        house.rooms = request.POST['rooms']
        house.area = request.POST['area']
        house.floor = request.POST['floor']
        house.desc = request.POST['desc']

        house.save()
        return redirect('index')
    return render(request,'update_house.html',{'house':house})


def delete(request,id):
    house=House.objects.get(id=id)
    house.delete()
    return redirect('index')





