from django.http import HttpRequest
from django.shortcuts import render

from .services import load_management_data


def dashboard(request: HttpRequest):
    return render(request, "Reporting/index.html", {"data": load_management_data()})
