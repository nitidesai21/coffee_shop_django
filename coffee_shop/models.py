from django.db import models
class add_coffee(models.Model):
    name=models.CharField(max_length=100,unique=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    quantity=models.IntegerField(default=0)
    image=models.ImageField(upload_to='coffee_images/', blank=True, null=True)
    def __str__(self):
        return f"{self.name} - {self.price} - {self.quantity}"
class update_coffee(models.Model):
    name=models.ForeignKey(add_coffee, on_delete=models.CASCADE)
    old_price=models.DecimalField(max_digits=10, decimal_places=2)
    new_price=models.DecimalField(max_digits=10, decimal_places=2)
#    def __str__(self):
#        return f"{self.name} - {self.price}"
class delete_coffee(models.Model):
    name=models.CharField(max_length=100, unique=True)
#    def __str__(self
#        return f"{self.name}"