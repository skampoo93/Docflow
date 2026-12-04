# Migration de données : crée les groupes Admin et Reader dès le "migrate", sur chaque machine.
from django.db import migrations


def creer_groupes(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    for nom in ["Admin", "Reader"]:
        Group.objects.get_or_create(name=nom)


def supprimer_groupes(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.filter(name__in=["Admin", "Reader"]).delete()


class Migration(migrations.Migration):
    dependencies = [("auth", "0012_alter_user_first_name_max_length")]

    operations = [migrations.RunPython(creer_groupes, supprimer_groupes)]
