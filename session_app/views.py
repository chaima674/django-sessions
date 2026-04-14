from django.http import HttpResponse

def cookie_session(request):
    request.session.set_test_cookie()
    return HttpResponse("<h1>Test cookie has been set</h1>")

def cookie_delete(request):
    if request.session.test_cookie_worked():
        request.session.delete_test_cookie()
        response = HttpResponse("Cookie created and accepted by your browser")
    else:
        response = HttpResponse("Your browser does not accept cookies")
    return response
    
def create_session(request):
    request.session['name'] = 'username'
    request.session['password'] = 'password123'
    return HttpResponse("<h1>Session has been set</h1>")

def access_session(request):
    response = "<h1>Welcome to Sessions</h1><br>"
    if request.session.get('name'):
        response += "Name: " + request.session.get('name') + "<br>"
    if request.session.get('password'):
        response += "Password: " + request.session.get('password') + "<br>"
    return HttpResponse(response)

def delete_session(request):
    try:
        del request.session['name']
        del request.session['password']
    except KeyError:
        pass
    return HttpResponse("<h1>Session Data cleared</h1>")