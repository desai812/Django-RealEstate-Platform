from django.contrib import admin
from .models import Home,Contact,Post_Property,Agent,Listing,ListingImage,RentalProperty,RentalImage,Plot,Slider_property
from django.contrib.auth.models import User

# login 
admin.site.unregister(User)
admin.site.register(User)

# Home Admins
@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'content')

# ContactAdmin
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('email', 'phone')
    search_fields = ('email', 'phone')


# Admin for Post-Property
@admin.register(Post_Property)
class Post_PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'property_type', 'sell_or_rent', 'price', 'location', 'owner_name', 'posted_on')
    search_fields = ('title', 'location', 'owner_name')
    list_filter = ('property_type', 'sell_or_rent', 'posted_on')

# Admin for Find Agent Page 
@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('name', 'company_name', 'location', 'phone', 'email','ratings')
    search_fields = ('name', 'company_name', 'location')

#Admin for Buy_homes
class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 1
@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'beds', 'baths', 'location')
    inlines = [ListingImageInline]

#### Admin for Rentals page 

class RentalImageInline(admin.TabularInline):
    model = RentalImage
    extra = 3  # Allow adding 3 images at once

@admin.register(RentalProperty)
class RentalPropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "price", "bedrooms", "bathrooms", "available", "created_at")
    search_fields = ("title", "location")
    list_filter = ("available", "location")
    ordering = ("-created_at",)
    inlines = [RentalImageInline]  # Attach images inline

#### Model for Plot page 

@admin.register(Plot)
class PlotAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'price', 'size', 'posted_at')
    search_fields = ('title', 'location')

# Admin for Container-Slider Property

@admin.register(Slider_property)
class Slider_propertyAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'beds', 'baths', 'size', 'location')


