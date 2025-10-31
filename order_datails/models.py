from django.db import models

class order_details(models.Model):
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE)
    detail = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"Order #{self.id} - {self.Product.name}" # type: ignore