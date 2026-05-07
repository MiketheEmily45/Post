from django.shortcuts import redirect, render
from jogo.models import Game
from jogo.forms import GameModelForm

def jogo_view(request):
    search = request.GET.get('search')
    if search:
        game = Game.objects.filter(model__contains=search).order_by('model')
    else:
        game = Game.objects.all().order_by('model')
    """
    filtro na chave estrangeira
    game = Game.objects.filter(brand=1)
    game = Game.objects.filter(brand__name='Nintendo')
    icontains - ignora uppercase e lowercase
    order_by se colocar o - na frente do campo, faz decrescente
    """
    return render(request, 'jogo.html', {'jogo': game})


def new_jogo_view(request):
    if request.method == 'POST':
        new_jogo_form = GameModelForm(request.POST, request.FILES)
        if new_jogo_form.is_valid():
            new_jogo_form.save()
            return redirect('cars_list')
    else:
        new_jogo_form = GameModelForm()
    return render(request, 'new_car.html', { 'new_car_form': new_jogo_form })