from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Breed(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    egg_production_rate = models.IntegerField(help_text="Eggs per year")
    average_weight = models.DecimalField(max_digits=5, decimal_places=2, help_text="in kg")
    
    def __str__(self):
        return self.name

class Coop(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    capacity = models.IntegerField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    @property
    def current_occupancy(self):
        return self.flock_set.filter(status='active').count()

class Flock(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('sold', 'Sold'),
        ('depleted', 'Depleted'),
        ('diseased', 'Diseased'),
    ]
    
    name = models.CharField(max_length=100)
    breed = models.ForeignKey(Breed, on_delete=models.CASCADE)
    coop = models.ForeignKey(Coop, on_delete=models.CASCADE)
    date_added = models.DateField()
    initial_count = models.IntegerField()
    current_count = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.name} - {self.breed.name}"
    
    def age_in_days(self):
        return (timezone.now().date() - self.date_added).days

class EggCollection(models.Model):
    flock = models.ForeignKey(Flock, on_delete=models.CASCADE)
    collection_date = models.DateField(default=timezone.now)
    total_eggs = models.IntegerField()
    broken_eggs = models.IntegerField(default=0)
    sold_eggs = models.IntegerField(default=0)
    sold_price_per_egg = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    def __str__(self):
        return f"{self.flock.name} - {self.collection_date}"
    
    @property
    def good_eggs(self):
        return self.total_eggs - self.broken_eggs

class Feed(models.Model):
    TYPE_CHOICES = [
        ('starter', 'Starter'),
        ('grower', 'Grower'),
        ('layer', 'Layer'),
        ('finisher', 'Finisher'),
    ]
    
    name = models.CharField(max_length=100)
    feed_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    quantity_kg = models.DecimalField(max_digits=10, decimal_places=2)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_date = models.DateField()
    supplier = models.CharField(max_length=200, blank=True)
    
    def __str__(self):
        return f"{self.name} ({self.quantity_kg}kg)"
    
    @property
    def total_cost(self):
        return self.quantity_kg * self.unit_price

class FeedConsumption(models.Model):
    flock = models.ForeignKey(Flock, on_delete=models.CASCADE)
    feed = models.ForeignKey(Feed, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    quantity_kg = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.flock.name} - {self.quantity_kg}kg"

class HealthRecord(models.Model):
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    
    flock = models.ForeignKey(Flock, on_delete=models.CASCADE)
    record_date = models.DateField(default=timezone.now)
    disease = models.CharField(max_length=200)
    symptoms = models.TextField()
    treatment = models.TextField()
    medication_used = models.CharField(max_length=200, blank=True)
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    mortality = models.IntegerField(default=0)
    resolved = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.flock.name} - {self.disease}"

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('feed', 'Feed'),
        ('medication', 'Medication'),
        ('equipment', 'Equipment'),
        ('labor', 'Labor'),
        ('other', 'Other'),
    ]
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(default=timezone.now)
    receipt = models.FileField(upload_to='expenses/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.category} - {self.amount}"

class Sale(models.Model):
    SALE_TYPE_CHOICES = [
        ('eggs', 'Eggs'),
        ('chickens', 'Chickens'),
        ('manure', 'Manure'),
    ]
    
    sale_type = models.CharField(max_length=20, choices=SALE_TYPE_CHOICES)
    flock = models.ForeignKey(Flock, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    date = models.DateField(default=timezone.now)
    customer = models.CharField(max_length=200, blank=True)
    
    def save(self, *args, **kwargs):
        self.total_amount = self.quantity * self.unit_price
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.sale_type} - {self.total_amount}"
