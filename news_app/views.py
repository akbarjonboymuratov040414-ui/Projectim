from django.shortcuts import render, get_object_or_404 , redirect
from . import models
# Create your views here.

def info(request):
    news = models.News.objects.filter(status="PB")
    last_news = models.News.objects.order_by("-created_time").filter(status="PB")[:5]
    categories = models.Category.objects.all()
    local_news = models.News.objects.filter(category__name="mahalliy")
    animals_news = models.News.objects.filter(category__name="animals")[1:5]
    firstAnimalsItem = animals_news[0]
    technology_news = models.News.objects.filter(category__name="avto")[1:5]
    firstavtoItem = technology_news[0]
    photograph = models.News.objects.filter(category__name="avto")[1:5]
    firstphotoItem = photograph[0]
    games_news = models.News.objects.filter(category__name="games")
    firstgamesItem = games_news.first()
    other_games = games_news[1:5]

    context = {
        "news":news,
        "categories": categories,
        "local_news":local_news,
        "animals":animals_news,
        "firstAnimalsItem": firstAnimalsItem,
        "technology_news":technology_news,
        "firstavtoItem":firstavtoItem,
        "photograph":photograph,
         "firstphotoItem": firstphotoItem,
         "games_news":games_news,
         "firstgamesItem":firstgamesItem,
         "other_games":other_games,
        "last_news":last_news
    }

    return render(request, 'index.html', context=context)


def news_detail(request, news):
    new = get_object_or_404(models.News, slug=news)

    context = {
        "new":new
    }
    return render(request, "single_page.html", context=context)

def contact_us(request):

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        messagge = request.POST.get("messagge")

        models.ContactAdmin.objects.create(
            name = name,
            email = email,
            messagge = messagge,
        )
        return redirect("contact")



    return render(request, "contact.html")