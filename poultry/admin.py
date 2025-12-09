from django.contrib import admin
from .models import *

@admin.register(Breed)
class BreedAdmin(admin.ModelAdmin):
    list_display = ['name', 'egg_production_rate', 'average_weight']
    search_fields = ['name']

@admin.register(Coop)
class CoopAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'capacity', 'current_occupancy']
    list_filter = ['location']

@admin.register(Flock)
class FlockAdmin(admin.ModelAdmin):
    list_display = ['name', 'breed', 'coop', 'date_added', 'current_count', 'status']
    list_filter = ['status', 'breed', 'coop']
    search_fields = ['name']
    date_hierarchy = 'date_added'

@admin.register(EggCollection)
class EggCollectionAdmin(admin.ModelAdmin):
    list_display = ['flock', 'collection_date', 'total_eggs', 'broken_eggs', 'good_eggs']
    list_filter = ['collection_date']
    date_hierarchy = 'collection_date'

@admin.register(Feed)
class FeedAdmin(admin.ModelAdmin):
    list_display = ['name', 'feed_type', 'quantity_kg', 'unit_price', 'total_cost']
    list_filter = ['feed_type']

@admin.register(HealthRecord)
class HealthRecordAdmin(admin.ModelAdmin):
    list_display = ['flock', 'record_date', 'disease', 'severity', 'resolved']
    list_filter = ['severity', 'resolved']
    search_fields = ['disease']

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['category', 'description', 'amount', 'date']
    list_filter = ['category', 'date']

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['sale_type', 'quantity', 'unit_price', 'total_amount', 'date']
    list_filter = ['sale_type', 'date']
