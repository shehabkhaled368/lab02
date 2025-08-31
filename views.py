from django.shortcuts import render

def home(request):
    return render(request, 'games/home.html')

def tic(request):
    return render(request, 'games/tic.html')

def quiz(request):
    return render(request, 'games/quiz.html')

def snake(request):
    return render(request, 'games/snake.html')
