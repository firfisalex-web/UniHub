

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Department',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='Όνομα Τμήματος')),
            ],
        ),
        migrations.CreateModel(
            name='University',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='Όνομα Πανεπιστημίου')),
                ('acronym', models.CharField(max_length=50, verbose_name='Συντομογραφία (π.χ. ΕΚΠΑ)')),
            ],
        ),
        migrations.CreateModel(
            name='Course',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('code', models.CharField(max_length=50)),
                ('year', models.IntegerField(choices=[(1, '1ο Έτος'), (2, '2ο Έτος'), (3, '3ο Έτος'), (4, '4ο Έτος')], default=1)),
                ('semester', models.IntegerField(choices=[(1, '1ο Εξάμηνο'), (2, '2ο Εξάμηνο'), (3, '3ο Εξάμηνο'), (4, '4ο Εξάμηνο'), (5, '5ο Εξάμηνο'), (6, '6ο Εξάμηνο'), (7, '7ο Εξάμηνο'), (8, '8ο Εξάμηνο')], default=1)),
                ('direction', models.CharField(choices=[('CORE', 'Κορμός (Χωρίς Κατεύθυνση)'), ('FINANCE', 'Λογιστική και Χρηματοοικονομική'), ('MARKETING', 'Μάρκετινγκ και Ψηφιακή Επικοινωνία'), ('ANALYTICS', 'Επιχειρηματική Αναλυτική και Τεχνολογία Λογισμικού'), ('MANAGEMENT', 'Διοικητική και Κυβερνητική')], default='CORE', max_length=50)),
                ('department', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='courses', to='hub.department')),
            ],
        ),
        migrations.CreateModel(
            name='Document',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('doc_type', models.CharField(choices=[('LECTURE', 'Επίσημη Διάλεξη'), ('NOTES', 'Σημειώσεις Φοιτητή'), ('PAST_EXAM', 'Παλαιό Θέμα')], max_length=20)),
                ('upload_date', models.DateTimeField(auto_now_add=True)),
                ('author', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
                ('course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='documents', to='hub.course')),
            ],
        ),
        migrations.AddField(
            model_name='department',
            name='university',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='departments', to='hub.university'),
        ),
    ]
