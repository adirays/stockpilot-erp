import random
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.inventory.models import Category, Product, StockMovement
from apps.purchase.models import Supplier, PurchaseOrder, PurchaseOrderItem
from apps.sales.models import Customer, SalesOrder, SalesOrderItem

User = get_user_model()

class Command(BaseCommand):
    help = 'Seed the database with PC components data (₹ INR)'

    def handle(self, *args, **kwargs):
        self.stdout.write('🌱 Seeding PC components data (₹ INR)...')

        # ========== CATEGORIES ==========
        categories = [
            {'name': 'CPUs', 'description': 'Central Processing Units'},
            {'name': 'GPUs', 'description': 'Graphics Processing Units'},
            {'name': 'RAM', 'description': 'Memory Modules'},
            {'name': 'Motherboards', 'description': 'System Boards'},
            {'name': 'Storage', 'description': 'SSD, HDD, NVMe'},
            {'name': 'Power Supplies', 'description': 'PSUs'},
            {'name': 'Cooling', 'description': 'CPU Coolers, Fans, AIOs'},
            {'name': 'Cases', 'description': 'PC Cases'},
            {'name': 'Monitors', 'description': 'Displays'},
            {'name': 'Peripherals', 'description': 'Keyboards, Mice, Headsets'},
        ]

        category_objs = {}
        for cat in categories:
            obj, created = Category.objects.get_or_create(
                name=cat['name'],
                defaults={'description': cat['description']}
            )
            category_objs[cat['name']] = obj
            self.stdout.write(f'  ✅ Category: {cat["name"]}')

        # ========== SUPPLIERS ==========
        suppliers_data = [
            {'name': 'Intel Corporation', 'email': 'sales@intel.com', 'phone': '+91-80-1234-5678'},
            {'name': 'AMD', 'email': 'sales@amd.com', 'phone': '+91-80-2345-6789'},
            {'name': 'NVIDIA', 'email': 'sales@nvidia.com', 'phone': '+91-80-3456-7890'},
            {'name': 'Corsair', 'email': 'sales@corsair.com', 'phone': '+91-80-4567-8901'},
            {'name': 'Samsung Electronics', 'email': 'sales@samsung.com', 'phone': '+91-80-5678-9012'},
            {'name': 'ASUS', 'email': 'sales@asus.com', 'phone': '+91-80-6789-0123'},
            {'name': 'MSI', 'email': 'sales@msi.com', 'phone': '+91-80-7890-1234'},
            {'name': 'Gigabyte', 'email': 'sales@gigabyte.com', 'phone': '+91-80-8901-2345'},
            {'name': 'Noctua', 'email': 'sales@noctua.at', 'phone': '+91-80-9012-3456'},
            {'name': 'Seagate', 'email': 'sales@seagate.com', 'phone': '+91-80-0123-4567'},
            {'name': 'WD', 'email': 'sales@wd.com', 'phone': '+91-80-1234-5678'},
            {'name': 'NZXT', 'email': 'sales@nzxt.com', 'phone': '+91-80-2345-6789'},
            {'name': 'Lian Li', 'email': 'sales@lianli.com', 'phone': '+91-80-3456-7890'},
        ]

        supplier_objs = {}
        for sup in suppliers_data:
            obj, created = Supplier.objects.get_or_create(
                name=sup['name'],
                defaults={
                    'email': sup['email'],
                    'phone': sup['phone'],
                    'address': f'{sup["name"]}, Bangalore, India',
                    'is_active': True,
                }
            )
            supplier_objs[sup['name']] = obj
            self.stdout.write(f'  ✅ Supplier: {sup["name"]}')

        # ========== CUSTOMERS ==========
        customers_data = [
            {'name': 'TechWorld Solutions', 'email': 'orders@techworld.com', 'phone': '+91-22-1111-2222'},
            {'name': 'PC Master Race Store', 'email': 'orders@pcmasterrace.com', 'phone': '+91-22-2222-3333'},
            {'name': 'GamerPro Systems', 'email': 'orders@gamerpro.com', 'phone': '+91-22-3333-4444'},
            {'name': 'Enterprise IT Solutions', 'email': 'orders@enterpriseit.com', 'phone': '+91-22-4444-5555'},
            {'name': 'Digital Workstation Inc.', 'email': 'orders@digitalws.com', 'phone': '+91-22-5555-6666'},
            {'name': 'Neon Gaming Zone', 'email': 'orders@neongaming.com', 'phone': '+91-22-6666-7777'},
        ]

        customer_objs = {}
        for cust in customers_data:
            obj, created = Customer.objects.get_or_create(
                name=cust['name'],
                defaults={
                    'email': cust['email'],
                    'phone': cust['phone'],
                    'address': f'{cust["name"]}, Mumbai, India',
                    'is_active': True,
                }
            )
            customer_objs[cust['name']] = obj
            self.stdout.write(f'  ✅ Customer: {cust["name"]}')

        # ========== PRODUCTS (₹ INR) ==========
        products_data = [
            # CPUs
            {'sku': 'CPU-001', 'name': 'Intel Core i9-14900K', 'category': 'CPUs', 'unit_price': 58999, 'stock': 25, 'reorder': 10},
            {'sku': 'CPU-002', 'name': 'Intel Core i7-14700K', 'category': 'CPUs', 'unit_price': 40999, 'stock': 35, 'reorder': 15},
            {'sku': 'CPU-003', 'name': 'AMD Ryzen 9 7950X', 'category': 'CPUs', 'unit_price': 54999, 'stock': 20, 'reorder': 10},
            {'sku': 'CPU-004', 'name': 'AMD Ryzen 7 7800X3D', 'category': 'CPUs', 'unit_price': 44999, 'stock': 30, 'reorder': 12},
            {'sku': 'CPU-005', 'name': 'Intel Core i5-14600K', 'category': 'CPUs', 'unit_price': 31999, 'stock': 45, 'reorder': 20},
            {'sku': 'CPU-006', 'name': 'AMD Ryzen 5 7600X', 'category': 'CPUs', 'unit_price': 24999, 'stock': 50, 'reorder': 25},
            {'sku': 'CPU-007', 'name': 'Intel Core i9-13900K', 'category': 'CPUs', 'unit_price': 52999, 'stock': 15, 'reorder': 8},

            # GPUs
            {'sku': 'GPU-001', 'name': 'NVIDIA RTX 4090 24GB', 'category': 'GPUs', 'unit_price': 159999, 'stock': 15, 'reorder': 5},
            {'sku': 'GPU-002', 'name': 'NVIDIA RTX 4080 SUPER 16GB', 'category': 'GPUs', 'unit_price': 99999, 'stock': 25, 'reorder': 8},
            {'sku': 'GPU-003', 'name': 'AMD RX 7900 XTX 24GB', 'category': 'GPUs', 'unit_price': 99999, 'stock': 20, 'reorder': 8},
            {'sku': 'GPU-004', 'name': 'NVIDIA RTX 4070 Ti SUPER 16GB', 'category': 'GPUs', 'unit_price': 79999, 'stock': 30, 'reorder': 10},
            {'sku': 'GPU-005', 'name': 'AMD RX 7800 XT 16GB', 'category': 'GPUs', 'unit_price': 49999, 'stock': 25, 'reorder': 10},
            {'sku': 'GPU-006', 'name': 'NVIDIA RTX 4060 Ti 8GB', 'category': 'GPUs', 'unit_price': 39999, 'stock': 40, 'reorder': 15},

            # RAM
            {'sku': 'RAM-001', 'name': 'Corsair Vengeance 32GB DDR5 6000MHz', 'category': 'RAM', 'unit_price': 14999, 'stock': 40, 'reorder': 15},
            {'sku': 'RAM-002', 'name': 'G.Skill Trident Z5 64GB DDR5 6000MHz', 'category': 'RAM', 'unit_price': 25999, 'stock': 20, 'reorder': 8},
            {'sku': 'RAM-003', 'name': 'Corsair Vengeance 16GB DDR5 5600MHz', 'category': 'RAM', 'unit_price': 8999, 'stock': 50, 'reorder': 20},
            {'sku': 'RAM-004', 'name': 'Kingston Fury 32GB DDR4 3200MHz', 'category': 'RAM', 'unit_price': 10999, 'stock': 35, 'reorder': 15},
            {'sku': 'RAM-005', 'name': 'Corsair Dominator 32GB DDR5 6600MHz', 'category': 'RAM', 'unit_price': 19999, 'stock': 15, 'reorder': 5},

            # Motherboards
            {'sku': 'MB-001', 'name': 'ASUS ROG Maximus Z790 Hero', 'category': 'Motherboards', 'unit_price': 59999, 'stock': 15, 'reorder': 5},
            {'sku': 'MB-002', 'name': 'MSI MAG Z790 Tomahawk WiFi', 'category': 'Motherboards', 'unit_price': 27999, 'stock': 25, 'reorder': 10},
            {'sku': 'MB-003', 'name': 'ASUS TUF Gaming B760-Plus WiFi', 'category': 'Motherboards', 'unit_price': 18999, 'stock': 30, 'reorder': 12},
            {'sku': 'MB-004', 'name': 'Gigabyte B650 AORUS Elite AX', 'category': 'Motherboards', 'unit_price': 22999, 'stock': 25, 'reorder': 10},
            {'sku': 'MB-005', 'name': 'MSI PRO Z790-A WiFi', 'category': 'Motherboards', 'unit_price': 20999, 'stock': 20, 'reorder': 8},

            # Storage
            {'sku': 'SSD-001', 'name': 'Samsung 990 PRO 2TB NVMe', 'category': 'Storage', 'unit_price': 16999, 'stock': 40, 'reorder': 15},
            {'sku': 'SSD-002', 'name': 'Samsung 990 PRO 1TB NVMe', 'category': 'Storage', 'unit_price': 11999, 'stock': 50, 'reorder': 20},
            {'sku': 'SSD-003', 'name': 'Western Digital SN850X 2TB NVMe', 'category': 'Storage', 'unit_price': 15999, 'stock': 35, 'reorder': 15},
            {'sku': 'SSD-004', 'name': 'Seagate FireCuda 530 1TB NVMe', 'category': 'Storage', 'unit_price': 9999, 'stock': 45, 'reorder': 20},
            {'sku': 'SSD-005', 'name': 'Samsung 870 EVO 1TB SATA SSD', 'category': 'Storage', 'unit_price': 8499, 'stock': 30, 'reorder': 15},

            # Power Supplies
            {'sku': 'PSU-001', 'name': 'Corsair RM1000x 1000W ATX 3.0', 'category': 'Power Supplies', 'unit_price': 24999, 'stock': 20, 'reorder': 8},
            {'sku': 'PSU-002', 'name': 'Corsair RM850x 850W ATX 3.0', 'category': 'Power Supplies', 'unit_price': 18999, 'stock': 30, 'reorder': 10},
            {'sku': 'PSU-003', 'name': 'Seasonic Focus GX-750 750W', 'category': 'Power Supplies', 'unit_price': 13999, 'stock': 35, 'reorder': 12},
            {'sku': 'PSU-004', 'name': 'Corsair RM750e 750W', 'category': 'Power Supplies', 'unit_price': 11999, 'stock': 25, 'reorder': 10},

            # Cooling
            {'sku': 'CLR-001', 'name': 'Noctua NH-D15 Chromax Black', 'category': 'Cooling', 'unit_price': 11999, 'stock': 25, 'reorder': 10},
            {'sku': 'CLR-002', 'name': 'Corsair H150i Elite Capellix 360mm AIO', 'category': 'Cooling', 'unit_price': 18999, 'stock': 15, 'reorder': 5},
            {'sku': 'CLR-003', 'name': 'Noctua NF-A12x25 PWM 120mm Fan', 'category': 'Cooling', 'unit_price': 3299, 'stock': 60, 'reorder': 25},
            {'sku': 'CLR-004', 'name': 'Cooler Master Hyper 212 Black', 'category': 'Cooling', 'unit_price': 4999, 'stock': 40, 'reorder': 20},

            # Cases
            {'sku': 'CASE-001', 'name': 'Corsair 5000D Airflow', 'category': 'Cases', 'unit_price': 15499, 'stock': 20, 'reorder': 8},
            {'sku': 'CASE-002', 'name': 'NZXT H7 Flow', 'category': 'Cases', 'unit_price': 12999, 'stock': 25, 'reorder': 10},
            {'sku': 'CASE-003', 'name': 'Lian Li O11 Dynamic Evo', 'category': 'Cases', 'unit_price': 15999, 'stock': 15, 'reorder': 5},
            {'sku': 'CASE-004', 'name': 'Corsair 4000D Airflow', 'category': 'Cases', 'unit_price': 9999, 'stock': 30, 'reorder': 12},

            # Monitors
            {'sku': 'MON-001', 'name': 'ASUS ROG Swift 27" 4K 144Hz', 'category': 'Monitors', 'unit_price': 89999, 'stock': 10, 'reorder': 3},
            {'sku': 'MON-002', 'name': 'Samsung Odyssey G7 27" 1440p 240Hz', 'category': 'Monitors', 'unit_price': 49999, 'stock': 15, 'reorder': 5},
            {'sku': 'MON-003', 'name': 'LG UltraGear 27" 1440p 165Hz', 'category': 'Monitors', 'unit_price': 34999, 'stock': 20, 'reorder': 8},
        ]

        product_objs = {}
        for prod in products_data:
            category = category_objs[prod['category']]
            supplier = random.choice(list(supplier_objs.values()))

            obj, created = Product.objects.get_or_create(
                sku=prod['sku'],
                defaults={
                    'name': prod['name'],
                    'category': category,
                    'supplier': supplier,
                    'unit_price': prod['unit_price'],
                    'current_stock': prod['stock'],
                    'reorder_level': prod['reorder'],
                    'description': f'{prod["name"]} — High-performance PC component',
                    'is_active': True,
                }
            )
            product_objs[prod['sku']] = obj
            self.stdout.write(f'  ✅ Product: {prod["sku"]} - {prod["name"]}')

        # ========== SAMPLE PURCHASE ORDERS ==========
        self.stdout.write('\n📦 Creating sample Purchase Orders...')

        # Get a superuser
        admin_user = User.objects.filter(is_superuser=True).first()
        if not admin_user:
            admin_user = User.objects.create_superuser('admin', 'admin@admin.com', 'admin123')

        # PO 1: Intel CPUs
        po1 = PurchaseOrder.objects.create(
            po_number='PO-2026-0001',
            supplier=supplier_objs['Intel Corporation'],
            status='RECEIVED',
            total_amount=0,
            notes='Initial CPU stock order',
            created_by=admin_user,
        )
        items = [
            {'product': product_objs['CPU-001'], 'quantity': 10, 'unit_price': 56999},
            {'product': product_objs['CPU-002'], 'quantity': 15, 'unit_price': 38999},
            {'product': product_objs['CPU-005'], 'quantity': 20, 'unit_price': 29999},
        ]
        total = 0
        for item in items:
            PurchaseOrderItem.objects.create(
                purchase_order=po1,
                product=item['product'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total=item['quantity'] * item['unit_price'],
            )
            total += item['quantity'] * item['unit_price']
        po1.total_amount = total
        po1.save()
        self.stdout.write(f'  ✅ PO-2026-0001: Intel CPUs (₹{total:,.2f})')

        # PO 2: NVIDIA GPUs
        po2 = PurchaseOrder.objects.create(
            po_number='PO-2026-0002',
            supplier=supplier_objs['NVIDIA'],
            status='APPROVED',
            total_amount=0,
            notes='GPU restock',
            created_by=admin_user,
        )
        items = [
            {'product': product_objs['GPU-001'], 'quantity': 5, 'unit_price': 149999},
            {'product': product_objs['GPU-002'], 'quantity': 10, 'unit_price': 94999},
            {'product': product_objs['GPU-004'], 'quantity': 15, 'unit_price': 74999},
        ]
        total = 0
        for item in items:
            PurchaseOrderItem.objects.create(
                purchase_order=po2,
                product=item['product'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total=item['quantity'] * item['unit_price'],
            )
            total += item['quantity'] * item['unit_price']
        po2.total_amount = total
        po2.save()
        self.stdout.write(f'  ✅ PO-2026-0002: NVIDIA GPUs (₹{total:,.2f})')

        # PO 3: Corsair RAM + PSU
        po3 = PurchaseOrder.objects.create(
            po_number='PO-2026-0003',
            supplier=supplier_objs['Corsair'],
            status='SUBMITTED',
            total_amount=0,
            notes='RAM and PSU restock',
            created_by=admin_user,
        )
        items = [
            {'product': product_objs['RAM-001'], 'quantity': 20, 'unit_price': 13999},
            {'product': product_objs['RAM-003'], 'quantity': 25, 'unit_price': 7999},
            {'product': product_objs['PSU-001'], 'quantity': 10, 'unit_price': 22999},
            {'product': product_objs['PSU-002'], 'quantity': 15, 'unit_price': 16999},
        ]
        total = 0
        for item in items:
            PurchaseOrderItem.objects.create(
                purchase_order=po3,
                product=item['product'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total=item['quantity'] * item['unit_price'],
            )
            total += item['quantity'] * item['unit_price']
        po3.total_amount = total
        po3.save()
        self.stdout.write(f'  ✅ PO-2026-0003: Corsair RAM + PSU (₹{total:,.2f})')

        # PO 4: Samsung Storage
        po4 = PurchaseOrder.objects.create(
            po_number='PO-2026-0004',
            supplier=supplier_objs['Samsung Electronics'],
            status='DRAFT',
            total_amount=0,
            notes='SSD stock order',
            created_by=admin_user,
        )
        items = [
            {'product': product_objs['SSD-001'], 'quantity': 15, 'unit_price': 15999},
            {'product': product_objs['SSD-002'], 'quantity': 20, 'unit_price': 10999},
        ]
        total = 0
        for item in items:
            PurchaseOrderItem.objects.create(
                purchase_order=po4,
                product=item['product'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total=item['quantity'] * item['unit_price'],
            )
            total += item['quantity'] * item['unit_price']
        po4.total_amount = total
        po4.save()
        self.stdout.write(f'  ✅ PO-2026-0004: Samsung SSDs (₹{total:,.2f})')

        # ========== SAMPLE SALES ORDERS ==========
        self.stdout.write('\n📦 Creating sample Sales Orders...')

        # SO 1: TechWorld Solutions
        so1 = SalesOrder.objects.create(
            so_number='SO-2026-0001',
            customer=customer_objs['TechWorld Solutions'],
            status='SHIPPED',
            total_amount=0,
            notes='Gaming PC components for system build',
            created_by=admin_user,
        )
        items = [
            {'product': product_objs['CPU-001'], 'quantity': 3, 'unit_price': 58999},
            {'product': product_objs['GPU-001'], 'quantity': 3, 'unit_price': 159999},
            {'product': product_objs['RAM-001'], 'quantity': 6, 'unit_price': 14999},
            {'product': product_objs['SSD-001'], 'quantity': 3, 'unit_price': 16999},
        ]
        total = 0
        for item in items:
            SalesOrderItem.objects.create(
                sales_order=so1,
                product=item['product'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total=item['quantity'] * item['unit_price'],
            )
            total += item['quantity'] * item['unit_price']
        so1.total_amount = total
        so1.save()
        self.stdout.write(f'  ✅ SO-2026-0001: TechWorld Solutions (₹{total:,.2f})')

        # SO 2: PC Master Race Store
        so2 = SalesOrder.objects.create(
            so_number='SO-2026-0002',
            customer=customer_objs['PC Master Race Store'],
            status='CONFIRMED',
            total_amount=0,
            notes='High-end PC components',
            created_by=admin_user,
        )
        items = [
            {'product': product_objs['CPU-003'], 'quantity': 5, 'unit_price': 54999},
            {'product': product_objs['GPU-003'], 'quantity': 5, 'unit_price': 99999},
            {'product': product_objs['RAM-002'], 'quantity': 5, 'unit_price': 25999},
            {'product': product_objs['MB-001'], 'quantity': 5, 'unit_price': 59999},
        ]
        total = 0
        for item in items:
            SalesOrderItem.objects.create(
                sales_order=so2,
                product=item['product'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total=item['quantity'] * item['unit_price'],
            )
            total += item['quantity'] * item['unit_price']
        so2.total_amount = total
        so2.save()
        self.stdout.write(f'  ✅ SO-2026-0002: PC Master Race Store (₹{total:,.2f})')

        # SO 3: GamerPro Systems
        so3 = SalesOrder.objects.create(
            so_number='SO-2026-0003',
            customer=customer_objs['GamerPro Systems'],
            status='DRAFT',
            total_amount=0,
            notes='Mid-range gaming components',
            created_by=admin_user,
        )
        items = [
            {'product': product_objs['CPU-005'], 'quantity': 10, 'unit_price': 31999},
            {'product': product_objs['GPU-005'], 'quantity': 10, 'unit_price': 49999},
            {'product': product_objs['RAM-003'], 'quantity': 10, 'unit_price': 8999},
            {'product': product_objs['SSD-004'], 'quantity': 10, 'unit_price': 9999},
        ]
        total = 0
        for item in items:
            SalesOrderItem.objects.create(
                sales_order=so3,
                product=item['product'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total=item['quantity'] * item['unit_price'],
            )
            total += item['quantity'] * item['unit_price']
        so3.total_amount = total
        so3.save()
        self.stdout.write(f'  ✅ SO-2026-0003: GamerPro Systems (₹{total:,.2f})')

        # ========== SUMMARY ==========
        self.stdout.write('\n' + '=' * 60)
        self.stdout.write('🎉 SEEDING COMPLETE!')
        self.stdout.write('=' * 60)
        self.stdout.write(f'  📊 Products: {Product.objects.count()}')
        self.stdout.write(f'  📦 Categories: {Category.objects.count()}')
        self.stdout.write(f'  🏢 Suppliers: {Supplier.objects.count()}')
        self.stdout.write(f'  👥 Customers: {Customer.objects.count()}')
        self.stdout.write(f'  📄 Purchase Orders: {PurchaseOrder.objects.count()}')
        self.stdout.write(f'  🧾 Sales Orders: {SalesOrder.objects.count()}')
        self.stdout.write('=' * 60)
        self.stdout.write('✅ Log in with: aditya / adi@123')