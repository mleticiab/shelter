from django.db.models.signals import post_save
from django.dispatch import receiver
from children.models import Child


@receiver(post_save, sender=Child)
def update_child_quantity(sender, instance, created, **kwargs):
	if created:
		if instance.quantity > 0:
			child = instance.child
			child.quantity += instance.quantity
			child.save()
