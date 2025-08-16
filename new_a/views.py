# from django.shortcuts import render


# # Create your views here.
# # def home(request):
# #     return render(request, 'home.html',)
# def form(request):
#     return render(request, 'form.html')   
# def submit(request):
#     uname=request.POST['username']
#     paa=request.POST['password']
#     abc={
#         'u':uname,  
#         'p':paa
#     }
#     return render(request,'submit.html', abc)   



from django.shortcuts import render
from .models import Todo

def form(request):
    return render(request, 'form.html')

def submit(request):
    if request.method == 'POST':
        title = request.POST.get('title', '')
        description = request.POST.get('description', '')
        completed = request.POST.get('completed') == 'on'

        if not description:
            return render(request, 'form.html', {'error': 'Description cannot be empty'})

        # Save data to DB
        new_todo = Todo(title=title, description=description, completed=completed)
        new_todo.save()

        # Pass the saved object to the template
        return render(request, 'submit.html', {
            'todo': new_todo,
    'all_todos': Todo.objects.all()
        })

    return render(request, 'form.html')
