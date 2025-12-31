from django.db import models
#object relation mapping(orm)
# Create your models here.
class User(models.Model):
    user_name=models.CharField(max_length=20)
    user_email=models.CharField(max_length=30)
    user_password=models.CharField(max_length=10)
    


class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    upi_id = models.CharField(max_length=100)           # your UPI id used for QR
    status = models.CharField(max_length=20, default="created")  # created / paid_pending_verify / verified / rejected
    customer_note = models.TextField(blank=True, null=True)      # optional: user message / txn id
    payment_proof = models.ImageField(upload_to='payment_proofs/', blank=True, null=True)
    # optionally store buyer info
    name = models.CharField(max_length=120, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"Order #{self.id} - {self.amount} ({self.status})"
