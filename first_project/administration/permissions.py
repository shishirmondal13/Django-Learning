
from django.core.exceptions import PermissionDenied
from .models import District, Upazila


def get_accessible_districts(user):
    if user.is_superuser:
        return District.objects.all()

    profile = getattr(user, 'admin_profile', None)

    if not profile:
        return District.objects.none()

    if profile.role == 'district_admin':
        return District.objects.filter(id=profile.district_id)

    if profile.role == 'upazila_admin':
        return District.objects.filter(id=profile.upazila.district_id)

    return District.objects.none()


def get_accessible_upazilas(user):
    if user.is_superuser:
        return Upazila.objects.all()

    profile = getattr(user, 'admin_profile', None)

    if not profile:
        return Upazila.objects.none()

    if profile.role == 'district_admin':
        return Upazila.objects.filter(
            district_id=profile.district_id
        )

    if profile.role == 'upazila_admin':
        return Upazila.objects.filter(
            id=profile.upazila_id
        )

    return Upazila.objects.none()


def check_district_access(user, district):
    if not get_accessible_districts(user).filter(
        id=district.id
    ).exists():
        raise PermissionDenied


def check_upazila_access(user, upazila):
    if not get_accessible_upazilas(user).filter(
        id=upazila.id
    ).exists():
        raise PermissionDenied
