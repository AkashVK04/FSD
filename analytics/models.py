from django.db import models

CATEGORY_CHOICES = [
    ('GM', 'GM'),
    ('SC', 'SC'),
    ('ST', 'ST'),
    ('OBC', 'OBC'),
]

class Result(models.Model):
    usn             = models.CharField(max_length=20)
    subject_code    = models.CharField(max_length=20)
    marks           = models.FloatField()
    sgpa            = models.FloatField()
    category        = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    admission_quota = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.usn} | {self.subject_code} | {self.marks}"

    class Meta:
        verbose_name = "Student Result"
        verbose_name_plural = "Student Results"
