from django.contrib import admin
from .models import Cab, Capacity, Destination

admin.site.site_header = "Carpooler App Admin"
admin.site.site_title = "Carpooler Portal"
admin.site.index_title = "Carpooler Dashboard"

@admin.register(Cab)
class Cab(admin.ModelAdmin):
    list_display = ("destination", "students", "occupied", "total_capacity")

    list_filter = ("destination", "occupied", "total_capacity")


    # ---------------------  Actions -----------------------

    actions = ["Empty_Cab", "Change_Dest_Delhi", "Change_Dest_Jaipur"]

    @admin.action(description="Empty the Cab")
    def Empty_Cab(self, request, queryset):
        queryset.update(occupied=Capacity.zero)
        queryset.update(students=[])

    @admin.action(description="Change the Destionation for Selected Cabs to Delhi")
    def Change_Dest_Delhi(self, request, queryset):
        queryset.update(destination=Destination.DEL)

    @admin.action(description="Change the Destionation for Selected Cabs to Jaipur")
    def Change_Dest_Jaipur(self, request, queryset):
        queryset.update(destination=Destination.JPR)