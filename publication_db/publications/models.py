from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название категории")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
    
    def __str__(self):
        return self.name

class PublicationOutlet(models.Model):
    name = models.CharField(max_length=300, verbose_name="Название издания")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    description = models.TextField(blank=True, verbose_name="Описание")
    issn = models.CharField(max_length=9, blank=True, verbose_name="ISSN")
    
    class Meta:
        verbose_name = "Издание"
        verbose_name_plural = "Издания"
    
    def __str__(self):
        return self.name

class Issue(models.Model):
    outlet = models.ForeignKey(PublicationOutlet, on_delete=models.CASCADE, verbose_name="Издание")
    number = models.CharField(max_length=50, verbose_name="Номер выпуска")
    title = models.CharField(max_length=300, verbose_name="Название выпуска")
    publication_date = models.DateField(verbose_name="Дата выпуска")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    class Meta:
        verbose_name = "Выпуск"
        verbose_name_plural = "Выпуски"
        unique_together = ['outlet', 'number']
    
    def __str__(self):
        return f"{self.outlet.name} - {self.title}"

class Author(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    middle_name = models.CharField(max_length=100, blank=True, verbose_name="Отчество")
    email = models.EmailField(blank=True, verbose_name="Email")
    affiliation = models.CharField(max_length=300, blank=True, verbose_name="Аффилиация")
    
    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"
    
    def __str__(self):
        if self.middle_name:
            return f"{self.last_name} {self.first_name} {self.middle_name}"
        return f"{self.last_name} {self.first_name}"

class Publication(models.Model):
    title = models.CharField(max_length=500, verbose_name="Название публикации")
    authors = models.ManyToManyField(Author, through='PublicationAuthor', verbose_name="Авторы")
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, verbose_name="Выпуск")
    start_page = models.IntegerField(verbose_name="Начальная страница")
    end_page = models.IntegerField(verbose_name="Конечная страница")
    abstract = models.TextField(verbose_name="Аннотация")
    keywords = models.TextField(help_text="Ключевые слова через запятую", verbose_name="Ключевые слова")
    full_text = models.TextField(verbose_name="Полный текст")
    publication_date = models.DateField(auto_now_add=True, verbose_name="Дата добавления")
    citations = models.ManyToManyField('self', through='Citation', symmetrical=False, 
                                     through_fields=('citing_publication', 'cited_publication'),
                                     verbose_name="Цитирования")
    
    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
    
    def __str__(self):
        return self.title
    
    def get_keywords_list(self):
        return [kw.strip() for kw in self.keywords.split(',')]

class PublicationAuthor(models.Model):
    publication = models.ForeignKey(Publication, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    order = models.IntegerField(verbose_name="Порядок автора")
    
    class Meta:
        ordering = ['order']
        unique_together = ['publication', 'order']

class Citation(models.Model):
    citing_publication = models.ForeignKey(Publication, on_delete=models.CASCADE, 
                                         related_name='citations_made')
    cited_publication = models.ForeignKey(Publication, on_delete=models.CASCADE, 
                                        related_name='citations_received')
    citation_context = models.TextField(blank=True, verbose_name="Контекст цитирования")
    
    class Meta:
        verbose_name = "Цитирование"
        verbose_name_plural = "Цитирования"
        unique_together = ['citing_publication', 'cited_publication']

def get_keywords_list(self):
    return [kw.strip() for kw in self.keywords.split(',') if kw.strip()]