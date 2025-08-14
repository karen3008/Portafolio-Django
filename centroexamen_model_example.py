class CentroExamen(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    continent = models.ForeignKey('Continent', on_delete=models.SET_NULL, null=True, blank=True)
    country = models.ForeignKey('Country', on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey('State', on_delete=models.SET_NULL, null=True, blank=True)
    municipality = models.ForeignKey('Municipality', on_delete=models.SET_NULL, null=True, blank=True)
    parish = models.ForeignKey('Parish', on_delete=models.SET_NULL, null=True, blank=True)
    city = models.ForeignKey('City', on_delete=models.SET_NULL, null=True, blank=True)
    num_computers = models.PositiveIntegerField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    is_active = models.BooleanField(default=True)
    owner = models.ForeignKey('User', on_delete=models.SET_NULL, null=True, blank=True, related_name='centros_propietario')
    authorized_user = models.ForeignKey('User', on_delete=models.SET_NULL, null=True, blank=True, related_name='centros_autorizado')

    def __str__(self):
        return f"{self.name} ({self.city})"
