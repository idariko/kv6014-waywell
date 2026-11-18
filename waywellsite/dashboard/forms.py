from django import forms

class SearchForm(forms.Form):
    search_terms = forms.CharField(max_length=256, label="", widget=forms.TextInput(attrs={
        "class": "form-control",
        "id":"search",
    }))

    def clean_search_terms(self):
        data = self.cleaned_data["search_terms"]

        return data