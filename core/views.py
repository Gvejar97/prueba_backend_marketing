from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect
from .models import Campana
from .forms import CampanaForm

@login_required
def campana_list(request):
    qs = Campana.objects.all()
    if request.user.groups.filter(name="PARTICIPANTE").exists():
        qs = qs.filter(participantes=request.user)
    return render(request, "core/campana_list.html", {"campanas": qs})

@login_required
@permission_required("core.add_campana", raise_exception=True)
def campana_create(request):
    if request.method == "POST":
        form = CampanaForm(request.POST)
        if form.is_valid():
            campana = form.save()
            campana.participantes.add(request.user)
            return redirect("campana_list")
    else:
        form = CampanaForm()
    return render(request, "core/campana_form.html", {"form": form})

@login_required
def campana_detail(request, pk):
    campana = Campana.objects.get(pk=pk)
    acciones = campana.acciones.all() 
    return render(request, "core/campana_detail.html", {
        "campana": campana,
        "acciones": acciones
    })