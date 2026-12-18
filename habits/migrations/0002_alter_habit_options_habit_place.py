from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("habits", "0001_initial"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="habit",
            options={"ordering": ["id"]},
        ),
        migrations.AddField(
            model_name="habit",
            name="place",
            field=models.CharField(default="", max_length=250, verbose_name="место"),
            preserve_default=False,
        ),
    ]
