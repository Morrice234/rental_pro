from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from payments.models import Payment

# Create your views here.
@login_required
def payment_list(request):
    #admin sees all payments
    if request.user.role == 'admin':
        payments = Payment.objects.all()
    else:
        payments = Payment.objects.filter(tenant=request.user.tenantprofile)
    return render(request, 'payments/payment_list.html', {'payments': payments})

#@login_required
#def payment_detail(request, pk):
    #payment = Payment.objects.get(pk=pk)
    #return render(request, 'payments/payment_detail.html', {'payment': payment})

@login_required
def admin_add_payment(request):
    if request.method == 'POST':
        tenant_id = request.POST.get('tenant')
        amount = request.POST.get('amount')
        method = request.POST.get('method')
        remarks = request.POST.get('remarks')
        
        Payment.objects.create(
            tenant_id=tenant_id,
            amount=amount,
            method=method,
            remarks=remarks,
            status='completed',
            transaction_id=f"TXN{Payment.objects.count() + 1:05d}"
        )
        return redirect('payment_list')
    
    return render(request, 'payments/payment_list.html')

def pay():
    pass