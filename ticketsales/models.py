from typing import DefaultDict
from django.db import models
from django.db.models.deletion import PROTECT

# Create your models here.
class concertModel(models.Model):
    class Meta:
        verbose_name = "کنسرت"
        verbose_name_plural="کنسرت"
       
    Name=models.CharField(max_length=100,verbose_name="نام کنسرت")
    SingerName=models.CharField(max_length=100,verbose_name="نام خواننده")
    lenght=models.IntegerField(verbose_name="مدت زمان")
    Poster=models.ImageField(upload_to="concertImages/",verbose_name="پوستر",default="media/")
    def __str__(self):
        return self.Name

class locationModel(models.Model):
    class Meta:
        verbose_name = "محل برگداری"
        verbose_name_plural = "محل برگداری"
    Name=models.CharField(max_length=100,verbose_name="نام محل ")
    Adress=models.CharField(max_length=500,verbose_name="ادرس کنسرت")
    Phone=models.CharField (max_length=11,null=True,verbose_name="تلفن همراه")
    capacity=models.IntegerField(verbose_name="ظرفیت")

    def __str__(self) :
        return self.Name

class timeModel(models.Model):
    class Meta:
        verbose_name = "سانس"
        verbose_name_plural ="سانس" 
    concertModel=models.ForeignKey("concertModel",on_delete=PROTECT,verbose_name="نام کنسرت")
    locationModel=models.ForeignKey("locationModel",on_delete=PROTECT,verbose_name="نام محل ")
    Date_Time=models.DateTimeField(verbose_name="زمان")
    seats=models.IntegerField(verbose_name="تعداد صندلی")


    start=1
    end=2
    cancle=3
    sales=4
    status_choises=(("start","فروش بلیط کنسرت شروع شد"),
    ("end","بلیط کنسرت تمام شد"),
    ("cancle","کنسرت مورد نظر تمام شد"),
    ("sales","بلیط کنسرت در حال فروش است"))
    Status=models.IntegerField(choices= status_choises,verbose_name="وضعیت",default=0)
    
    def __str__(self):
        return "time: {} ConcertName: {} Location: {}".format(timeModel.Date_Time,concertModel.Name,locationModel.Name) 

class profileModel(models.Model):
    class Meta:
        verbose_name = "پروفایل"
        verbose_name_plural = "پروفایل"
    Name=models.CharField(max_length=100,verbose_name="اسم")
    LastName=models.CharField(max_length=100,verbose_name="فامیل")
    Email=models.EmailField(default=" ",verbose_name="ایمیل")
    ProfileImage=models.ImageField(upload_to="profileImages/",verbose_name="تصویر")


    woman=1
    man=2
    rather_not_to_say=3
    status_choises=(("woman","زن"),("man","مرد"),("rather_not_to_say","ترجیح میدم نگم"))
    Gender=models.IntegerField(choices=status_choises,verbose_name="جنسیت")

    def __str__(self):
        return "fullname: {} {} gender: {}".format(profileModel.Name,profileModel.LastName,profileModel.rather_not_to_say)

class ticketModel(models.Model):
    class Meta:
        verbose_name = "بلیط"
        verbose_name_plural = "بلیط"
    Name=models.CharField(max_length=100,verbose_name="نوع بلیط")
    Price=models.IntegerField(verbose_name="مبلغ")
    ProfileModel=models.ForeignKey("profileModel",on_delete=PROTECT,verbose_name="کاربر")
    TicketImage=models.ImageField(upload_to="ticketImages/",verbose_name="تصویر بلیط")
    timeModel=models.ForeignKey("timeModel",on_delete=PROTECT,verbose_name="سانس")
    def __str__(self):
        return "ticketinfo: {} {} ".format(profileModel.__str__(),timeModel.__str__())
    
 

