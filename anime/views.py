from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView,DetailView,CreateView,DeleteView,UpdateView
from .models import Anime,Review
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Count
from .forms import AnimeForm
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import CATEGORY
from django.db.models import Avg, Count

def index(request):
    return render(request, 'anime/index.html')

class ListAnimeView(ListView):
    model = Anime
    template_name = "anime/anime_list.html"

    def get_queryset(self):
        qs = Anime.objects.annotate(
            avg_rating=Avg("reviews__rating"),
            review_count=Count("reviews")
        )

        category = self.request.GET.get("category")
        if category:
            qs = qs.filter(category=category)

        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(title__icontains=q)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        queryset = context["object_list"]

        context["recommend_list"] = queryset.order_by(
            "-avg_rating", "-review_count"
        )[:8]

        context["new_list"] = queryset.order_by("-id")[:8]
        context["rating_list"] = queryset.order_by("-avg_rating")[:8]
        context["review_many_list"] = queryset.order_by("-review_count")[:8]
        context["categories"] = CATEGORY
        context["selected_category"] = self.request.GET.get("category")

        return context

class CreateAnimeView(LoginRequiredMixin, CreateView):
    template_name = 'anime/anime_create.html'
    model = Anime
    form_class = AnimeForm
    success_url = reverse_lazy('list-anime')
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class DeleteAnimeView(LoginRequiredMixin,DeleteView):
    template_name = 'anime/anime_delete.html'
    model = Anime
    success_url = reverse_lazy('list-anime')
    def get_queryset(self):
        return Anime.objects.filter(user=self.request.user)

class UpdateAnimeView(LoginRequiredMixin, UpdateView):
    template_name = 'anime/anime_update.html'
    model = Anime
    form_class = AnimeForm
    success_url = reverse_lazy('list-anime')
    def get_queryset(self):
        return Anime.objects.filter(user=self.request.user)

def anime_detail(request, pk):
    anime = get_object_or_404(Anime, pk=pk)
    reviews = anime.reviews.select_related('user')

    stats = reviews.aggregate(
        avg=Avg("rating"),
        count=Count("id")
    )

    my_review = None
    if request.user.is_authenticated:
        my_review = reviews.filter(user=request.user).first()

    return render(request, 'anime/anime_detail.html', {
        'anime': anime,
        'reviews': reviews,
        'my_review': my_review,
        'avg_rating': stats["avg"],
        'review_count': stats["count"],
    })

@login_required
def review_create(request):
    if request.method == 'POST':
        anime_id = request.POST.get('anime_id')
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        Review.objects.update_or_create(
            user=request.user,
            anime_id=anime_id,
            defaults={
                'rating': rating,
                'comment': comment,
            }
        )

    return redirect('anime_detail', pk=anime_id)

@login_required
def review_delete(request, pk):
    review = get_object_or_404(Review, pk=pk)

    if review.user != request.user:
        return HttpResponseForbidden()

    review.delete()
    return redirect('anime_detail', pk=review.anime.id)

@login_required
def recommend(request):
    user = request.user

    high_reviews = Review.objects.filter(
        user=user,
        rating__gte=4
    )

    favorite_categories = (
        high_reviews
        .values('anime__category')
        .annotate(count=Count('anime__category'))
        .order_by('-count')
    )

    if not favorite_categories:
        animes = []
    else:
        favorite_categories = [
            item['anime__category']
            for item in favorite_categories[:2]
        ]

        reviewed_anime_ids = Review.objects.filter(
            user=user
        ).values_list('anime_id', flat=True)

        animes = Anime.objects.filter(
            category__in=favorite_categories
        ).exclude(
            id__in=reviewed_anime_ids
        )

    return render(request, 'anime/recommend.html', {
        'animes': animes,
    })