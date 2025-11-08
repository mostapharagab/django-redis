from django.shortcuts import render
from django.core.cache import cache
from .models import Movie
from django.shortcuts import render
from .tasks import hard_coded_task, admin_scheduled_task

def home(request):
    movies_data = cache.get('movies_list')

    if not movies_data:
        movies = Movie.objects.prefetch_related('genres', 'actors').all()

        movies_data = []
        for movie in movies:
            movies_data.append({
                'title': movie.title,
                'release_year': movie.release_year,
                'genres': [g.name for g in movie.genres.all()],
                'actors': [a.name for a in movie.actors.all()],
                'description': movie.description,
            })

        cache.set('movies_list', movies_data, timeout=3600)

    return render(request, 'home.html', {'movies': movies_data})




def run_tasks(request):
    hard_coded_task.delay()
    admin_scheduled_task.delay()
    return render(request, 'tasks_run.html', {'message': 'Tasks triggered in background!'})
