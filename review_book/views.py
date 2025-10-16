from django.shortcuts import render
import random
from review_book.models import Review

# reviews = [
#         Review("Алексей", "Отличный сервис", "Мне очень понравилось!", "27.09.2025", "5/5"),
#         Review("Мария", "Нормально", "Были небольшие недочёты, но в целом ок", "25.09.2025", "4/5"),
#         Review("Иван", "Плохо", "Не то, что я ожидал", "20.09.2025", "2/5"),
#         Review("Ольга", "Супер", "Очень удобно и красиво сделано!", "15.09.2025", "5/5"),
#         Review("Дмитрий", "Средне", "Можно лучше, но не ужасно", "10.09.2025", "3/5"),
#     ]

def home(request):
    if request.method == "POST":
        author = request.POST.get("author")
        title = request.POST.get("title")
        description = request.POST.get("description")
        rating = request.POST.get("rating")
        print(author, title, description, rating)
        review = Review(
            author=author,
            title=title,
            description=description,
            rating=rating
        )
        review.save()
    reviews = Review.objects.all()
    context = {"reviews": reviews}
    return render(request, "home.html", context)

# def review_random(request):
#     review = random.choice(reviews)
#     return render(request, "random_review.html", {"review": review})