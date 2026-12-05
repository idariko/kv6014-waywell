from django.forms import Form, CharField, TextInput

class SearchForm(Form):
    search_terms = CharField(max_length=256, label="", widget=TextInput(attrs={
        "class": "form-control",
        "id":"search",
    }))

    def clean_search_terms(self):
        data = self.cleaned_data["search_terms"]

        return data