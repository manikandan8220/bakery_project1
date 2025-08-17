from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def home(request):
    carousel_items = [
        {
            'image': 'images/car1.png',
            'title': 'Baked with Love, Served with Joy',
            'description': 'Freshly baked breads, cakes, and pastries made only with the finest ingredients',
            'link': '#'
        },
        {
            'image': 'images/car2.png',
            'title': 'Baked with Love, Served with Joy',
            'description': 'Freshly baked breads, cakes, and pastries made only with the finest ingredients',
            'link': '#'
        },
        {
            'image': 'images/car3.png',
            'title': 'Baked with Love, Served with Joy',
            'description': 'Freshly baked breads, cakes, and pastries made only with the finest ingredients',
            'link': '#'
        },
        {
            'image': 'images/car4.png',
            'title': 'Baked with Love, Served with Joy',
            'description': 'Freshly baked breads, cakes, and pastries made only with the finest ingredients',
            'link': '#'
        }
    ]

    why_choose_us = [
        {
            "image": "images/s1.png",
            "title": "Fresh, Handcrafted Daily",
            "description": "Every morning, our bakers start early to bring you the freshest breads, pastries, and cakes—made from scratch using real, wholesome ingredients."
        },
        {
            "image": "images/s2.png",
            "title": "Locally Sourced Ingredients",
            "description": "We partner with local farmers to bring you the best seasonal produce."
        },
        {
            "image": "images/s3.png",
            "title": "Unique & Custom Creations",
            "description": "From classic favorites to one-of-a-kind creations, we offer something special."
        },
        {
            "image": "images/s4.png",
            "title": "Warm, Welcoming Atmosphere",
            "description": "We’re more than just a bakery; we’re a place to gather and connect."
        },
        {
            "image": "images/s5.png",
            "title": "Passion for Excellence",
            "description": "Baking is our passion, and excellence is our goal in every creation."
        }
    ]

    faqs = [
        {
            "question": "What kind of content do you post on your blog?",
            "answer": "We share a variety of content including baking tips, behind-the-scenes stories from our bakery, seasonal updates, recipes, product highlights, and community events."
        },
        {
            "question": "How often do you update the blog?",
            "answer": "We aim to post new content at least once or twice a month. Check back regularly or subscribe to our newsletter for updates!"
        },
        {
            "question": "Can I request a blog topic or recipe?",
            "answer": "Absolutely! We love hearing from our readers. If there's a recipe or topic you'd like us to cover, feel free to contact us or leave a comment on a blog post."
        },
        {
            "question": "Are the recipes you share easy to follow for beginners?",
            "answer": "Yes! We include clear instructions, tips, and sometimes even step-by-step photos to help bakers of all levels enjoy the process."
        },
        {
            "question": "Do you feature guest posts or collaborations?",
            "answer": "We’re open to collaborating with local chefs, food bloggers, and other creative talents."
        }
    ]

    return render(request, "home.html", {
        "carousel_items": carousel_items,
        "why_choose_us": why_choose_us,
        "faqs": faqs,
    })




def about(request):
    return render(request, 'about.html')



def products(request):
    return render(request, 'products.html')

def products(request):
    products = [
        {"name": "CAKES", "count": "20 TYPES", "img": "pro1.png", "url": "cakes"},
        {"name": "PASTRIES", "count": "12 TYPES", "img": "pro2.png", "url": "cakes"},
        {"name": "SWEETS", "count": "25 TYPES", "img": "pro3.png", "url": "sweets"},
        {"name": "GIFT BOX", "count": "10 TYPES", "img": "pro4.png", "url": "cakes"},
        {"name": "SEVORIES", "count": "34 TYPES", "img": "pro5.png", "url": "cookie"},
        {"name": "BREADS", "count": "14 TYPES", "img": "pro6.png", "url": "cookie"},
        {"name": "BREADS", "count": "14 TYPES", "img": "pro7.png", "url": "cookie"},
        {"name": "BREADS", "count": "14 TYPES", "img": "pro8.png", "url": "cakes"},
        {"name": "BREADS", "count": "14 TYPES", "img": "pro9.png", "url": "cakes"},
        {"name": "BREADS", "count": "14 TYPES", "img": "pro10.png", "url": "cookie"},
        {"name": "BREADS", "count": "14 TYPES", "img": "pro11.png", "url": "sweets"},
        {"name": "BREADS", "count": "14 TYPES", "img": "pro12.png", "url": "cookie"},
    ]
    return render(request, "products.html", {"products": products})

def blog(request):
    return render(request, 'blog.html')

def contact(request):
    return render(request, 'contact.html')

def login_view(request):
    return render(request, 'login.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name}!")
            return redirect('home')  
        else:
            messages.error(request, "Invalid email or password. Please try again.")
    return render(request, 'login.html')


def register_view(request):
    return render(request, 'register.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login
from .forms import RegisterForm

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']

            if User.objects.filter(username=email).exists():
                messages.error(request, "Email is already registered.")
            else:
                user = User.objects.create_user(
                    username=email,
                    email=email,
                    password=password,
                    first_name=first_name,
                    last_name=last_name
                )
                messages.success(request, "Registration successful! Please login.")
                return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})



def cakes(request):
    return render(request, 'cakes.html')

def cakes(request):
    products = [
        {"id": 1, "name": "BLACK FOREST CAKE", "price": "₹600 PER KG", "img": "cak1.png"},
        {"id": 2, "name": "PASTRIES", "price": "12 TYPES", "img": "cak2.png"},
        {"id": 3, "name": "SWEETS", "price": "25 TYPES", "img": "cak3.png"},
        {"id": 4, "name": "GIFT BOX", "price": "10 TYPES", "img": "cak4.png"},
        {"id": 5, "name": "SEVORIES", "price": "34 TYPES", "img": "cak5.png"},
        {"id": 6, "name": "BREADS", "price": "14 TYPES", "img": "cak6.png"},
        {"id": 7, "name": "BREADS", "price": "14 TYPES", "img": "cak7.png"},
        {"id": 8, "name": "BREADS", "price": "14 TYPES", "img": "cak8.png"},
        {"id": 9, "name": "BREADS", "price": "14 TYPES", "img": "cak9.png"},
        {"id": 10, "name": "BREADS", "price": "14 TYPES", "img": "cak10.png"},
        {"id": 11, "name": "PASTRIES", "price": "12 TYPES", "img": "cak11.png"},
        {"id": 12, "name": "PASTRIES", "price": "12 TYPES", "img": "cak12.png"},
        {"id": 13, "name": "PASTRIES", "price": "12 TYPES", "img": "cak13.png"},
        {"id": 14, "name": "PASTRIES", "price": "12 TYPES", "img": "cak4.png"},
        {"id": 15, "name": "PASTRIES", "price": "12 TYPES", "img": "cak15.png"},
        {"id": 16, "name": "PASTRIES", "price": "12 TYPES", "img": "cak16.png"},
        {"id": 17, "name": "PASTRIES", "price": "12 TYPES", "img": "cak17.png"},
        {"id": 18, "name": "PASTRIES", "price": "12 TYPES", "img": "cak18.png"},
    ]
    return render(request, 'cakes.html', {"products": products})

def sweets(request):
    return render(request, 'sweets.html')

def sweets(request):
    products = [
        {"id": 1, "name": "BLACK FOREST CAKE", "price": "₹600 PER KG", "img": "sw1.png"},
        {"id": 2, "name": "PASTRIES", "price": "12 TYPES", "img": "sw2.png"},
        {"id": 3, "name": "SWEETS", "price": "25 TYPES", "img": "sw3.png"},
        {"id": 4, "name": "GIFT BOX", "price": "10 TYPES", "img": "sw4.png"},
        {"id": 5, "name": "SEVORIES", "price": "34 TYPES", "img": "sw5.png"},
        {"id": 6, "name": "BREADS", "price": "14 TYPES", "img": "sw6.png"},
        {"id": 7, "name": "BREADS", "price": "14 TYPES", "img": "sw7.png"},
        {"id": 8, "name": "BREADS", "price": "14 TYPES", "img": "sw8.png"},
        {"id": 9, "name": "BREADS", "price": "14 TYPES", "img": "sw9.png"},
        {"id": 10, "name": "BREADS", "price": "14 TYPES", "img": "sw10.png"},
        {"id": 11, "name": "PASTRIES", "price": "12 TYPES", "img": "sw11.png"},
        {"id": 12, "name": "PASTRIES", "price": "12 TYPES", "img": "sw12.png"},
    ]
    return render(request, 'sweets.html', {"products": products})

def cookie(request):
    return render(request, 'cookie.html')

def cookie(request):
    products = [
        {"id": 1, "name": "BLACK FOREST CAKE", "price": "₹600 PER KG", "img": "coo1.png"},
        {"id": 2, "name": "PASTRIES", "price": "12 TYPES", "img": "coo2.png"},
        {"id": 3, "name": "SWEETS", "price": "25 TYPES", "img": "coo3.png"},
        {"id": 4, "name": "GIFT BOX", "price": "10 TYPES", "img": "coo4.png"},
        {"id": 5, "name": "SEVORIES", "price": "34 TYPES", "img": "coo5.png"},
        {"id": 6, "name": "BREADS", "price": "14 TYPES", "img": "coo6.png"},
        {"id": 7, "name": "BREADS", "price": "14 TYPES", "img": "coo7.png"},
        {"id": 8, "name": "BREADS", "price": "14 TYPES", "img": "coo8.png"},
        {"id": 9, "name": "BREADS", "price": "14 TYPES", "img": "coo9.png"},
        {"id": 10, "name": "BREADS", "price": "14 TYPES", "img": "coo10.png"},
        {"id": 11, "name": "PASTRIES", "price": "12 TYPES", "img": "coo11.png"},
        {"id": 12, "name": "PASTRIES", "price": "12 TYPES", "img": "coo12.png"},
    ]
    return render(request, 'cookie.html', {"products": products})

def detail(request):
    return render(request, 'detail.html')

def wishlist(request):
    return render(request, 'wishlist.html')

def payment(request):
    return render(request, 'payment.html')

from django.shortcuts import render, redirect
from .models import Address

def order(request):
    if request.method == "POST":
        name = request.POST.get("name")
        location = request.POST.get("location")
        mobile = request.POST.get("mobile")
        notes = request.POST.get("notes")
        address = request.POST.get("address")

        # Save in DB
        Address.objects.create(
            name=name,
            location=location,
            mobile=mobile,
            notes=notes,
            address=address
        )

        return redirect("order") 

    return render(request, "order.html")











def order(request):
    return render(request, 'order.html')

import random
from datetime import datetime, timedelta
from django.shortcuts import render

def order(request):
    now = datetime.now()
    placed_time = now.strftime("%d-%m-%Y %I:%M %p")
    billing_time = (now + timedelta(minutes=random.randint(10, 30))).strftime("%d-%m-%Y %I:%M %p")
    loading_time = (now + timedelta(minutes=random.randint(31, 60))).strftime("%d-%m-%Y %I:%M %p")
    delivery_time = (now + timedelta(minutes=random.randint(61, 120))).strftime("%d-%m-%Y %I:%M %p")

    context = {
        "product_id": random.randint(1000, 9999),
        "order_date": now.strftime("%d-%m-%Y"),
        "delivery_date": (now + timedelta(days=1)).strftime("%d-%m-%Y"),
        "tracking_id": f"TRK{random.randint(10000,99999)}",
        "status": 4, 
        "placed_time": placed_time,
        "billing_time": billing_time,
        "loading_time": loading_time,
        "delivery_time": delivery_time,
    }
    return render(request, "order.html", context)
