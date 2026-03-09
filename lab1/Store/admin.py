from django.contrib import admin

from Store.models import Company, Category, Supplement

class SupplementAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    exclude = ['user']

    def save_model(self, request, obj, form, change):
        if getattr(obj, 'user', None) is None:
            obj.user = request.user
        obj.save()

admin.site.register(Company)
admin.site.register(Category)
admin.site.register(Supplement, SupplementAdmin)