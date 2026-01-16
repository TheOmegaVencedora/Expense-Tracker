from django.shortcuts import render

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Q
from .models import Transaction, Category
from .forms import TransactionForm


# Create your views here.


# @login_required
# def dashboard(request):
#     transactions = Transaction.objects.filter(user=request.user).order_by('-date')
    
#     totals = transactions.aggregate(
#         total_income=Sum('amount', filter=Q(amount__gt=0)),
#         total_expense=Sum('amount', filter=Q(amount__lt=0)),
#     )
    
#     income = totals['total_income'] or 0
#     expense = abs(totals['total_expense'] or 0)   # make positive for display
#     balance = income - expense

#     context = {
#         'transactions': transactions,
#         'form': TransactionForm(),
#         'income': f"{income:,.2f}",
#         'expense': f"{expense:,.2f}",
#         'balance': f"{balance:,.2f}",
#     }
#     return render(request, 'expenses/dashboard.html', context)

@login_required
def dashboard(request):
    form = TransactionForm()

    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('dashboard')  # or just fall through to re-render fresh

    # Get data (runs for both GET and invalid POST)
    transactions = Transaction.objects.filter(user=request.user).order_by('-date')
    
    totals = transactions.aggregate(
        total_income=Sum('amount', filter=Q(amount__gt=0)),
        total_expense=Sum('amount', filter=Q(amount__lt=0)),
    )
    
    income = totals['total_income'] or 0
    expense = abs(totals['total_expense'] or 0)
    balance = income - expense

    context = {
        'transactions': transactions,
        'form': form,
        'income': f"{income:,.2f}",
        'expense': f"{expense:,.2f}",
        'balance': f"{balance:,.2f}",
    }
    
    return render(request, 'expenses/dashboard.html', context)

@login_required
def add_transaction(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)   # Don't save yet!
            transaction.user = request.user         # ← We set the owner here
            transaction.save()
            return redirect('dashboard')            # PRG pattern — nice UX
    # If GET or invalid → show form again
    return redirect('dashboard')   # or render with errors if you want

@login_required
def delete_transaction(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk, user=request.user)
    if request.method == 'POST':
        transaction.delete()
        return redirect('dashboard')
    return redirect('dashboard')
