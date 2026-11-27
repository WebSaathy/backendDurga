from django.contrib import admin

class CustomAdmin(admin.AdminSite):
    site_header = "WebSaathy Admin"
    site_title = "Admin Portal"
    index_title = "Dashboard"

    class Media:
        css = {
            "all": ("admin/custom_admin.css",)
        }

admin_site = CustomAdmin()