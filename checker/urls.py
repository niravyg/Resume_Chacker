from django.urls import path
from . import views

urlpatterns = [
    path(
        'upload/',
        views.upload_resume,
        name='upload-resume'
    ),

    path(
        'job_description/',
        views.JobDescrpition,
        name='job_description'
    ),

    path(
        'job_description_list/',
        views.JobDescriptionListView.as_view(),
        name='job_description_list'
    ),

    path(
        'job_delete/<int:pk>/',
        views.JobDescriptionDeleteView.as_view(),
        name='job_delete'
    ),
    path('analyze/',views.ResumeAnalysisView.as_view(),name='resume_analysis')
    
]