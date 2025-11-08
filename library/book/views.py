from django.shortcuts import render,redirect
from django.views import View
from .forms import *
from django.contrib import messages
# Create your views here.


class HomeView(View):
    def get(self,request):
        return render(request,"base.html")
    
class AddBookview(View):
    def get(self,request):
        form=AddBookForm()
        return render(request,"addbook.html",{"form":form})
    def post(self,request):
        from_data=AddBookForm(data=request.POST,files=request.FILES)
        if from_data.is_valid():
            book=from_data.save(commit=False)
            book.provider=request.user
            book.save()
            messages.success(request,"Book Added Successfully!!")
            return redirect('addbook')
        return render(request,"addbook.html",{"form":from_data})
    


class BookDetailsView(View):
    def get(self,request):
        books=BookModel.objects.filter(provider=request.user)
        return render(request,"bookdet.html",{"books":books})
    

class DeleteBookView(View):
    def get(self,request,**kwargs):
        bid=kwargs.get('id')
        book=BookModel.objects.get(id=bid)  
        book.delete()  
        messages.error(request," Deleted Successfully")
        return redirect('bookdetails')
    

class EditBokkeView(View):
    def get(self,request,**kwargs):
        bid=kwargs.get('id')
        book=BookModel.objects.get(id=bid)
        form=AddBookForm(instance=book)
        return render(request,"editbook.html",{"form":form})
    def post(self,request,**kwargs):
        bid=kwargs.get('id')
        book=BookModel.objects.get(id=bid)
        form_data=AddBookForm(data=request.POST,files=request.POST,instance=book)
        if form_data.is_valid():
            form_data.save()
            messages.success=(request,"Updated successfully")
            return redirect('bookdetails')
        return render(request,"editbook.html",{"from":form_data})

