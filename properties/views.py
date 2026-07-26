from django.shortcuts import render, redirect , get_object_or_404
from .models import Listing,Home,Contact,Post_Property,Agent,RentalProperty,Plot,Slider_property
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.db import IntegrityError ,connection
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from .forms import ProfileUpdateForm


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check if user exists
        if not User.objects.filter(username=username).exists():
            messages.error(request, "Username does not exist. Please register first.")
            return redirect("register")  # Redirect to registration page

        # Authenticate user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  # Log the user in
            messages.success(request, "Login successful!")
        else:
            messages.error(request, "Incorrect username or password.")
            return redirect("login")  # Redirect back to login page

    return render(request, "properties/login.html")  # Ensure it always returns a response

#user register views
def user_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Please choose another.")
            return redirect("register")

        # Check if passwords match
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        # Create user
        user = User.objects.create_user(username=username, password=password)
        user.save()
        messages.success(request, "Registration successful! You can now log in.")
        return redirect("login")  # Redirect to login page after registration

    return render(request, "properties/register.html")

# user logout views
def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("login")

class LoginRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.user.is_authenticated and not request.path.startswith('/login'):
            return redirect('login')
        return self.get_response(request)


@login_required
def profile(request):
    profile = request.user.profile

    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')  # Reload profile page

    else:
        form = ProfileUpdateForm(instance=profile)

    return render(request, 'properties/profile.html', {'form': form, 'profile': profile, 'user': request.user})

# views for home
@login_required 
def home(request):
    properties = Home.objects.all()
    return render(request, 'properties/home.html', {'properties': properties})

# views for Contact
def contact(request):
    properties = Contact.objects.all()
    context = {"contacts": properties}
    return render(request, 'properties/contact.html')
# views for Aboutus
def about(request):
    return render(request, 'properties/about_us.html')

# views for Post-Property
@login_required
class PostPropertyView(LoginRequiredMixin, TemplateView):
    template_name = 'post_property.html'
def post_property(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        property_type = request.POST.get('property_type')
        sell_or_rent = request.POST.get('sell_or_rent')
        price = request.POST.get('price')
        size = request.POST.get('size')
        bedrooms = request.POST.get('bedrooms')
        bathrooms = request.POST.get('bathrooms')
        outer_space = request.POST.get('outer_space')
        location = request.POST.get('location')
        image = request.FILES.get('image')
        owner_name = request.POST.get('owner_name')
        owner_email = request.POST.get('owner_email')
        owner_phone = request.POST.get('owner_phone')

        property_obj = Post_Property(
            title=title,
            description=description,
            property_type=property_type,
            sell_or_rent=sell_or_rent,
            price=price,
            size=size,
            bedrooms=bedrooms,
            bathrooms=bathrooms,
            outer_space=outer_space,
            location=location,
            image=image,
            owner_name=owner_name,
            owner_email=owner_email,
            owner_phone=owner_phone
        )
        property_obj.save()

        messages.success(request, "Your property has been posted successfully!")

    return render(request, "properties/post_property.html")



#views for Find Agent Page 
@login_required
class FindAgentView(LoginRequiredMixin, TemplateView):
    template_name = 'find_agent.html'
def find_agent(request):
    agents = Agent.objects.all()
    context = {"agents": agents}
    return render(request, "properties/find_agent.html", context)

#views for Buy_home page
@login_required
def buy_homes(request):
    listings = Listing.objects.all()
    context = {"listings": listings}
    query = request.GET.get('q', '')  # Get the search query from request
    listings = Listing.objects.all()  # Prefetch images

    if query:
        listings = listings.filter(title__icontains=query)

    return render(request, 'properties/buy_homes.html', {'listings': listings, 'query': query},context)

#views for sell page 
@login_required
def sell(request):
    properties = Post_Property.objects.filter(sell_or_rent="Sell").order_by('-id')
    
    # Debugging to check if properties are being fetched
    print("Fetched Properties:", properties)
    
    return render(request, "properties/sell.html", {'properties': properties})



### Views for Rentals Page
@login_required
class RentalsView(LoginRequiredMixin, TemplateView):
    template_name = 'rentals.html'
def rentals(request):
    query = request.GET.get('q', '')  # Get search query

    # Fetch properties from RentalProperty model
    rental_list = RentalProperty.objects.filter(available=True).prefetch_related("images")

    # Fetch rental properties from Post_Property model
    posted_rentals = Post_Property.objects.filter(sell_or_rent="Rent")

    # Apply search filter
    if query:
        rental_list = rental_list.filter(title__icontains=query)
        posted_rentals = posted_rentals.filter(title__icontains=query)

    # Combine results
    all_rentals = list(rental_list) + list(posted_rentals)

    return render(request, "properties/rentals.html", {"rentals": all_rentals, "properties": posted_rentals})

# ### Liked_Rentals

@login_required
def like_rental(request, rental_id):
    rental = get_object_or_404(rentals, id=rental_id)
    user = request.user
    
    if user in rental.liked_by.all():
        rental.liked_by.remove(user)  # Unlike if already liked
        liked = False
    else:
        rental.liked_by.add(user)  # Like if not liked
        liked = True

    return JsonResponse({'liked': liked, 'likes_count': rental.liked_by.count()})

@login_required
def liked_rentals(request):
    rentals = request.user.liked_rentals.all()  # Get rentals liked by user
    return render(request, 'properties/liked_rentals.html', {'rentals': rentals})

### views for plats 
@login_required
def plot_list(request):
    plots = Plot.objects.all().order_by('-posted_at')
    return render(request, 'properties/plot_list.html', {'plots': plots})

# Views for Container-Slider Property
@login_required
def property_slider(request):
    # Get all properties from the database. You can also add filtering or ordering here.
    properties = Slider_property.objects.all()
    return render(request, 'properties/container_slider.html', {'properties': properties})


# Rental Detail page
@login_required
def rental_detail(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Insert data into database using raw SQL
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO contact_owner (name, phone, email, message, created_at) VALUES (%s, %s, %s, %s, NOW())",
                [name, phone, email, message]
            )

        messages.success(request, "Your message has been sent successfully!")
        return redirect('rental_detail')  # Reload page to clear form and show success message

    return render(request, 'properties/rental_detail.html')

  # Contact Owner page 

def contact_owner(request):
    return render(request,'properties/contact_owner.html')   