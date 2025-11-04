from django.db import models



class Login(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128) 
    usertype = models.CharField(max_length=15)
    status = models.CharField(max_length=15)

    class Meta:
        db_table = "tbl_login"  

    def __str__(self):
        return self.username





class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    address = models.TextField()
    place = models.TextField()
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    login = models.ForeignKey(Login, on_delete=models.CASCADE, related_name='students')

    class Meta:
        db_table = "tbl_student"

    def __str__(self):
        return self.name




class Police(models.Model):
    police_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    address = models.TextField()
    district = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    login = models.ForeignKey(Login, on_delete=models.CASCADE, related_name='police')

    class Meta:
        db_table = "tbl_police"

    def __str__(self):
        return self.name
    




class Vehicle(models.Model):
    vehicle_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vehicles')
    vehicle_number = models.CharField(max_length=20, unique=True)
    vehicle_type = models.CharField(max_length=10)
    color = models.CharField(max_length=30)
    fuel_type = models.CharField(max_length=10)
    registration_date = models.DateField()
    added_on = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = "tbl_vehicle"

    def __str__(self):
        return self.vehicle_number




class News(models.Model):
    news_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    description = models.TextField()

    class Meta:
        db_table = "tbl_news"

    def __str__(self):
        return self.title





class Challan(models.Model):
    challan_id = models.AutoField(primary_key=True)
    challan_number = models.CharField(max_length=255)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
    offense = models.CharField(max_length=255)
    fine_amount = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='challan_images/', null=True, blank=True)
    status = models.CharField(max_length=10, default='unpaid')

    class Meta:
        db_table = "tbl_challan"
    def __str__(self):
        return self.challan_number

 

class TrafficRule(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    class Meta:
        db_table = "tbl_rules"

    def __str__(self):
        return self.title
