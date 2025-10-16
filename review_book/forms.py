from django import forms



class ReviewForm(forms.Form):
    author = forms.CharField(max_length = 20)
    title = forms.CharField(max_length = 20)
    description = forms.CharField(widget = forms.Textarea)
    date = forms.DateField(auto_now = True)
    rating = forms.CharField()