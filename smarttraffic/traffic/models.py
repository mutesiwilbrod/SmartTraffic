from django.db import models
from django.contrib.auth.models import AbstractUser


# ==========================================
# CUSTOM USER MODEL
# ==========================================

class User(AbstractUser):

    USER_TYPES = (
        ('Admin', 'Administrator'),
        ('Driver', 'Driver'),
        ('Boda', 'Boda Rider'),
        ('Taxi', 'Taxi Driver'),
        ('Police', 'Traffic Police'),
        ('Emergency', 'Emergency Services'),
    )

    phone = models.CharField(max_length=20, unique=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    user_type = models.CharField(max_length=20, choices=USER_TYPES, default='Driver')
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username


# ==========================================
# ROADS
# ==========================================

class Road(models.Model):

    ROAD_STATUS = (
        ('Open', 'Open'),
        ('Closed', 'Closed'),
        ('Construction', 'Construction'),
    )

    name = models.CharField(max_length=150, unique=True)
    start_location = models.CharField(max_length=150)
    end_location = models.CharField(max_length=150)
    distance = models.FloatField(help_text="Distance in Kilometres")
    speed_limit = models.PositiveIntegerField(default=50)
    road_status = models.CharField(max_length=20, choices=ROAD_STATUS, default='Open')

    def __str__(self):
        return self.name


# ==========================================
# LIVE TRAFFIC
# ==========================================

class Traffic(models.Model):

    CONGESTION_LEVEL = (
        ('Low', 'Low'),
        ('Moderate', 'Moderate'),
        ('Heavy', 'Heavy'),
    )

    road = models.ForeignKey(Road, on_delete=models.CASCADE)
    vehicle_count = models.PositiveIntegerField()
    average_speed = models.FloatField(help_text="Km/hr")
    congestion_level = models.CharField(max_length=20, choices=CONGESTION_LEVEL)
    latitude = models.DecimalField(max_digits=10, decimal_places=7)
    longitude = models.DecimalField(max_digits=10, decimal_places=7)
    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.road.name} ({self.congestion_level})"


# ==========================================
# INCIDENTS
# ==========================================

class Incident(models.Model):

    INCIDENT_TYPES = (
        ('Accident', 'Accident'),
        ('Traffic Jam', 'Traffic Jam'),
        ('Flood', 'Flood'),
        ('Road Closure', 'Road Closure'),
        ('Broken Traffic Light', 'Broken Traffic Light'),
        ('Other', 'Other'),
    )

    STATUS = (
        ('Pending', 'Pending'),
        ('Verified', 'Verified'),
        ('Resolved', 'Resolved'),
    )

    reporter = models.ForeignKey(User, on_delete=models.CASCADE)
    road = models.ForeignKey(Road, on_delete=models.CASCADE)

    incident_type = models.CharField(max_length=40, choices=INCIDENT_TYPES)
    description = models.TextField()

    image = models.ImageField(upload_to='incidents/', blank=True, null=True)

    latitude = models.DecimalField(max_digits=10, decimal_places=7)
    longitude = models.DecimalField(max_digits=10, decimal_places=7)

    status = models.CharField(max_length=20, choices=STATUS, default='Pending')

    reported_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.incident_type


# ==========================================
# ROUTE HISTORY
# ==========================================

class Route(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    origin = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)

    recommended_route = models.TextField()

    distance = models.FloatField()

    estimated_time = models.PositiveIntegerField(help_text="Minutes")

    fuel_estimate = models.FloatField(help_text="Litres", default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.origin} → {self.destination}"


# ==========================================
# AI TRAFFIC PREDICTIONS
# ==========================================

class Prediction(models.Model):

    LEVELS = (
        ('Low', 'Low'),
        ('Moderate', 'Moderate'),
        ('Heavy', 'Heavy'),
    )

    road = models.ForeignKey(Road, on_delete=models.CASCADE)

    prediction_time = models.DateTimeField()

    predicted_level = models.CharField(max_length=20, choices=LEVELS)

    predicted_speed = models.FloatField()

    confidence_score = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.road.name} Prediction"


# ==========================================
# NOTIFICATIONS
# ==========================================

class Notification(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=150)

    message = models.TextField()

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ==========================================
# USER FEEDBACK
# ==========================================

class Feedback(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    rating = models.PositiveSmallIntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


# ==========================================
# SAVED ROUTES
# ==========================================

class SavedRoute(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    route_name = models.CharField(max_length=100)

    origin = models.CharField(max_length=200)

    destination = models.CharField(max_length=200)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.route_name