from django import forms
from .models import Dokumen

class DokumenForm(forms.ModelForm):
    class Meta:
        model = Dokumen
        fields = ['judul', 'deskripsi', 'file_dokumen']
        widgets = {
            'judul': forms.TextInput(
                attrs={'class': 'form-control input-full', 'placeholder': 'Masukkan judul dokumen...'}
            ),
            'deskripsi': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Masukkan deskripsi singkat...'}
            ),
            'file_dokumen': forms.FileInput(
                attrs={'class': 'form-control'}
            ),
            
        }