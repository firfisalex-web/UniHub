from django.db import models

class University(models.Model):
    name = models.CharField(max_length=200)
    acronym = models.CharField(max_length=20)

    def __str__(self):
        return self.acronym

class Department(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Course(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=200)
    year = models.IntegerField()
    semester = models.IntegerField()
    
    # Πεδία για το νέο πρόγραμμα σπουδών
    is_core = models.BooleanField(default=True, help_text="Είναι υποχρεωτικό μάθημα κορμού;")
    category = models.CharField(
        max_length=100, 
        blank=True, 
        null=True,
        choices=[
            ('Λογιστική και Χρηματοοικονομική', 'Λογιστική και Χρηματοοικονομική'),
            ('Μάρκετινγκ και Ψηφιακή Επικοινωνία', 'Μάρκετινγκ και Ψηφιακή Επικοινωνία'),
            ('Επιχειρηματική Αναλυτική', 'Επιχειρηματική Αναλυτική και Τεχνολογία Λογισμικού'),
            ('Διοικητική και Κυβερνητική', 'Διοικητική και Κυβερνητική'),
        ],
        help_text="Αφήστε κενό αν είναι μάθημα κορμού"
    )

    def __str__(self):
        return f"[{self.code}] {self.name}"

class Document(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    doc_type = models.CharField(max_length=50, choices=[('Σημειώσεις', 'Σημειώσεις'), ('Θέματα Εξετάσεων', 'Θέματα Εξετάσεων'), ('Βιβλίο', 'Βιβλίο')])
    file = models.FileField(upload_to='documents/')
    upload_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title