from django.http import HttpResponse

def home(req):
    return HttpResponse('<p>hi there how are you doing homegit s </p>')
def about(req):
    return HttpResponse('<p>hi there how are you doing about </p>')
def career(req):
    return HttpResponse('<p>hi there how are you doing career </p>')
def contactus(req):
    return HttpResponse('<p>hi there how are you doing form contactus </p>')