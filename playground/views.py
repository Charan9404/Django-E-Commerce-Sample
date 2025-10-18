from django.shortcuts import render
from django.http import HttpResponse
# Cretate your views here.
#this is a request-response handler

def hiplayground(request):
    #in a real world application, this would be a database query
    #this would be a call to an API
    #this would be a call to a microservice
    #this would be a call to a cache
    #this would be a call to a message queue
    #this would be a call to a file system
    #this would be a call to a network resource
    x = 1 
    y = 2
    return render(request,'hello.html')
    #return(HttpResponse("Hello World"))
#now this should be mapped to a url
