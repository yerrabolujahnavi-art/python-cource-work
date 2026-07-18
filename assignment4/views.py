from django.shortcuts import render

def index(request):
    current_list_str = request.POST.get('current_list', '')
    grocery_list = current_list_str.split(',') if current_list_str else []
    action = request.POST.get('action', '')
    item_name = request.POST.get('item_name', '').strip()
    message = None

    if request.method == 'POST':
        # ── STUDENT CODE START ─────────────────────────
        if action == "Add item":
            if item_name not in grocery_list:
                grocery_list.append(item_name)
                message = "Add" + item_name + "to the list"
            else:
                message = item_name + "is already in list"
        elif action =="view list":
            message = "viewing the list"
        elif action == "Clear list":
            grocery_list = []
            message = "list cleared"
    
        # ── STUDENT CODE END ────────────────────────────

    context = {
        'grocery_list': grocery_list,
        'current_list_str': ','.join(grocery_list),
        'message': message,
        'item_name': item_name,
        'action': action,
    }
    return render(request, 'assignment4/index.html', context)
