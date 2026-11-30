
from django.contrib import admin
from .models import District, Upazila, AdminProfile
from .permissions import get_accessible_districts, get_accessible_upazilas


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(
            id__in=get_accessible_districts(request.user).values('id')
        )

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        if obj is None:
            return False
        return get_accessible_districts(request.user).filter(
            pk=obj.pk
        ).exists()

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


@admin.register(Upazila)
class UpazilaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'district')
    list_filter = ('district',)
    search_fields = ('name', 'district__name')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(
            id__in=get_accessible_upazilas(request.user).values('id')
        )

    def has_add_permission(self, request):
        if request.user.is_superuser:
            return True

        profile = getattr(request.user, 'admin_profile', None)

        return (
            profile is not None
            and profile.role == 'district_admin'
            and super().has_add_permission(request)
        )

    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True

        if obj is None:
            return super().has_change_permission(request)

        return (
            super().has_change_permission(request, obj)
            and get_accessible_upazilas(request.user).filter(
                pk=obj.pk
            ).exists()
        )

    def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True

        if obj is None:
            return super().has_delete_permission(request)

        return (
            super().has_delete_permission(request, obj)
            and get_accessible_upazilas(request.user).filter(
                pk=obj.pk
            ).exists()
        )

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'district' and not request.user.is_superuser:
            profile = getattr(request.user, 'admin_profile', None)

            if profile and profile.role == 'district_admin':
                kwargs['queryset'] = get_accessible_districts(request.user)
            else:
                kwargs['queryset'] = District.objects.none()

        return super().formfield_for_foreignkey(
            db_field, request, **kwargs
        )

    def save_model(self, request, obj, form, change):
        if not request.user.is_superuser:
            profile = getattr(request.user, 'admin_profile', None)

            if profile and profile.role == 'district_admin':
                obj.district_id = profile.district_id

        super().save_model(request, obj, form, change)


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'district', 'upazila')
    list_filter = ('role', 'district')
    search_fields = ('user__username',)

    def has_module_permission(self, request):
        return request.user.is_superuser

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.none()
