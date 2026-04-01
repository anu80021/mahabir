from django.shortcuts import render

#def home(request):
  #  return render(request,'index.html')

#def register(request):
  #  return render(request,'register.html')

#def login_view(request):
   # return render(request,'login.html')

#def dashboard(request):
   # return render(request,'dashboard.html')
 #   from django.shortcuts import render

# Dashboard
def dashboard(request):
    context = {
        'users_count': 120,
        'plans_count': 5,
        'subscriptions_count': 85,
    }
    return render(request, 'dashboard.html', context)


# Users
def users_list(request):
    users = [
        {'id': 1, 'name': 'Rahul Sharma', 'phone': '9876543210'},
        {'id': 2, 'name': 'Amit Verma', 'phone': '9123456780'},
    ]
    return render(request, 'users.html', {'users': users})


# Plans
def plans_list(request):
    plans = [
        {'id': 1, 'name': 'Monthly', 'price': 1000, 'duration': '1 Month'},
        {'id': 2, 'name': 'Yearly', 'price': 10000, 'duration': '12 Months'},
    ]
    return render(request, 'plans.html', {'plans': plans})


# Subscriptions
def subscriptions_list(request):
    subscriptions = [
        {'id': 1, 'user': 'Rahul Sharma', 'plan': 'Monthly', 'status': 'Active'},
    ]
    return render(request, 'subscriptions.html', {'subscriptions': subscriptions})