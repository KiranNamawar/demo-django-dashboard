from django.http import HttpRequest
from django.shortcuts import render

from .services import load_management_data, safe_avg


def dashboard(request: HttpRequest):
    data = load_management_data()
    key_metrics = data["key_metrics"]
    registration_time = safe_avg(
        key_metrics["registration"]["time"],
        key_metrics["registration"]["count"],
    )
    time_to_triage = safe_avg(
        key_metrics["triage_waiting"]["time"],
        key_metrics["triage_waiting"]["count"],
    )
    time_to_consult = safe_avg(
        key_metrics["cons_waiting"]["time"],
        key_metrics["cons_waiting"]["count"],
    )
    in_zone_time = safe_avg(
        key_metrics["in_zone"]["time"], key_metrics["in_zone"]["count"]
    )
    treatment_time = safe_avg(
        key_metrics["cons_done"]["time"], key_metrics["cons_done"]["count"]
    )
    ip_transfer_time = safe_avg(
        key_metrics["ip_transfers"]["inprogress"]["time"],
        key_metrics["ip_transfers"]["inprogress"]["count"],
    )
    visit_time = (
        registration_time
        + time_to_triage
        + time_to_consult
        + in_zone_time
        + treatment_time
    ) // 5
    insurance_time = safe_avg(
        data["completed"]["Payor"]["Insurance"]["time"],
        data["completed"]["Payor"]["Insurance"]["count"],
    )
    self_pay_time = safe_avg(
        data["completed"]["Payor"]["Self_Pay"]["time"],
        data["completed"]["Payor"]["Self_Pay"]["count"],
    )
    international_time = safe_avg(
        data["completed"]["Residency"]["International"]["time"],
        data["completed"]["Residency"]["International"]["count"],
    )
    local_time = safe_avg(
        data["completed"]["Residency"]["Local"]["time"],
        data["completed"]["Residency"]["Local"]["count"],
    )
    return render(
        request,
        "Reporting/index.html",
        {
            "data": {
                "key_metrics": {
                    "registration_time": registration_time,
                    "time_to_triage": time_to_triage,
                    "time_to_consult": time_to_consult,
                    "in_zone_time": in_zone_time,
                    "treatment_time": treatment_time,
                    "ip_transfers": {
                        "time": ip_transfer_time,
                        "count": key_metrics["ip_transfers"]["completed"]["count"],
                    },
                    "total_visits": key_metrics["total"]["count"],
                    "visit_time": visit_time,
                    "insurance": {
                        "time": insurance_time,
                        "count": data["completed"]["Payor"]["Insurance"]["count"],
                    },
                    "self_pay": {
                        "time": self_pay_time,
                        "count": data["completed"]["Payor"]["Self_Pay"]["count"],
                    },
                    "international": {
                        "time": international_time,
                        "count": data["completed"]["Residency"]["International"][
                            "count"
                        ],
                    },
                    "local": {
                        "time": local_time,
                        "count": data["completed"]["Residency"]["Local"]["count"],
                    },
                },
                "zonestats": data["zonestats"],
            }
        },
    )
