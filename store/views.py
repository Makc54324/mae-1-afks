from django.shortcuts import render

def main(request):
    return render(request,"a.html")


def fark(r):
    return render(r, "f.html")

def mam(req):
    return render(req, "g.html" )