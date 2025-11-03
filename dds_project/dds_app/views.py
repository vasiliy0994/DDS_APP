from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Transaction, Category, Subcategory, Type, Status
from .forms import TransactionForm

def home(request):
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    status_id = request.GET.get('status')
    type_id = request.GET.get('type')
    category_id = request.GET.get('category')
    subcategory_id = request.GET.get('subcategory')

    transactions = Transaction.objects.all()  # Базовый queryset
    if date_from and date_to:
        transactions = transactions.filter(date__range=[date_from, date_to])  # Фильтр по диапазону дат
    if status_id:
        transactions = transactions.filter(status_id=status_id)

    statuses = Status.objects.all()
    types = Type.objects.all()
    categories = Category.objects.all()
    subcategories = Subcategory.objects.all()

    return render(request, 'dds_app/home.html', {
        'transactions': transactions,
        'statuses': statuses,
        'types': types,
        'categories': categories,
        'subcategories': subcategories,
    })

def transaction_create_edit(request, pk=None):
    if pk:
        transaction = get_object_or_404(Transaction, pk=pk)
    else:
        transaction = None

    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TransactionForm(instance=transaction)

    return render(request, 'dds_app/transaction_form.html', {'form': form})

def transaction_delete(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        transaction.delete()
        return redirect('home')
    return render(request, 'dds_app/delete_confirm.html', {'transaction': transaction})

def get_subcategories(request):
    category_id = request.GET.get('category_id')
    subcategories = Subcategory.objects.filter(category_id=category_id).values('id', 'name')
    return JsonResponse(list(subcategories), safe=False)

def get_categories(request):
    type_id = request.GET.get('type_id')
    categories = Category.objects.filter(type_id=type_id).values('id', 'name')
    return JsonResponse(list(categories), safe=False)

