from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Publication, Category, PublicationOutlet, Issue, Author
from .forms import PublicationForm, CategoryForm, PublicationOutletForm, IssueForm, AuthorForm

def is_admin(user):
    return user.is_staff

def publication_list(request):
    publications = Publication.objects.all().select_related('issue', 'issue__outlet')
    return render(request, 'publications/publication_list.html', {'publications': publications})

def publication_detail(request, pk):
    publication = get_object_or_404(
        Publication.objects.select_related('issue', 'issue__outlet')
        .prefetch_related('authors', 'citations_made', 'citations_received'),
        pk=pk
    )
    return render(request, 'publications/publication_detail.html', {'publication': publication})

@login_required
@user_passes_test(is_admin)
def publication_create(request):
    if request.method == 'POST':
        form = PublicationForm(request.POST)
        if form.is_valid():
            publication = form.save()
            # Обработка авторов
            authors = form.cleaned_data['authors']
            for order, author in enumerate(authors, 1):
                PublicationAuthor.objects.create(
                    publication=publication,
                    author=author,
                    order=order
                )
            messages.success(request, 'Публикация успешно создана!')
            return redirect('publication_detail', pk=publication.pk)
    else:
        form = PublicationForm()
    return render(request, 'publications/publication_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def publication_edit(request, pk):
    publication = get_object_or_404(Publication, pk=pk)
    if request.method == 'POST':
        form = PublicationForm(request.POST, instance=publication)
        if form.is_valid():
            publication = form.save()
            # Обновление авторов
            publication.authors.clear()
            authors = form.cleaned_data['authors']
            for order, author in enumerate(authors, 1):
                PublicationAuthor.objects.create(
                    publication=publication,
                    author=author,
                    order=order
                )
            messages.success(request, 'Публикация успешно обновлена!')
            return redirect('publication_detail', pk=publication.pk)
    else:
        form = PublicationForm(instance=publication)
        form.fields['authors'].initial = publication.authors.all()
    return render(request, 'publications/publication_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def publication_delete(request, pk):
    publication = get_object_or_404(Publication, pk=pk)
    if request.method == 'POST':
        publication.delete()
        messages.success(request, 'Публикация успешно удалена!')
        return redirect('publication_list')
    return render(request, 'publications/publication_confirm_delete.html', {'publication': publication})

# Аналогичные представления для других моделей (Category, PublicationOutlet, Issue, Author)