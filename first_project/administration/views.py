
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .permissions import get_accessible_districts, get_accessible_upazilas


@login_required
def admin_dashboard(request):

    user = request.user

    districts = get_accessible_districts(user)
    upazilas = get_accessible_upazilas(user)

    context = {
        'districts': districts,
        'upazilas': upazilas,
        'username': user.username,
    }

    return render(request, 'administration/dashboard.html', context)
