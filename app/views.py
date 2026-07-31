from django.shortcuts import render,redirect
from.models import *
from django.http import HttpResponse
from django.contrib import messages
from django.conf import settings
import razorpay
from django.utils.crypto import get_random_string
from  django.core.mail import send_mail


razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
from.update import sample_form
# Create your views here.
def index(request):
    return render(request,'mainindex.html')

def about(request):
    return render(request,'about.html')

def ser(request):
    return render(request,'mainservices.html')

def profile(request):
    if 'uid' in request.session:
        a = request.session['uid']
        d = user.objects.filter(username=a)
        data = lab.objects.filter(action='confirm')
        s = set()
        for i in data:
            s.add(i.location)
        l = list(s)
        return render(request,'userindex.html',{'r':d,'r1':l})
    else:
        return render(request,'login.html')

def profile1(request):
    if 'lid' in request.session:
        a=request.session['lid']
        d = lab.objects.filter(username=a)
        return render(request, 'laboratary.html')
    else:
        return render(request,'login.html')

def profile2(request):
    if 'aid' in request.session:
        a=request.session['aid']
        d = lab.objects.filter(username=a)
        return render(request, 'admin.html')
    else:
        return render(request,'login.html')


def logi(request):
    if request.method == 'POST':
        a = request.POST['a1']
        b = request.POST['a2']
        try:
            c = login.objects.get(username=a)
            if c.password == b:
                if c.status==1 :
                    request.session['uid'] = a
                    return redirect(profile)
                elif c.status==2:
                    f = lab.objects.get(username=a)
                    if f.action == 'confirm':
                        request.session['lid']= a
                        return redirect(profile1)
                    else:
                        messages.info(request, 'login failed,request is processing...')
                        return render(request,'login.html')
                else:
                    request.session['aid'] = a
                    return redirect(profile2)
            else:
                messages.info(request, 'login failed,password incorrect...')
                return render(request, 'login.html')
        except Exception:
            messages.info(request, 'login failed,incorrect username...')
            return render(request, 'login.html')
    else:
        return render(request,'login.html')


def uregis(request):
    if request.method=='POST':
        x = request.POST['p1']
        y = request.POST['p2']
        s = int(request.POST['p3'])
        u =request.POST['p4']
        v = request.POST['p5']
        w = request.POST['p6']
        z = user.objects.filter(username=v)
        t = user.objects.filter(email=u)
        if list(z) == []:
            if list(t) == []:
                data = user.objects.create(name=x, address=y, phno=s, email=u, username=v)
                data.save()
                data1 = login.objects.create(username=v, password=w, status=1)
                data1.save()
                return render(request, 'mainindex.html')
            else:
                url = 'user.html'
                msg = '''<script>alert('email already exist')
                                    window.location='%s'</script>''' % (url)
                return HttpResponse(msg)
                return redirect(uregis)
        else:
            url = 'user.html'
            msg = '''<script>alert('username already exist')
                    window.location='%s'</script>''' % (url)
            return HttpResponse(msg)
            return redirect(uregis)

    else:
        return render(request,'usregister.html')




def lregis(request):
    if request.method=='POST':
        a = request.POST['n1']
        b = request.POST['n2']
        k = request.POST['n10']
        c = request.POST['n3']
        d = int(request.POST['n4'])
        e = request.POST['n5']
        i = request.FILES['n9']
        f = request.FILES['n6']
        g = request.POST['n7']
        h = request.POST['n8']
        p = request.POST['n12']
        z = lab.objects.filter(username=g)
        t = lab.objects.filter(email=e)
        # if h:
        if list(z) == []:
            if list(t) == []:
                data = lab.objects.create(name=a, address=b, location=k, owner=c, phno=d, email=e, photo=i, license=f,
                                          username=g, action='pending', time=p)
                data.save()
                data1 = login.objects.create(username=g, password=h, status=2)
                data1.save()
                return render(request, 'login.html')
            else:
                url = 'lab.html'
                msg = '''<script>alert('email already exist')
                                    window.location='%s'</script>''' % (url)
                return HttpResponse(msg)
                return redirect(lregis)
        else:
            url = 'lab.html'
            msg = '''<script>alert('username already exist')
                    window.location='%s'</script>''' % (url)
            return HttpResponse(msg)
            return redirect(lregis)

    else:
        return render(request,'lregister.html')

#admin view request of labs
def adm(request):
    if request.method=='GET':
         d=lab.objects.filter(action='pending')
         return render(request,'request.html',{'r':d})
    else:
        return render(request,'admin.html')


#admin reject
def delete(request):
    if request.method=='POST':
        a = request.POST['b2']
        d = lab.objects.filter(name=a)
        d.delete()
        return redirect(profile2)
    else:
        return render(request,'request.html')

#admin confirm
def update(request):
    if request.method=='POST':
        a = request.POST['b1']
        d = lab.objects.filter(name=a)
        d.update(action='confirm')
        return redirect(profile2)
    else:
        return render(request,'request.html')

#views user- labs
def lbs(request):
    if request.method=='GET':
         d=lab.objects.filter(action='confirm')
         return render(request,'labs.html',{'r':d})
    else:
        return render(request,'userindex.html')


#lab-lab profile
def prof(request):
    if request.method=='GET':
        a = request.session['lid']
        d = lab.objects.filter(username=a)
        return render(request, 'profile.html', {'r': d})
    else:
        return render(request,'laboratary.html')


#lab-change password
def changepass(request):
    if request.method=='POST':
        x=request.POST['n']
        y=request.POST['n1']
        z=request.POST['n2']
        d=login.objects.filter(username=x)
        d.update(password=z)
        return render(request,'login.html')
    else:
        return render(request,'changepass.html')

#user-change password
def chpass(request):
    if request.method=='POST':
        x=request.POST['n']
        y=request.POST['n1']
        z=request.POST['n2']
        d=login.objects.filter(username=x)
        d.update(password=z)
        return render(request,'login.html')
    else:
        return render(request,'changepassword.html')


# lab-update lab profile
def lupdate(request):
    if request.method=='POST':
        a = request.POST['n']
        m = request.POST['d1']
        n = request.POST['d2']
        t = request.POST['d10']
        o = request.POST['d3']
        p = int(request.POST['d4'])
        q = request.POST['d5']
        r = request.FILES['d9']
        s = request.FILES['d6']
        d=lab.objects.filter(username=a)
        d.update(name=m,address=n,location=t,owner=o,phno=p,email=q,photo=r,license=s)
        return render(request,'laboratary.html')
    else:
        return render(request,'updatelabp.html')



#lab updating
def uplab(request):
    if request.method=='POST':
        x=request.POST['c1']
        d=lab.objects.filter(username=x)
        return render(request,'updatelabp.html',{'r':d})
    else:
        return render(request,'updatelabp.html')


#user-view their profile
def userprof(request):
    if  request.method=='GET':
        a = request.session['uid']
        d = user.objects.filter(username=a)
        return render(request, 'userprofile.html', {'r': d})
    else:
        return render(request,'userindex.html')

#admin-view labs
def vlab(request):
    if request.method=='GET':
         d=lab.objects.filter(action='confirm')
         return render(request,'vlab.html',{'r':d})
    else:
        return render(request,'laboratary.html')

#admin delete lab
def deletelab(request):
    if request.method=='POST':
        a = request.POST['b2']
        d = lab.objects.get(name=a)
        b=d.email
        d.delete()
        send_mail('Removed', 'your removed from  Website',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(profile2)
    else:
        return render(request,'vlab.html')


#admin Warning lab due to feedback
def warning(request):
    if request.method=='POST':
        x=request.POST['b3']
        y=request.POST['b2']
        d=lab.objects.filter(name=y,email=x)
        return render(request,'warning.html',{'r':d})
    else:
        return render(request, 'warning.html')


def labwarning(request):
    if request.method=='POST':
        b = request.POST['n']
        c = request.POST['n1']
        send_mail('Warning Message', c,
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(profile2)
    else:
         return render(request, 'warning.html')

#userprofile-updating
def upuser(request):
    if request.method=='POST':
        x=request.POST['c1']
        d=user.objects.filter(username=x)
        return render(request,'updateuser.html',{'r':d})
    else:
        return render(request,'updateuser.html')

def userupdate(request):
    if request.method=='POST':
        a = request.POST['w']
        b = request.POST['a1']
        c = request.POST['a2']
        g = int(request.POST['a3'])
        e = request.POST['a4']
        d = user.objects.filter(username=a)
        d.update(name=b,address=c,phno=g,email=e)
        return redirect(userprof)
    else:
        return render(request,'updateuser.html')

#logout of all
def logout(request):
    if 'aid' in request.session:
        request.session.flush()
        return render(request,'mainindex.html')
    elif 'uid' in request.session:
        request.session.flush()
        return render(request,'mainindex.html')
    elif 'lid' in request.session:
        request.session.flush()
        return render(request,'mainindex.html')
    else:
        return render(request,'mainindex.html')

#location search
def locfil(request):
    if request.method == 'POST':
        x = request.POST['f1']
        d = lab.objects.filter(location=x,action='confirm')
        return render(request, 'labs.html', {'r':d})
    else:
       return render(request, 'userindex.html')
#lab adding services
def addservice(request):
    if request.method == 'POST':
        a = request.POST['n1']
        b = request.POST['n2']
        c = request.POST['n3']
        d = request.POST['n4']
        e = request.POST['n5']
        data = service.objects.create(test=a,description=b,amount=c,username=d,name=e)
        data.save()
        return render(request, 'laboratary.html')
    else:
        a = request.session['lid']
        d = lab.objects.filter(username=a)
        return render(request, 'addservice.html',{'r':d})

#lab-viewing services
def viewservice(request):
    if request.method=='GET':
        a = request.session['lid']
        data = service.objects.filter(username=a)
        return render(request,'viewservice.html',{'r':data})
    else:
        return render(request,'laboratary.html')


#lab-delete service
def cancelser(request):
    if request.method=='POST':
        a = request.POST['b1']
        b = request.POST['b2']
        d = service.objects.filter(username=a,test=b)
        d.delete()
        return redirect(profile1)
    else:
        return render(request,'viewservice.html')

#lab update service
def upservice(request):
        if request.method == 'POST':
            x = request.POST['b1']
            y = request.POST['b2']
            d = service.objects.filter(username=x,test=y)
            return render(request, 'updateservice.html', {'r': d})
        else:
            return render(request, 'updateservice.html')

def updateser(request):
        if request.method == 'POST':
            a = request.POST['n']
            b = request.POST['n1']
            c = request.POST['n2']
            e = request.POST['n3']
            d = service.objects.filter(username=a,test=b)
            d.update(test=b, description=c,amount=e)
            return redirect(viewservice)
        else:
            return render(request, 'updateservice.html')


#each lab-views
def medlab(request,a):
    request.session['sid']=a
    return render(request,'medlab.html')

def medabout(request):
    return render(request,'medabout.html')



#user-view lab profile
def details(request):
        a = request.session['sid']
        d = lab.objects.filter(name=a)
        return render(request, 'xxx.html',{'r':d})

#user-view lab services
def services(request):
    a = request.session['sid']
    d = service.objects.filter(name=a)
    return render(request, 'service.html', {'r': d})


def logoutt(request):
    if 'sid' in request.session:
        request.session.flush()
        return redirect(profile)



#user_booking an appointment
def appointment(request):
    if request.method == 'POST':
        a = request.POST['n1']
        b = request.POST['n2']
        c = request.POST['n3']
        d = int(request.POST['n4'])
        e = request.POST['n5']
        f = request.POST['n6']
        g = request.POST['n7']
        h = request.POST['n8']
        i = request.FILES['n9']
        k = request.POST['n10']
        l = request.POST['n11']
        data = booking.objects.create(patient_name=a,gender=b,dob=c,mobile=d,email=e,appointment_date=f,appointment_time=g,prescription=i,test=h,username=k,name=l,status='pending')
        data.save()
        return redirect(profile)
    else:
        a = request.session['sid']
        a1 = request.session['uid']
        d = service.objects.filter(name=a)
        d1=lab.objects.get(name=a)
        f=d1.time
        return render(request,'appointment.html',{'r':d,'r1':a1,'r2':f})

#user-view booking details
def viewappo(request):
    if request.method=='GET':
        a = request.session['uid']
        data = booking.objects.filter(username=a)
        return render(request,'viewappointment.html',{'r':data})
    else:
        return render(request,'userindex.html')

#lab-view booking details
def bookrequest(request):
    if request.method=='GET':
         a = request.session['lid']
         b=lab.objects.get(username=a)
         d=booking.objects.filter(name=b.name,status='pending')
         print(d)
         return render(request,'bookreq.html',{'r':d})
    else:
        return render(request,'laboratary.html')

#user-view payment details
def payment1(request):
    if request.method == 'POST':
            x = request.POST['b1']
            y = request.POST['b2']
            z = request.POST['b3']
            a = request.POST['b4']
            request.session['p_name'] = a
            request.session['l_name'] = y
            d = booking.objects.filter(username=x,patient_name=a,name=y,status='confirm')
            if list(d) ==[]:
                url='viewapp'
                msg='''<script>alert('payment not allowed.. your in processing')
                window.location='%s'</script>'''%(url)
                return HttpResponse(msg)
            else:
                data=service.objects.filter(test=z,name=y)
                for i in data:
                    k=i.amount
                return render(request,'payment.html',{'r':d,'r1':k})
    else:
        return render(request, 'payment.html')





#lab_reject the appointment
def reject(request):
    if request.method=='POST':
        a = request.POST['b4']
        b = request.POST['b5']
        d = booking.objects.filter(username=a,patient_name=b)
        d.update(status='Reject')
        return redirect(profile1)
    else:
        return render(request,'bookreq.html')

#lab-approve appointment:
def approve(request):
    if request.method=='POST':
        a = request.POST['b1']
        b = request.POST['b2']
        c = request.POST['b3']
        d = booking.objects.filter(username=a,patient_name=b)
        d.update(status='confirm')
        send_mail('Confirm Appointment', 'your appointment is confirmed',
                  'settings.EMAIL_HOST_USER', [c], fail_silently=False)
        return redirect(profile1)
    else:
        return render(request,'bookreq.html')

#user-paying payment
def pay(request, id):
        amount = (id+10)*100
        request.session['amount']=id
        order_currency = 'INR'
        client = razorpay.Client(
            auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))
        # cursor = connection.cursor()
        # cursor.execute(
        #     "update inspection_details set status='completed', fine_paid_date = curdate() where insp_id='" + str(
        #         id) + "' ")

        # payment = client.order.create({'amount': amount, 'currency': 'INR', 'payment_capture': '1'})
        return render(request, "pay.html",{'r':amount})
#admin-view booking
def adbook(request):
        d = booking.objects.filter(status='payment completed')
        return render(request, 'advibokking.html',{'r':d})

#user-cancel booking
def cancel(request):
    if request.method=='POST':
        a = request.POST['b4']
        b = request.POST['b5']
        d = booking.objects.filter(patient_name=a)
        if (b == 'confirm')or(b == 'pending'):
            d.update(status='Appointment Cancelled')
            return redirect(profile)
        elif b == 'Appointment Cancelled':
            url = 'viewapp'
            msg = '''<script>alert('already cancelled')
                                        window.location='%s'</script>''' % (url)
            return HttpResponse(msg)

        else:
            url = 'viewapp'
            msg = '''<script>alert('not allowed.. no refund after payment')
                            window.location='%s'</script>''' % (url)
            return HttpResponse(msg)

    else:
        return render(request,'viewappointment.html')

#user-send-complaint
def comp(request):
    if request.method == 'POST':
        v = request.POST['p1']
        w = request.POST['p2']
        x = request.POST['p3']
        y = request.POST['p4']
        z = request.POST['p5']
        data=complaint.objects.create(username=v,name=w,mobile=x,email=y,complaint=z)
        data.save()
        return render(request, 'complaint.html')
    else:
        a1 = request.session['uid']
        return render(request, 'complaint.html',{'r':a1})

#contact - to admin
def cont(request):
    if request.method == 'POST':
        w = request.POST['n1']
        x = request.POST['n2']
        y = request.POST['n3']
        z = request.POST['n4']
        data=contact.objects.create(name=w,email=x,contact_no=y,message=z)
        print(data)
        data.save()
        return render(request, 'contact.html')
    else:
        return render(request,'contact.html')

#admin-view-complaint
def advicomp(request):
        d = complaint.objects.all()
        return render(request, 'adviewcomp.html', {'r': d})

#admin-view-complaint
def advicont(request):
    d = contact.objects.all()
    return render(request, 'advicont.html', {'r': d})

#user-view-complaint
def usviewcomp(request):
    a = request.session['uid']
    d = complaint.objects.filter(username=a)
    return render(request, 'usviewcomp.html', {'r': d})


def success(request):
    a=request.session['p_name']
    b = request.session['l_name']
    c = request.session['amount']
    d=booking.objects.get(patient_name=a,name=b)
    x=d.email
    d1=payment.objects.create(patient_name=a,l_name=b,amount=c,email=x)
    d1.save()
    d2 = booking.objects.get(patient_name=a,name=b)
    y=d2.username
    d3=adpay.objects.create(username=y,amount=10,l_name=b)
    d3.save()
    d4=booking.objects.filter(patient_name=a,name=b)
    d4.update(status='payment completed')
    return render(request, 'mainindex.html')

#admin-view payment details
def adpayt(request):
        d = adpay.objects.all()
        return render(request, 'adpayt.html', {'r': d})

#admin view total
def adpaytot(request):
    l=[]
    if request.method == 'POST':
        v = request.POST['n1']
        d = adpay.objects.filter(date=v)
        for i in d:
            a=i.amount
            l.append(a)
        s=sum(l)
        return render(request, 'adpayt.html',{'s1':s,'r':d})
    else:
        return render(request, 'adpayt.html')



#lab-view payment
def labpay(request):
        a=request.session['lid']
        d = lab.objects.get(username=a)
        b=d.name
        d1=payment.objects.filter(l_name=b)
        return render(request,'labpay.html',{'r':d1})



#lab-view tatal payment
def labpaytot(request):
    l=[]
    if request.method == 'POST':
            a = request.session['lid']
            v = request.POST['n1']
            d = lab.objects.get(username=a)
            b = d.name
            d1 = payment.objects.filter(l_name=b,date=v)
            for i in d1:
                a=i.amount
                l.append(a)
            s=sum(l)
            return render(request, 'labpay.html',{'s1':s,'r':d1})
    else:
        return render(request, 'labpay.html')

#lab-view payment confirm booking
def labviewscon(request):
    if request.method == 'GET':
        a = request.session['lid']
        b = lab.objects.get(username=a)
        d = booking.objects.filter(name=b.name, status='payment completed')
        return render(request, 'booking.html', {'r': d})
    else:
        return render(request, 'laboratary.html')


# lab- confirm booking
def labviewsconf(request):
    if request.method == 'GET':
        a = request.session['lid']
        b = lab.objects.get(username=a)
        d = booking.objects.filter(name=b.name, status='confirm')
        return render(request, 'labvconfbook.html', {'r': d})
    else:
        return render(request, 'laboratary.html')

#lab-uploading result
def labresult(request,a):
    if request.method == 'POST':
        u = request.POST['n1']
        b = request.POST['n2']
        c = request.FILES['n3']
        d=result.objects.create(username=u,patient_name=b,result=c)
        d.save()
        d1 = booking.objects.get(username=u,patient_name=b)
        f = d1.email
        send_mail('Test Result', 'your Test Result is Uploaded',
                  'settings.EMAIL_HOST_USER', [f], fail_silently=False)
        return render(request, 'labupresult.html')
    else:
        return render(request, 'labupresult.html',{'r':a})

#user-view result
def uderviewres(request):
    a=request.session['uid']
    d=result.objects.filter(username=a)
    return render(request, 'userviewres.html', {'r': d})

#forgot password

def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            u = user.objects.get(email=email)
        except:
            messages.info(request,"Email id not registered")
            return redirect(forgot_password)
        # Generate and save a unique token
        token = get_random_string(length=4)
        PasswordReset.objects.create(user=u, token=token)

        # Send email with reset link
        reset_link = f'http://127.0.0.1:8000/reset/{token}'
        try:
            send_mail('Reset Your Password', f'Click the link to reset your password: {reset_link}','settings.EMAIL_HOST_USER', [email],fail_silently=False)
            # return render(request, 'emailsent.html')
        except:
            messages.info(request,"Network connection failed")
            return redirect(forgot_password)

    return render(request, 'forgot.html')

#reset password
def reset_password(request, token):
    # Verify token and reset the password
    password_reset = PasswordReset.objects.get(token=token)
    # usr = user.objects.get(id=password_reset.user_id)
    if request.method == 'POST':
        new_password = request.POST.get('newpassword')
        repeat_password = request.POST.get('cpassword')
        if repeat_password == new_password:
            u = password_reset.user.username
            login.objects.filter(username=u).update(password=new_password)

            # password_reset.user.password=new_password
            # password_reset.user.save()
            # # password_reset.delete()
            return redirect(logi)
    return render(request, 'reset.html',{'token':token})