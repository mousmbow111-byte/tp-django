from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from .models import Equipement
from .forms import EquipementForm


def dashboard(request):
    total = Equipement.objects.count()
    disponibles = Equipement.objects.filter(etat='Disponible').count()
    panne = Equipement.objects.filter(etat='En panne').count()
    maintenance = Equipement.objects.filter(etat='En maintenance').count()

    return render(request, 'inventory/dashboard.html', {
        'total': total,
        'disponibles': disponibles,
        'panne': panne,
        'maintenance': maintenance
    })


def equipement_list(request):
    equipements = Equipement.objects.all()

    q = request.GET.get('q')
    categorie = request.GET.get('categorie')
    etat = request.GET.get('etat')

    if q:
        equipements = equipements.filter(
            Q(designation__icontains=q) |
            Q(code_inventaire__icontains=q)
        )

    if categorie:
        equipements = equipements.filter(categorie=categorie)

    if etat:
        equipements = equipements.filter(etat=etat)

    return render(
        request,
        'inventory/equipement_list.html',
        {'equipements': equipements}
    )


def equipement_create(request):
    if request.method == 'POST':
        form = EquipementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('equipement_list')
    else:
        form = EquipementForm()

    return render(
        request,
        'inventory/equipement_form.html',
        {'form': form}
    )


def equipement_detail(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)

    return render(
        request,
        'inventory/equipement_detail.html',
        {'equipement': equipement}
    )


def equipement_update(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)

    if request.method == 'POST':
        form = EquipementForm(
            request.POST,
            instance=equipement
        )

        if form.is_valid():
            form.save()
            return redirect('equipement_list')

    else:
        form = EquipementForm(instance=equipement)

    return render(
        request,
        'inventory/equipement_form.html',
        {'form': form}
    )


def equipement_delete(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)

    if request.method == 'POST':
        equipement.delete()
        return redirect('equipement_list')

    return render(
        request,
        'inventory/equipement_confirm_delete.html',
        {'equipement': equipement}
    )