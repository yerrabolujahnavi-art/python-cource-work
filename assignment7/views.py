from django.shortcuts import render

def index(request):
    score = None
    grade = None
    message = None
    error = None

    if request.method == 'POST':
        score = request.POST.get('score', '')

        # ── STUDENT CODE START ──────────────────────────
        score = float(score)
        if score < 0 or score > 100:
            error = "score must be between 0 and 100"
        else:
            if score >= 90:
                grade = 'A'
                message = 'Excellent work!'
            elif score >= 80:
                grade = 'B'
                message = 'good job! Keep it up!'
            elif score >= 70:
                grade = 'C'
                message = 'Nice effort!'
            elif score >= 60:
                grade = 'D'
                message = 'Keep trying!'
            else:
                grade ='F'
                message = 'You need to work harder!'

                
            
    
        # ── STUDENT CODE END ────────────────────────────

    context = {
        'score': score,
        'grade': grade,
        'message': message,
        'error': error,
    }
    return render(request, 'assignment7/index.html', context)
