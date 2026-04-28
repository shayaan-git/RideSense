from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Enquiry, Favorite
from .forms import EnquiryForm
from listings.models import Listing


@login_required
def send_enquiry(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    if listing.seller == request.user:
        messages.warning(request, "You cannot enquire about your own listing.")
        return redirect('listing_detail', pk=listing_id)

    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.user = request.user
            enquiry.listing = listing
            enquiry.save()
            messages.success(request, 'Your enquiry has been sent to the seller!')
        else:
            messages.error(request, 'Please write a message before sending.')
    return redirect('listing_detail', pk=listing_id)


@login_required
def toggle_favorite(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    fav, created = Favorite.objects.get_or_create(user=request.user, listing=listing)
    if not created:
        fav.delete()
        is_fav = False
    else:
        is_fav = True

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'is_favorite': is_fav})

    return redirect(request.META.get('HTTP_REFERER', 'home'))
