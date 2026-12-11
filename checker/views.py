from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .forms import ResumeUploadForm,JobDescriptionForm,ResumeAnalysisForm
from django.contrib import messages
from .resume_parser import extract_text_from_docx,extract_text_from_pdf
import os 
from django.views.generic import ListView,DeleteView,FormView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import JobDescription,Resume,MatchResult

# Resume upload view
@login_required
def upload_resume(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST,request.FILES)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user 
            resume.save()
            
            # get the upload file extension
            extension = os.path.splitext(resume.file_upload.name)[1].lower()
            
            # extract text based on file extension
            if extension == '.pdf':
                extracted_text = extract_text_from_pdf(resume.file_upload)
            
            elif extension == '.docx':
                extracted_text = extract_text_from_docx(resume.file_upload)
            
            else:
                extracted_text = ""
            resume.extracted_text = extracted_text
            resume.save(update_fields=['extracted_text'])
            messages.success(request,'Resume uploaded and processed  successfully!')
            return redirect('upload-resume')
    else:
        form = ResumeUploadForm()
    return render(request,'checker/upload_resume.html',{'form':form})
        
#JobDescrpition view
@login_required
def JobDescrpition(request):
    if request.method == 'POST':
        form = JobDescriptionForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.save()

            messages.success(
                request,
                "Your job description was saved successfully."
            )

            return redirect('job_description_list')

    else:
        form = JobDescriptionForm()

    return render(
        request,
        'checker/job_description.html',
        {'form': form}
    )
class JobDescriptionListView(LoginRequiredMixin,ListView):
    model = JobDescription
    template_name = 'checker/job_description_list.html'
    context_object_name = 'job_descriptions'

    def get_queryset(self):
        return JobDescription.objects.filter(user=self.request.user)

class JobDescriptionDeleteView(LoginRequiredMixin,DeleteView):
    model = JobDescription
    template_name = 'checker/job_description_confirm_delete.html'
    success_url = reverse_lazy('job_description_list')
    
    def get_queryset(self):
        return JobDescription.objects.filter(user=self.request.user)
    
class ResumeAnalysisView(LoginRequiredMixin,FormView):
    template_name = 'checker/resume_analysis.html'
    form_class = ResumeAnalysisForm
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        
        kwargs['user'] = self.request.user
        
        return kwargs