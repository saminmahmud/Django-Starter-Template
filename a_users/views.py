from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from allauth.account.models import EmailAddress
from a_users.forms import ChangeAvatarForm
from django.contrib.auth import logout


@login_required
def profile_view(request):
    form = ChangeAvatarForm(instance=request.user)
    email_address = EmailAddress.objects.get(user=request.user, email=request.user.email)
    if request.method == 'POST':
        form = ChangeAvatarForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
        
    context = {
        "avatar": request.user.avatar,
        "username": request.user.username,
        "display_name": request.user.display_name,
        "info": request.user.info,
        "is_verified": email_address.verified,
        "form": form,
    }
    return render(request, 'a_users/profile.html', context)


@login_required
def profile_settings_view(request):
    return render(request, 'a_users/profile_settings.html')


@login_required
def profile_emailverify(request):
    email_address = EmailAddress.objects.get(user=request.user, email=request.user.email)
    email_address.send_confirmation(request)
    messages.success(request, "Verification email sent. Please check your inbox.")
    return redirect('profile-settings')


@login_required
def profile_delete_view(request):
    user = request.user
    if request.method == "POST":
        logout(request)
        user.delete()
        messages.success(request, 'Account deleted successfully.')
        return redirect('home')
    
    return render(request, 'a_users/profile_delete.html')