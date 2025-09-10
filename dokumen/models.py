from django.db import models
import os

# Create your models here.

class Dokumen(models.Model):
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField(blank=True, null=True)
    file_dokumen = models.FileField(upload_to='dokumen_arsip/')
    tanggal_upload = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.judul

    def delete(self, *args, **kwargs):

        if self.file_dokumen:
            if os.path.isfile(self.file_dokumen.path):
                os.remove(self.file_dokumen.path)
                
        super().delete(*args, **kwargs)