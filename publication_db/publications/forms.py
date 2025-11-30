from django import forms
from .models import Category, PublicationOutlet, Issue, Author, Publication, Citation

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']

class PublicationOutletForm(forms.ModelForm):
    class Meta:
        model = PublicationOutlet
        fields = ['name', 'category', 'description', 'issn']

class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['outlet', 'number', 'title', 'publication_date', 'description']
        widgets = {
            'publication_date': forms.DateInput(attrs={'type': 'date'})
        }

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['first_name', 'last_name', 'middle_name', 'email', 'affiliation']

class PublicationForm(forms.ModelForm):
    authors = forms.ModelMultipleChoiceField(
        queryset=Author.objects.all(),
        widget=forms.SelectMultiple(attrs={'size': '10'})
    )
    
    class Meta:
        model = Publication
        fields = [
            'title', 'authors', 'issue', 'start_page', 'end_page', 
            'abstract', 'keywords', 'full_text'
        ]
        widgets = {
            'abstract': forms.Textarea(attrs={'rows': 4}),
            'keywords': forms.Textarea(attrs={'rows': 3}),
            'full_text': forms.Textarea(attrs={'rows': 10}),
        }

class CitationForm(forms.ModelForm):
    class Meta:
        model = Citation
        fields = ['citing_publication', 'cited_publication', 'citation_context']