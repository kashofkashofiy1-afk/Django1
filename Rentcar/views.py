from .models import Uylar,Taomlar

from django.shortcuts import render,redirect, get_object_or_404
from django.views import View



class UyView(View):
    def get(self, request,pk):
        uy = get_object_or_404(Uylar,pk=pk)
        return render(request,'uylar_list.html',{'uy':uy})



class UyCreateView(View):
    def get(self, request):
        return render(request, 'uy_form.html')

    def post(self, request):
        manzil = request.POST.get('manzil')
        xonalar = request.POST.get('xonalar_soni')
        narxi = request.POST.get('narxi')
        kvadrati = request.POST.get('kvadrati')
        turi = request.POST.get('turi')

        Uylar.objects.create(
            manzil=manzil,
            xonalar_soni=xonalar,
            narxi=narxi,
            kvadrati=kvadrati,
            turi=turi
        )
        return redirect('uylar_list')





class UyUpdateView(View):
    def get(self,request,pk):
        uy = get_object_or_404(Uylar,pk=pk)
        return render(request, 'uylar_list.html', {'uy': uy})

    def post(self,request,pk):
        uy = get_object_or_404(Uylar,pk=pk)
        uy.manzil = request.POST.get('manzil')
        uy.xonalar_soni = request.POST.get('xonalar_soni')
        uy.narxi = request.POST.get('narxi')
        uy.kvadrati = request.POST.get('kvadrati')
        uy.turi = request.POST.get('turi')
        uy.save()
        return redirect('uylar_list')

class UyDeleteView(View):
    def get(self,request,pk):
        uy = get_object_or_404(Uylar,pk=pk)
        uy.delete()
        return redirect('uylar_list')

class UyListView(View):
    def get(self, request):
        hamma_uylar = Uylar.objects.all()
        return render(request, 'uylar_list.html', {'uylar': hamma_uylar})

class TaomView(View):
    def get(self, request, pk):
        # Bitta taom haqida ma'lumot olish
        taom = get_object_or_404(Taomlar, pk=pk)
        return render(request, 'taom.html', {'Taom': taom})

class TaomCreateView(View):
    def get(self, request):
        return render(request, 'taom.html')

    def post(self, request):
        # Ma'lumotlarni olish
        Taomlar.objects.create(
            nomi=request.POST.get('nomi'),
            narxi=request.POST.get('narxi'),
            tayyorlanish_vaqti=request.POST.get('tayyorlanish_vaqti'),
            kaloriya=request.POST.get('kaloriya')
        )
        return redirect('taomlar_list')


class TaomUpdateView(View):
    def get(self, request, pk):
        Taom = get_object_or_404(Taomlar, pk=pk)
        return render(request, 'taom.html', {'Taom': Taom})

    def post(self, request, pk):
        Taom = get_object_or_404(Taomlar, pk=pk)
        Taom.nomi = request.POST.get('nomi')
        Taom.narxi = request.POST.get('narxi')
        Taom.tayyorlanish_vaqti = request.POST.get('tayyorlanish_vaqti')
        Taom.kaloriya = request.POST.get('kaloriya')
        Taom.save()
        return redirect('taomlar_list')


class TaomDeleteView(View):
    def get(self, request, pk):
        Taom = get_object_or_404(Taomlar, pk=pk)
        Taom.delete()
        return redirect('taomlar_list')


class TaomListView(View):
    def get(self, request):
        hamma_taomlar = Taomlar.objects.all()
        return render(request, 'taom.html', {'taomlar': hamma_taomlar})