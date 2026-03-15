from django.shortcuts import render
from info_app.models import *

def ReadData(request):
    data = TeacherInfoModel.objects.all()
    data1 = StudentInfoModel.objects.all()

    filterdata = TeacherInfoModel.objects.filter(name = 'Hasan')
    filterdata1 = StudentInfoModel.objects.filter(name = 'Akib')

    getTeacher = TeacherInfoModel.objects.get(email = 'hasan@xyz.com')
    getStudent = StudentInfoModel.objects.get(roll_no = '01')

    hello = {
        'datapack': data,
        'datapack1': data1,

        'fltTeacher' : filterdata,
        'fltStudent' : filterdata1,

        'getTeacher' : getTeacher,
        'getStudent' : getStudent,

    }

    return render(request, 'home.html', hello)


# Create your views here.
