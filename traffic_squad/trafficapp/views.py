from django.shortcuts import render,HttpResponse,redirect
from .models import *
from django.contrib import messages
from django.contrib.auth import authenticate


def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def login(request):
    return render(request,'login.html')



def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')

        if Login.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')
        login_obj = Login(
            username=request.POST.get('username'),
            password=request.POST.get('password'),  
            usertype='user',
            status='Active'
        )
        login_obj.save()

        user_obj = User(
            login=login_obj,
            name=request.POST.get('name'),
            address=request.POST.get('address'),
            email=request.POST.get('email'),
            place=request.POST.get('place'),
            phone_number=request.POST.get('phone_number')
        )
        user_obj.save()
        messages.success(request, "Registration successful.")
        return redirect('register')

    users = User.objects.all()
    return render(request, 'register.html', {'ob': users})





def login_action(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)
        if user:
            if user.is_superuser:
                request.session['aname'] = username
                request.session['slogid'] = user.id
                return redirect('admin_home')
            else:
                messages.info(request, 'Invalid user.')
                return redirect('login')

        try:
            login_user = Login.objects.get(username=username, password=password)
        except Login.DoesNotExist:
            messages.info(request, 'Invalid user.')
            return redirect('login')

        # Common session setup
        request.session['slogid'] = login_user.login_id

        if login_user.usertype == 'user':
            if login_user.status.lower() == 'active':
                request.session['uname'] = username
                return redirect('user_home')
            elif login_user.status.lower() == 'not active':
                messages.info(request, 'Waiting for approval.')
                return redirect('user_login')
        
        elif login_user.usertype == 'police':
            if login_user.status.lower() == 'active':
                request.session['pname'] = username
                return redirect('police_home')
            elif login_user.status.lower() == 'not active':
                messages.info(request, 'Waiting for approval.')
                return redirect('login')

        messages.info(request, 'Invalid user.')
        return redirect('login')

    return render(request, 'login.html')

        
def user_home(request):
    if 'uname' in request.session:
     data=User.objects.get(login_id= request.session['slogid'])
     request.session['user_id']=data.user_id
     return render(request,'user/index.html',{'a':data})
    else:
      return redirect('login')   
    
def admin_home(request):
    if 'aname' in request.session:
     return render(request,'master/index.html')
    else:
      return redirect('login')  
    
def police_home(request):
    if 'pname' in request.session:
     data=Police.objects.get(login_id= request.session['slogid'])
     return render(request,'police/index.html',{'a':data})
    else:
      return redirect('login')  
    
def police_profile(request):
    if 'pname' not in request.session:
        return redirect('login')

    log_id = request.session['slogid']
    try:
        user = Police.objects.get(login_id=log_id)

        if request.method == 'POST':
            user.name = request.POST.get("name")
            user.email = request.POST.get("email")
            user.phone_number = request.POST.get("phone_number")
            user.address = request.POST.get("address")
            user.city = request.POST.get("city")
            user.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('police_profile')

        return render(request, 'police/profile.html', {'data': user})

    except User.DoesNotExist:
        messages.error(request, 'user not found')
        return redirect('login')

    
from django.contrib.auth import logout
def common_logout(request):
    logout(request)
    request.session.delete()
    return redirect('login')
    



def news(request):
    if 'aname' not in request.session:
        return redirect('login')

    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']

        News.objects.create(title=title, description=description)
        messages.info(request, 'News added.')
        return redirect('news')

    return render(request, 'master/news.html')





# ----news----

def news_list(request):
    if not request.session.get('aname'):
        return redirect('login')
    
    news = News.objects.all().order_by('-news_id')
    return render(request, 'master/newslist.html', {'a': news})


def news_delete(request):
    news_item = News.objects.get(news_id=request.GET.get('news_id'))
    news_item.delete()
    messages.success(request, 'News deleted successfully.')
    return redirect('news_list')


def news_editpage(request):
    news = News.objects.get(news_id=request.GET.get('news_id'))
    return render(request, 'master/edit_news.html', {'a': news})


def news_edit(request):
    if request.method == 'POST':
        news_item = News.objects.get(news_id=request.POST.get('news_id'))
        news_item.title = request.POST['title']
        news_item.description = request.POST['description']
        news_item.save()
        messages.info(request, 'News added.')
        return redirect('news_list')
    
def news_police(request):
    if not request.session.get('pname'):
        return redirect('login')
    
    news = News.objects.all().order_by('-news_id')
    return render(request, 'police/newslist.html', {'a': news})
    
def news_user(request):
    if not request.session.get('uname'):
        return redirect('login')
    
    news = News.objects.all().order_by('-news_id')
    return render(request, 'user/newslist.html', {'a': news})  

# --police---

def police_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')

        if Login.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('police_register')
        login_obj = Login(
            username=request.POST.get('username'),
            password=request.POST.get('password'),  
            usertype='police',
            status='Active'
        )
        login_obj.save()

        user_obj = Police(
            login=login_obj,
            name=request.POST.get('name'),
            address=request.POST.get('address'),
            email=request.POST.get('email'),
            district=request.POST.get('district'),
            city=request.POST.get('city'),
            phone_number=request.POST.get('phone_number')
        )
        user_obj.save()
        messages.success(request, "Registration successful.")
        return redirect('police_register')

    police = Police.objects.all()
    return render(request, 'master/police_register.html', {'ob': police})


def police_list(request):
    if not request.session.get('aname'):
        return redirect('login')
    
    police_list = Police.objects.all()
    return render(request, 'master/police_list.html', {'a': police_list})


def police_delete(request):
    police = Login.objects.get(login_id=request.GET.get('login_id'))
    police.delete()
    messages.success(request,f'{police} deleted successfully.')
    return redirect('police_list')



# ---vehicle---



def add_vehicle(request):
    if 'uname' not in request.session:
        return redirect('login')

    data = User.objects.get(login_id=request.session['slogid'])

    if request.method == 'POST':
        vehicle_number = request.POST['vehicle_number'].strip().upper()  

        if Vehicle.objects.filter(vehicle_number=vehicle_number, user=data).exists():
            messages.warning(request, 'This vehicle is already added.')
            return redirect('add_vehicle')

        # Save new vehicle
        ob = Vehicle()
        ob.vehicle_number = vehicle_number
        ob.vehicle_type = request.POST['vehicle_type']
        ob.color = request.POST['color']
        ob.fuel_type = request.POST['fuel_type']
        ob.registration_date = request.POST['registration_date']
        ob.user = data
        ob.save()

        messages.success(request, 'Vehicle added successfully.')
        return redirect('add_vehicle')

    return render(request, 'user/add_vehicle.html')



def my_vehicle(request):
    if not request.session.get('uname'):
        return redirect('login')
    user=User.objects.get(login_id= request.session['slogid'])
    vehicles = Vehicle.objects.filter(user=user)
    return render(request, 'user/my_vehicle.html', {'vehicles': vehicles})




from django.db.models import Max

def add_challan(request):
    if 'pname' not in request.session:
        return redirect('login')

    if request.method == 'POST':
        vehicle_number = request.POST.get('vehicle_number')
        offense = request.POST.get('offense')
        fine_amount = request.POST.get('fine_amount')
        image = request.FILES.get('image')
        print(image)

        try:
            vehicle = Vehicle.objects.get(vehicle_number=vehicle_number)
        except Vehicle.DoesNotExist:
            messages.error(request, 'Vehicle not found.')
            return redirect('add_challan')

        # ✅ 
        last_challan_number = Challan.objects.aggregate(max_num=Max('challan_number'))['max_num']
        if last_challan_number and last_challan_number.isdigit():
            new_challan_number = str(int(last_challan_number) + 1)
        else:
            new_challan_number = '10000'

        challan = Challan(
            challan_number=new_challan_number,
            vehicle=vehicle,
            offense=offense,
            fine_amount=fine_amount,
            image=image
        )
        challan.save()

        messages.success(request, f'Challan #{new_challan_number} added successfully.')
        return redirect('add_challan')

    vehicle = Vehicle.objects.all()
    return render(request, 'police/add_challan.html', {'a': vehicle})


from django.http import JsonResponse
from .models import Vehicle

def get_vehicle_details(request):
    vehicle_number = request.GET.get('vehicle_number')
    try:
        vehicle = Vehicle.objects.select_related('user').get(vehicle_number=vehicle_number)
        owner = vehicle.user

        data = {
            'vehicle_type': vehicle.vehicle_type,
            'color': vehicle.color,
            'fuel_type': vehicle.fuel_type,
            'registration_date': vehicle.registration_date.strftime('%Y-%m-%d'),
            'owner_name': f"{owner.name} ",
            'owner_phone': owner.phone_number if hasattr(owner, 'phone_number') else 'N/A',
            'owner_address': owner.address if hasattr(owner, 'address') else 'N/A',
        }
        return JsonResponse({'success': True, 'vehicle': data})
    except Vehicle.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Vehicle not found'})

def challan_history(request):
    query = request.GET.get('q', '')
    if query:
        challans = Challan.objects.filter(challan_number__icontains=query)
    else:
        challans = Challan.objects.all()
    return render(request, 'police/history.html', {'challans': challans})
    


def my_challan(request):
     if 'uname' not in request.session:
        return redirect('login')
     user=User.objects.get(login_id= request.session['slogid'])
     vehi=Vehicle.objects.filter(user=user)
     challans = Challan.objects.filter(vehicle__in=vehi)
     return render(request, 'user/challan.html', {'challans': challans})

def pay_challan(request):
     if 'uname' not in request.session:
        return redirect('login')
     if request.method == 'POST':
         challans = Challan.objects.get(challan_id=request.POST.get('challan_id'))
         challans.status='paid'
         challans.save()
         return redirect('my_challan')

     challans = Challan.objects.get(challan_id=request.GET.get('challan_id'))
     return render(request, 'user/pay_challan.html', {'challan': challans})





def add_traffic_rule(request):
    if 'pname' not in request.session:
        return redirect('login')

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        if title and description:
            TrafficRule.objects.create(title=title, description=description)
            messages.success(request, "Traffic rule added successfully.")
            return redirect('add_traffic_rule')
        else:
            messages.error(request, "All fields are required.")

    return render(request, 'police/add_rules.html')


def rules_list(request):
    if 'pname' not in request.session:
        return redirect('login')

    rules = TrafficRule.objects.all()
    return render(request, 'police/rules.html', {'rules': rules})

def rules_user(request):
    if 'uname' not in request.session:
        return redirect('login')

    rules = TrafficRule.objects.all()
    return render(request, 'user/rules.html', {'rules': rules})

def delete_rule(request):
    if 'pname' not in request.session:
        return redirect('login')

    rule = TrafficRule.objects.get(id=request.GET.get('id'))
    rule.delete()
    messages.success(request, "Rule deleted successfully.")
    return redirect('rules_list')