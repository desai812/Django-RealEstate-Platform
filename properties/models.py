from django.db import models
from django.contrib.auth.models import User

#Model for login form
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    email_id = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.user.username

# Home
class Home(models.Model):
    title = models.CharField(max_length=200)
    
    
    def __str__(self):
        return self.title
    
# Contact Model
class Contact(models.Model):
    name = models.CharField(max_length=100, help_text="Name of the person contacting.")
    email = models.EmailField(help_text="Email address for contact.")
    phone = models.CharField(max_length=15, help_text="Phone number for contact.")
    message = models.TextField(help_text="Message from the user.")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Date and time when the contact was created.")

    def __str__(self):
        return f"{self.name} - {self.email}"

# Model for Post-Property
class Post_Property(models.Model):
    PROPERTY_TYPE_CHOICES = [
        ('House', 'House'),
        ('Plot', 'Plot'),
        ('Apartment', 'Apartment'),
        ('Commercial', 'Commercial'),
    ]

    SELL_RENT_CHOICES = [
        ('Sell', 'Sell'),
        ('Rent', 'Rent'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    property_type = models.CharField(max_length=50, choices=PROPERTY_TYPE_CHOICES,null=True, blank=True)
    sell_or_rent = models.CharField(max_length=10, choices=SELL_RENT_CHOICES, null=True,blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    size = models.IntegerField ( null=True, blank=True)  # e.g., "1500 sq ft"
    bedrooms = models.IntegerField(null=True, blank=True)
    bathrooms = models.IntegerField(null=True, blank=True)
    outer_space = models.CharField(max_length=255, null=True, blank=True)  # e.g., "Roof, Balcony"
    location = models.CharField(max_length=255,null=True, blank=True)
    image = models.ImageField(upload_to='image')
    owner_name = models.CharField(max_length=255, null=True, blank=True)
    owner_email = models.EmailField(null=True, blank=True)
    owner_phone = models.CharField(max_length=15, null=True,blank=True)
    posted_on = models.DateTimeField(auto_now_add=True,null=True, blank=True)

    def __str__(self):
        return self.title

# model for Find Agent page 
class Agent(models.Model):
    name = models.CharField(max_length=100)
    profile_picture = models.ImageField(upload_to='agent_profiles/',null=True, blank=True)
    company_name = models.CharField(max_length=100,null=True, blank=True)
    specialization = models.CharField(max_length=100,null=True, blank=True)
    sales = models.IntegerField(help_text="Number of sales in the last 12 months",null=True, blank=True)
    ratings = models.IntegerField(null=True, blank=True)
    price_range = models.CharField(max_length=50, help_text="Price range like '10K - 1M'",null=True, blank=True)
    location = models.CharField(max_length=100,null=True, blank=True)
    phone = models.CharField(max_length=15, help_text="Include country code, e.g., +123456789",null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    description = models.TextField(help_text="Brief description about the agent",null=True, blank=True)

    def __str__(self):
        return self.name
    
#model for Buy_homes
class Listing(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=5)
    beds = models.PositiveIntegerField(null=True, blank=True)
    baths = models.PositiveIntegerField(null=True, blank=True)
    sqft = models.PositiveIntegerField(null=True, blank=True)
    location = models.CharField(max_length=200)
    image = models.ImageField(upload_to='property_images/',null=True, blank=True)
    def __str__(self):
        return self.title

class ListingImage(models.Model):
    listing = models.ForeignKey(Listing, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='property_images/',null=True, blank=True)

##### Model for Rentals page 

class RentalProperty(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    bedrooms = models.IntegerField()
    bathrooms = models.IntegerField()
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    liked_by = models.ManyToManyField(User, related_name='liked_rentals', blank=True)  # Users who liked this rental


    def __str__(self):
        return self.title

class RentalImage(models.Model):
    rental = models.ForeignKey(RentalProperty, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="rentals/")

    def __str__(self):
        return f"Image for {self.rental.title}"
    
#### Model for Plot page 

class Plot(models.Model):
    title = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    size = models.CharField(max_length=50)  # Example: "500 Sq. Yards"
    description = models.TextField()
    image = models.ImageField(upload_to="plot_images/")
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# Model for Container-Slider Property

class Slider_property(models.Model):
    name = models.CharField(max_length=200)
    price = models.CharField(max_length=100)  # Storing formatted price string, e.g. "34,48,299 L"
    beds = models.IntegerField()
    baths = models.IntegerField()
    size = models.CharField(max_length=50)    # e.g., "1800 sqft"
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='property_images/')
    
    def __str__(self):
        return self.name

