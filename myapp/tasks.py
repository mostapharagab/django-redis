from celery import shared_task
from django.core.cache import cache
from django.utils import timezone
from .models import Movie
import time

@shared_task
def hard_coded_task():
    now = timezone.now()
    print(f"[Hard-coded Task] Start at {now}")

    time.sleep(5)  
    movie_count = Movie.objects.count()
    cache.set('movie_count', movie_count, timeout=3600)
    print(f"[Hard-coded Task] Total movies cached: {movie_count}")

@shared_task
def admin_scheduled_task():
    now = timezone.now()
    print(f"[Admin Task] Start at {now}")

    time.sleep(5)
    cache.delete('movies_list')
    print("[Admin Task] Movies cache cleared")
