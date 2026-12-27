import random
from django.shortcuts import render, redirect


def home(request):

    if 'secret_number' not in request.session:
        request.session['secret_number'] = random.randint(1, 100)
        request.session['attempts'] = 0
        request.session['game_over'] = False

    request.session.setdefault('game_over', False)

    result = ""

    if request.method == 'POST':

        if 'restart' in request.POST:
            request.session['secret_number'] = random.randint(1, 100)
            request.session['attempts'] = 0
            request.session['game_over'] = False
            return redirect('home')

        elif request.session['game_over']:
            result = "Game already completed! Please restart."

        else:
            guess = request.POST.get('guess', '').strip()

            if not guess:
                result = "Please enter a number."

            elif not guess.isdigit():
                result = "Please enter a valid number."

            else:
                guess = int(guess)

                if guess < 1 or guess > 100:
                    result = "Enter a number between 1 and 100."

                else:
                    request.session['attempts'] += 1
                    secret_number = request.session['secret_number']

                    if guess < secret_number:
                        result = "Too low!"

                    elif guess > secret_number:
                        result = "Too high!"

                    else:
                        result = "Congratulations! You guessed correctly!"
                        request.session['game_over'] = True

    context = {
        'result': result,
        'attempts': request.session.get('attempts', 0),
        'game_over': request.session.get('game_over', False),
    }

    return render(request, 'game/game.html', context)