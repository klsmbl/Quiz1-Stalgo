import os
from uuid import uuid4

from django.conf import settings
from django.db import models


def product_image_upload_to(instance, filename):
	_, ext = os.path.splitext(filename)
	return f"products/{uuid4().hex}{ext.lower()}"


class Product(models.Model):
	owner = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="products",
	)
	name = models.CharField(max_length=255)
	description = models.TextField(blank=True)
	image = models.ImageField(upload_to=product_image_upload_to, blank=True, null=True)
	price = models.DecimalField(max_digits=8, decimal_places=2)
	rating = models.DecimalField(max_digits=3, decimal_places=1, default=0)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["id"]


	def __str__(self):
		return self.name

# Create your models here.
