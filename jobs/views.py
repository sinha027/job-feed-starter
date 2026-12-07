from django.shortcuts import render
def home(request):
    return render(request, "jobs/index.html")
from pathlib import Path

from rest_framework.decorators import api_view
from rest_framework.response import Response

from jobfeed.feed import load, search


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


@api_view(["GET"])
def job_list(request):
    jobs = load(str(DATA_FILE))

    city = request.query_params.get("city")
    role = request.query_params.get("q")

    fresher_param = request.query_params.get("fresher_only", "true")
    fresher_only = fresher_param.lower() not in ("false", "0", "no")

    results = search(
        jobs,
        city=city,
        role_contains=role,
        fresher_only=fresher_only,
    )

    return Response(results)
