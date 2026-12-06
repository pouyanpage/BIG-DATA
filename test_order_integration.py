
from src.application import CustomerService, ProductService, OrderService
from src.infrastructure.repositories.order_repository import OrderRepository
from src.infrastructure.repositories.customer_repository import CustomerRepository
from src.infrastructure.repositories.product_repository import ProductRepository
from src.infrastructure.database import close_connection


customer_id = 987655
product_id = 987655

customer_service = CustomerService()
product_service = ProductService()
order_service = OrderService()

customer_repo = CustomerRepository()
product_repo = ProductRepository()
order_repo = OrderRepository()

order_object_id = None

try:
    # جلوگیری از تداخل با داده‌های تست قبلی
    if customer_repo.exists_by_customer_id(customer_id):
        raise RuntimeError("Test customer ID already exists.")

    if product_repo.exists_by_product_id(product_id):
        raise RuntimeError("Test product ID already exists.")

    # ساخت مشتری آزمایشی
    customer_service.create_customer({
        "customer_id": customer_id,
        "name": "Integration Test Customer",
        "email": "integration987655@example.com"
    })

    print("Customer created successfully.")

    # ساخت محصول با موجودی 5
    product_service.create_product({
        "product_id": product_id,
        "name": "Integration Test Product",
        "price": 100,
        "stock": 5
    })

    print("Product created with stock: 5")

    # ثبت سفارش معتبر با تعداد 2
    order_object_id = order_service.create_order({
        "customer_id": customer_id,
        "product_id": product_id,
        "quantity": 2,
        "status": "pending"
    })

    print("Order created:", order_object_id)

    product = product_repo.find_by_product_id(product_id)
    print("Stock after valid order:", product["stock"])

    # تست موجودی ناکافی
    try:
        order_service.create_order({
            "customer_id": customer_id,
            "product_id": product_id,
            "quantity": 10,
            "status": "pending"
        })
        print("ERROR: Insufficient stock was accepted.")

    except ValueError as error:
        print("Insufficient stock rejected:", error)

    # تست مشتری ناموجود
    try:
        order_service.create_order({
            "customer_id": 999999,
            "product_id": product_id,
            "quantity": 1,
            "status": "pending"
        })
        print("ERROR: Missing customer was accepted.")

    except ValueError as error:
        print("Missing customer rejected:", error)

    product = product_repo.find_by_product_id(product_id)
    print("Final stock:", product["stock"])

finally:
    if order_object_id:
        order_repo.delete_by_id(order_object_id)

    product = product_repo.find_by_product_id(product_id)
    if product:
        product_repo.delete_by_id(str(product["_id"]))

    customer = customer_repo.find_by_customer_id(customer_id)
    if customer:
        customer_repo.delete_by_id(str(customer["_id"]))

    close_connection()
