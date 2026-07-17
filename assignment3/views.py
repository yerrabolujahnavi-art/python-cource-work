from django.shortcuts import render

def index(request):
    number = None
    is_even = None
    div_by_3 = None
    div_by_5 = None
    div_by_both = None

    if request.method == 'POST':
        number = request.POST.get('number', '')

        # ── STUDENT CODE START ──────────────────────────
        number = int(number)
        if number % 2 == 0:
            is_even = "Even"
        else:
            is_even = "odd"
            div_by_3 = (number % 3 ==0)
            div_by_5 = (number % 5 ==0)
            div_by_both = div_by_3 and div_by_5
                
        # ── STUDENT CODE END ────────────────────────────

    context = {
        'number': number,
        'is_even': is_even,
        'div_by_3': div_by_3,
        'div_by_5': div_by_5,
        'div_by_both': div_by_both,
    }
    return render(request, 'assignment3/index.html', context)
