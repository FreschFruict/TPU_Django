from django.contrib import admin
from .models import Category, PublicationOutlet, Issue, Author, Publication, Citation, PublicationAuthor

class PublicationAuthorInline(admin.TabularInline):
    model = PublicationAuthor
    extra = 1

class CitationInline(admin.TabularInline):
    model = Citation
    fk_name = 'citing_publication'
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(PublicationOutlet)
class PublicationOutletAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'issn']
    list_filter = ['category']
    search_fields = ['name']

@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ['title', 'outlet', 'number', 'publication_date']
    list_filter = ['outlet', 'publication_date']
    search_fields = ['title', 'outlet__name']

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'middle_name', 'email', 'affiliation']
    search_fields = ['last_name', 'first_name', 'affiliation']

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ['title', 'get_authors', 'issue', 'start_page', 'end_page']
    list_filter = ['issue', 'issue__outlet']
    search_fields = ['title', 'abstract', 'keywords']
    inlines = [PublicationAuthorInline, CitationInline]
    
    def get_authors(self, obj):
        return ", ".join([str(author) for author in obj.authors.all()])
    get_authors.short_description = 'Авторы'

@admin.register(Citation)
class CitationAdmin(admin.ModelAdmin):
    list_display = ['citing_publication', 'cited_publication']
    search_fields = ['citing_publication__title', 'cited_publication__title']