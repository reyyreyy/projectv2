from django.urls import path
from .views import chemistry
app_name = "exercises"
urlpatterns = [ path("chemistry/", chemistry, name="chemistry") ]
