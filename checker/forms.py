
from django import forms
import os

from .models import Resume,JobDescription


class ResumeUploadForm(forms.ModelForm):

    class Meta:
        model = Resume
        fields = ['file_upload']

    def clean_file_upload(self):
        file = self.cleaned_data.get('file_upload')

        if not file:
            return file

        # Check file extension
        ext = os.path.splitext(file.name)[1].lower()

        # Allow only PDF and DOCX
        if ext not in ('.pdf', '.docx'):
            raise forms.ValidationError(
                'Only PDF and DOCX files are allowed.'
            )

        # Check file size (5 MB)
        if file.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                'File size must be under 5 MB.'
            )

        return file

# JobDescriptionForm 
class JobDescriptionForm(forms.ModelForm):
    class Meta:
        model = JobDescription
        fields = ['title','company','description']

#Resume Analysis Form 
class ResumeAnalysisForm(forms.Form):

    resume = forms.ModelChoiceField(
        queryset=Resume.objects.none(),
        empty_label="Select your resume",
        label="Choose Resume",
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    job = forms.ModelChoiceField(
        queryset=JobDescription.objects.none(),
        empty_label="Select a job description",
        label="Choose Job Description",
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user is not None:
            self.fields['resume'].queryset = Resume.objects.filter(
                user=user
            )

            self.fields['job'].queryset = JobDescription.objects.filter(
                user=user
            )
