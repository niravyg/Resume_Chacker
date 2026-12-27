from django.db import models
from accounts.models import CustomUser
# Create the Resume Model

class Resume(models.Model):
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    file_upload = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.file_upload.name.split('/')[-1]

class JobDescription(models.Model):
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=50,blank = True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title}"
    
class MatchResult(models.Model):
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    resume = models.ForeignKey(Resume,on_delete=models.CASCADE)
    job = models.ForeignKey(JobDescription,on_delete=models.CASCADE)
    score = models.FloatField()
    matched_keywords = models.TextField(blank = True)
    missing_keywords = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    analysis = models.JSONField(default=dict,blank=True)
    
    def __str__(self):
     return f"{self.job.title} - {self.score}%"
    
    