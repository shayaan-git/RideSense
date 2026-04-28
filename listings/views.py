from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Listing
from .forms import ListingForm
from enquiries.models import Favorite, Enquiry
from enquiries.forms import EnquiryForm


def home(request):
    listings = Listing.objects.filter(status='active')

    # Filters
    query = request.GET.get('q', '').strip()
    brand = request.GET.get('brand', '').strip()
    fuel_type = request.GET.get('fuel_type', '').strip()
    transmission = request.GET.get('transmission', '').strip()
    min_price = request.GET.get('min_price', '').strip()
    max_price = request.GET.get('max_price', '').strip()
    location = request.GET.get('location', '').strip()
    show_filters = request.GET.get('show_filters', '')

    if query:
        listings = listings.filter(
            Q(title__icontains=query) |
            Q(brand__icontains=query) |
            Q(model__icontains=query) |
            Q(location__icontains=query)
        )
    if brand:
        listings = listings.filter(brand__iexact=brand)
    if fuel_type:
        listings = listings.filter(fuel_type=fuel_type)
    if transmission:
        listings = listings.filter(transmission=transmission)
    if min_price:
        try:
            listings = listings.filter(price__gte=float(min_price))
        except ValueError:
            pass
    if max_price:
        try:
            listings = listings.filter(price__lte=float(max_price))
        except ValueError:
            pass
    if location:
        listings = listings.filter(location__icontains=location)

    favorite_ids = set()
    if request.user.is_authenticated:
        favorite_ids = set(
            Favorite.objects.filter(user=request.user).values_list('listing_id', flat=True)
        )

    all_brands = Listing.objects.filter(status='active').values_list('brand', flat=True).distinct().order_by('brand')
    total_listings = Listing.objects.filter(status='active').count()

    has_filter = any([query, brand, fuel_type, transmission, min_price, max_price, location])

    return render(request, 'home.html', {
        'listings': listings,
        'favorite_ids': favorite_ids,
        'query': query,
        'brand': brand,
        'fuel_type': fuel_type,
        'transmission': transmission,
        'min_price': min_price,
        'max_price': max_price,
        'location': location,
        'all_brands': all_brands,
        'total_count': listings.count(),
        'total_listings': total_listings,
        'show_filters': show_filters or has_filter,
        'has_filter': has_filter,
    })


def listing_detail(request, pk):
    listing = get_object_or_404(Listing, pk=pk)
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, listing=listing).exists()

    enquiries = []
    if request.user.is_authenticated and request.user == listing.seller:
        enquiries = listing.enquiries.all().select_related('user')

    enquiry_form = EnquiryForm()
    related = Listing.objects.filter(
        status='active', brand=listing.brand
    ).exclude(pk=pk)[:4]

    return render(request, 'listings/listing_detail.html', {
        'listing': listing,
        'is_favorite': is_favorite,
        'enquiries': enquiries,
        'enquiry_form': enquiry_form,
        'related': related,
    })


@login_required
def listing_create(request):
    form = ListingForm(request.POST or None, initial={'year': 2020, 'mileage': 45000, 'price': 450000})
    if request.method == 'POST':
        if form.is_valid():
            listing = form.save(commit=False)
            listing.seller = request.user
            listing.save()
            messages.success(request, 'Your listing has been posted successfully!')
            return redirect('listing_detail', pk=listing.pk)
        else:
            messages.error(request, 'Please fix the errors below.')
    return render(request, 'listings/listing_form.html', {'form': form, 'action': 'Create'})


@login_required
def listing_edit(request, pk):
    listing = get_object_or_404(Listing, pk=pk, seller=request.user)
    form = ListingForm(request.POST or None, instance=listing)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Listing updated successfully!')
            return redirect('listing_detail', pk=listing.pk)
        else:
            messages.error(request, 'Please fix the errors below.')
    return render(request, 'listings/listing_form.html', {
        'form': form, 'action': 'Edit', 'listing': listing
    })


@login_required
def listing_delete(request, pk):
    listing = get_object_or_404(Listing, pk=pk, seller=request.user)
    if request.method == 'POST':
        listing.delete()
        messages.success(request, 'Listing deleted successfully.')
        return redirect('dashboard')
    return render(request, 'listings/listing_confirm_delete.html', {'listing': listing})


@login_required
def dashboard(request):
    user_listings = Listing.objects.filter(seller=request.user).order_by('-created_at')
    enquiries_received = Enquiry.objects.filter(
        listing__seller=request.user
    ).select_related('user', 'listing').order_by('-created_at')

    return render(request, 'listings/dashboard.html', {
        'user_listings': user_listings,
        'enquiries_received': enquiries_received,
        'listings_count': user_listings.count(),
        'enquiries_count': enquiries_received.count(),
        'active_count': user_listings.filter(status='active').count(),
    })


@login_required
def favorites(request):
    user_favorites = Favorite.objects.filter(
        user=request.user
    ).select_related('listing').order_by('-created_at')
    favorite_ids = set(f.listing_id for f in user_favorites)

    return render(request, 'listings/favorites.html', {
        'favorites': user_favorites,
        'favorite_ids': favorite_ids,
    })
