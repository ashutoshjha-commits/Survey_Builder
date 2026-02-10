import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from django.http import JsonResponse
from django.shortcuts import render


def index(request):
    return render(request, "builder/index.html")


def options_api(request):
    query = (request.GET.get("q") or "").strip().lower()
    options = [
        {"label": "Red", "value": "red"},
        {"label": "Green", "value": "green"},
        {"label": "Blue", "value": "blue"},
        {"label": "Yellow", "value": "yellow"},
        {"label": "Purple", "value": "purple"},
    ]

    if query:
        options = [
            option
            for option in options
            if query in option["label"].lower() or query in option["value"].lower()
        ]

    return JsonResponse({"options": options})


def _fetch_json(url: str) -> dict:
    with urlopen(url, timeout=10) as response:
        payload = response.read().decode("utf-8")
        return json.loads(payload)


def eci_districts(request, state_code: str):
    url = f"https://gateway-voters.eci.gov.in/api/v1/common/districts/{state_code}"
    try:
        data = _fetch_json(url)
    except (HTTPError, URLError, json.JSONDecodeError):
        return JsonResponse({"options": []})

    items = data
    if isinstance(data, dict):
        items = data.get("districts") or data.get("data") or []

    options = []
    for item in items:
        label = (
            item.get("districtValue")
            or item.get("districtName")
            or item.get("name")
        )
        value = (
            item.get("districtNo")
            or item.get("districtCode")
            or item.get("code")
        )
        if label and value:
            options.append({"label": label, "value": value})
    return JsonResponse({"options": options})


def eci_constituencies(request):
    state_code = (request.GET.get("stateCode") or "").strip()
    if not state_code:
        return JsonResponse({"options": []})

    url = f"https://gateway-voters.eci.gov.in/api/v1/common/constituencies?stateCode={state_code}"
    try:
        data = _fetch_json(url)
    except (HTTPError, URLError, json.JSONDecodeError):
        return JsonResponse({"options": []})

    items = data
    if isinstance(data, dict):
        items = data.get("constituencies") or data.get("data") or []

    options = []
    for item in items:
        label = (
            item.get("asmblyName")
            or item.get("constituencyName")
            or item.get("name")
        )
        value = (
            item.get("asmblyNo")
            or item.get("constituencyCode")
            or item.get("code")
        )
        if label and value:
            options.append({"label": label, "value": value})
    return JsonResponse({"options": options})

# Create your views here.
