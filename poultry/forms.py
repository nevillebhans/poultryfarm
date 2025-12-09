# forms.py - CREATE THIS NEW FILE
from django import forms
from .models import Flock, HealthRecord, Expense

class FlockForm(forms.ModelForm):
    class Meta:
        model = Flock
        fields = '__all__'

class HealthRecordForm(forms.ModelForm):
    class Meta:
        model = HealthRecord
        fields = '__all__'

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = '__all__'