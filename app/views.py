from django.shortcuts import render
from children.models import Child

def home(request):
    children = Child.objects.all()
    males = children.filter(gender='M').count()
    females = children.filter(gender='F').count()

    context = {
        'children_total': {
            'total_quantity': children.count(),
            'males': males,
            'females': females,
        }
    }

    return render(request, 'home.html', context)
