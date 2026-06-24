from django.contrib.admin.templatetags.admin_list import pagination
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from .models import Articles, Comment, Reply
from .forms import ArticlesForm, CommentForm, ReplyForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages

def home(request):
    paginator = Paginator(Articles.objects.all().order_by('-date'), 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'main/home.html', {'page_obj':page_obj})

@login_required
def add_news(request):
    if request.method == "POST":
        form = ArticlesForm(request.POST, request.FILES)
        if form.is_valid():
            name = form.save(commit=False)
            name.author = request.user
            name.Name = request.user
            name.save()
            return redirect('thanks')
    else:
        form = ArticlesForm()
    return render(request, 'main/add_news.html', {'form':form})

def thanks(request):
    return render(request, 'main/thanks.html')

def my_news(request):
    news = Articles.objects.filter(author=request.user).order_by('-date')
    return render(request, 'main/my_news.html', {'news':news})

def my_news_like(request, pk):
    if request.method == 'POST':
        article = get_object_or_404(Articles, id=pk)

        # Если пользователь в лайках?
        if request.user in article.likes.all():
            article.likes.remove(request.user)
        else:
            article.likes.add(request.user)
        return redirect('my_news')

def detail(request, pk):
    detail = Articles.objects.get(id=pk)
    comments = Comment.objects.filter(article=detail)

    # Мы берем все ответы, которые входят в список наших комментариев
    replay = Reply.objects.filter(comment_comments__in=comments,)
    #Ответы (Магия __in): Эта строка говорит: «Найди все ответы, у которых поле comment_comments совпадает
    #с любым комментарием из списка, который мы получили шагом выше».

    num = {'detail':detail,
           'comments':comments,
           'replay':replay}
    return render(request, 'main/detail.html', num)

def update(request, pk):
    article = get_object_or_404(Articles, id=pk)
    if article.author == request.user:
        if request.method == 'POST':
            update = ArticlesForm(request.POST, instance=article)
            if update.is_valid():
                update.save()
                messages.success(request, 'Новость изменина')
                return redirect('home')
        else:
            update = ArticlesForm(instance=article)
    else:
        messages.error(request, 'Вы не являетесь автором')
        return redirect('home')
    return render(request, 'main/update.html', {'update':update})

def delete(request, pk):
    article = Articles.objects.get(id=pk)
    if article.author == request.user:
        if request.method == 'POST':
            article.delete()
            messages.success(request, 'Новость удалена')
            return redirect('home')
    else:
        return redirect('home')
    return render(request, 'main/delete.html', {'article':article})

def register(request):
    if request.method == 'POST':
        registers = UserCreationForm(request.POST)
        if registers.is_valid():
            registers.save()
            return redirect('home')
    else:
        registers = UserCreationForm()
    return render(request, 'main/register.html', {'registers':registers})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'main/login.html', {'form':form})

def exits(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')
    return render(request, 'main/home.html')

def like(request, pk):
    if request.method == 'POST':
        article = get_object_or_404(Articles, id=pk)

        if not request.user.is_authenticated:
            return redirect('login')

        if request.user in article.likes.all():
            article.likes.remove(request.user)

        else:
            article.likes.add(request.user)
        return redirect(request.META.get('HTTP_REFERER', 'home'))

def like_comment(request, pk):
    if request.method == 'POST':
        comment = get_object_or_404(Comment, id=pk)

        if not request.user.is_authenticated:
            return redirect('login')

        if request.user in comment.like_comment.all():
            comment.like_comment.remove(request.user)

        else:
            comment.like_comment.add(request.user)
        return redirect('detail', pk=comment.article.id)

def add_comment(request, pk):
    article = get_object_or_404(Articles, id=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            name = form.save(commit=False)
            name.article = article
            name.author = request.user
            name.save()
            return redirect('detail', pk)
    else:
        form = CommentForm()
    return render(request, 'main/comment.html', {'form':form})

def add_comments(request, pk):
    comment_comments = get_object_or_404(Comment, id=pk) #Находим «родителя»: мы берем конкретный комментарий из базы по его ID.
    if request.method == 'POST':
        form = ReplyForm(request.POST)
        if form.is_valid():
            name = form.save(commit=False) #Создаем «ребенка»: создаем объект ответа, но пока не записываем в базу.
            name.comment_comments = comment_comments #Привязываем:  мы вручную говорим ответу: «Твой главный комментарий — вот этот».
            name.author_comments = request.user
            name.save() #Сохраняем: Теперь база знает, чей это ответ.
            return redirect('detail', comment_comments.article.id)
    else:
        form = ReplyForm()
    return render(request, 'main/reply.html', {'form':form})