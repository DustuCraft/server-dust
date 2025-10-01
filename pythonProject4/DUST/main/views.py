from django.shortcuts import render
from  django.http import HttpResponse

def index():
    return HttpResponse("<h4>Ура работает</h4>")

def about():
    return HttpResponse("<h4>Ура работает да да</h4>")