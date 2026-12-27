from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .forms import ResumeUploadForm,JobDescriptionForm,ResumeAnalysisForm
from django.contrib import messages
from .resume_parser import extract_text_from_docx,extract_text_from_pdf
import os
from django.views.generic import ListView,DeleteView,FormView,DetailView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import JobDescription,Resume,MatchResult
from .resume_matcher import calculate_match
from .ai_service import analyze_resume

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

class ResumeAnalysisView(LoginRequiredMixin, FormView):
    template_name = 'checker/resume_analysis.html'
    form_class = ResumeAnalysisForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs


    def form_valid(self, form):

    # Get selected resume and job description
        resume = form.cleaned_data['resume']
        job = form.cleaned_data['job']

        # Check whether this resume and job were analyzed before
        existing_result = MatchResult.objects.filter(
            user=self.request.user,
            resume=resume,
            job=job
            ).order_by('-created_at').first()

        # If previous analysis exists, reuse it
        if existing_result:
            return redirect('match_result', pk=existing_result.pk)

        try:
        # Send resume and job description to Gemini
            analysis = analyze_resume(
                resume.extracted_text,
                job.description
            )

        # Extract matched and missing skills
            matched_skills = [
                item['skill']
                for item in analysis['skills_analysis']['matched_skills']
            ]

            missing_skills = analysis['skills_analysis']['missing_skills']

        # Save analysis in database
            match_result = MatchResult.objects.create(
                user=self.request.user,
                resume=resume,
                job=job,
                score=analysis['overall_score'],
                matched_keywords=', '.join(matched_skills),
                missing_keywords=', '.join(missing_skills),
                analysis=analysis
            )

        # Redirect to result page
            return redirect('match_result', pk=match_result.pk)

        except Exception as error:
            form.add_error(
                None,
                f"Resume analysis failed. Please try again. Error: {error}"
            )
            return self.form_invalid(form)

class MatchResultDetailView(DetailView,LoginRequiredMixin):
    model = MatchResult
    template_name = 'checker/match_result.html'
    context_object_name = 'match_result'

    def get_queryset(self):
        return MatchResult.objects.filter(user=self.request.user)

class MatchResultHistoryView(LoginRequiredMixin,ListView):
    model = MatchResult
    template_name = 'checker/match_history.html'
    context_object_name = 'history'

    def get_queryset(self):
        return MatchResult.objects.filter(user=self.request.user).order_by('-created_at')

class MatchResultDetailView(LoginRequiredMixin,DetailView):
    model = MatchResult
    template_name = 'checker/match_result.html'
    context_object_name = 'match_result'

    def get_queryset(self):
        return MatchResult.objects.filter(user=self.request.user)

class MatchResultDeleteView(LoginRequiredMixin,DeleteView):
    model = MatchResult
    template_name = 'checker/match_result_confirm.html'
    success_url = reverse_lazy('match_history')

    def get_queryset(self):
        return MatchResult.objects.filter(user=self.request.user)
