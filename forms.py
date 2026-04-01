from django import forms 
from .models import userdata, bookdata, borrowrecord(not now) or *

class userdataform(forms.ModelForm):
    address = forms.CharField(required=False)
    class Meta:
        model = userdata
        fields = ['full_name', 'email', 'phone_no', 'address']

class bookdataform(forms.ModelForm):
    class Meta:
        model = bookdata
        fields = ['book_name', 'author', 'type', 'stock']