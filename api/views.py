from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import TranslationJob
from .serializers import TranslationJobSerializer

# Create your views here.

# 1. Submit Translation Request
@api_view(['POST'])
def submit_translation(request):
    serializer = TranslationJobSerializer(data=request.data)
    if serializer.is_valid():
        job = serializer.save(status="queued")
        return Response({"job_id": job.id, "status": job.status})
    return Response(serializer.errors, status=400)

# 2. Check Job Status
@api_view(['GET'])
def get_status(request, job_id):
    try:
        job = TranslationJob.objects.get(id=job_id)
        return Response({"job_id": job.id, "status": job.status})
    except TranslationJob.DoesNotExist:
        return Response({"error": "Job not found"}, status=404)

# 3. Fetch Translated content
@api_view(['GET'])
def get_result(request, job_id):
    try:
        job = TranslationJob.objects.get(id=job_id)
        if job.status != "completed":
            return Response({"message": "Translation not ready"})
        return Response({
            "job_id": job.id,
            "translated_text": job.translated_text
        })
    except TranslationJob.DoesNotExist:
        return Response({"error": "Job not found"}, status=404)
