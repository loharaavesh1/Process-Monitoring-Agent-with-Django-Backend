from django.db import models

class System(models.Model):
    username = models.CharField(max_length=100)
    hostname = models.CharField(max_length=100)
    ip_address = models.CharField(max_length=50)

    def __str__(self):
        return self.username

        
class Process(models.Model):
    system = models.ForeignKey(System, on_delete=models.CASCADE, related_name="processes")
    pid = models.IntegerField()
    name = models.CharField(max_length=200)
    username = models.CharField(max_length=100, null=True, blank=True)
    cpu_percent = models.FloatField(default=0)
    memory_percent = models.FloatField(default=0)
    parent_pid = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.pid})"
