from django.shortcuts import render, redirect, get_object_or_404
from .models import Order

def dashboard(request):
    total = Order.objects.count()
    completed = Order.objects.filter(status="Completed").count()
    pending = Order.objects.filter(status="Pending").count()
    revenue = sum(order.total_amount for order in Order.objects.all())

    return render(request, "dashboard.html", {
        "total": total,
        "completed": completed,
        "pending": pending,
        "revenue": revenue
    })


def add_order(request):
    error = ""

    if request.method == "POST":
        name = request.POST.get("name")
        product = request.POST.get("product")
        quantity = request.POST.get("quantity")
        price = request.POST.get("price")

        if not name or not product or not quantity or not price:
            error = "All fields are required"
        else:
            try:
                quantity = int(quantity)
                price = int(price)

                if quantity <= 0 or price <= 0:
                    error = "Values must be positive"
                else:
                    Order.objects.create(
                        customer_name=name,
                        product=product,
                        quantity=quantity,
                        price_per_unit=price
                    )
                    return redirect("orders")
            except:
                error = "Invalid input"

    return render(request, "add_order.html", {"error": error})


def orders_view(request):
    search = request.GET.get("search", "")
    status_filter = request.GET.get("status", "")

    orders = Order.objects.all()

    if search:
        orders = orders.filter(customer_name__icontains=search)

    if status_filter:
        orders = orders.filter(status=status_filter)

    return render(request, "orders.html", {
        "orders": orders,
        "search": search,
        "status_filter": status_filter
    })


def update_status(request, id):
    order = get_object_or_404(Order, id=id)
    order.status = request.POST.get("status")
    order.save()
    return redirect("orders")


def delete_order(request, id):
    order = get_object_or_404(Order, id=id)
    order.delete()
    return redirect("orders")