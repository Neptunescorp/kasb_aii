# parents/views.py

from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.utils.decorators import method_decorator

from accounts.decorators import teacher_required

from .models import Parent
from attendance.models import Attendance
from behavior.models import Behavior
from announcements.models import Announcement


User = get_user_model()


@login_required
def parent_dashboard(request):

    parent = Parent.objects.filter(user=request.user).first()

    if not parent:
        return render(
            request,
            "parents/dashboard.html",
            {
                "parent": None,
                "children": [],
                "attendance": [],
                "behaviors": [],
                "announcements": Announcement.objects.filter(
                    is_active=True
                )[:5],
            },
        )

    children = [parent.student] if parent.student else []

    attendance = Attendance.objects.filter(
        student__in=children
    ).order_by("-date")

    behaviors = Behavior.objects.filter(
        student__in=children
    ).order_by("-date")

    announcements = Announcement.objects.filter(
        is_active=True
    )[:5]


    return render(
        request,
        "parents/dashboard.html",
        {
            "parent": parent,
            "children": children,
            "attendance": attendance,
            "behaviors": behaviors,
            "announcements": announcements,
        },
    )


@method_decorator(teacher_required, name="dispatch")
class ParentListView(ListView):
    model = Parent
    template_name = "parents/parent_list.html"
    context_object_name = "parents"


@method_decorator(teacher_required, name="dispatch")
class ParentCreateView(CreateView):
    model = Parent

    fields = [
        "user",
        "student",
        "phone",
        "address",
    ]

    template_name = "parents/parent_form.html"
    success_url = reverse_lazy("parent_list")


    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        form.fields["user"].label = "Foydalanuvchi"
        form.fields["student"].label = "Bola"
        form.fields["phone"].label = "Telefon raqami"
        form.fields["address"].label = "Manzil"

        return form



@method_decorator(teacher_required, name="dispatch")
class ParentUpdateView(UpdateView):
    model = Parent

    fields = [
        "user",
        "student",
        "phone",
        "address",
    ]

    template_name = "parents/parent_form.html"
    success_url = reverse_lazy("parent_list")


    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        form.fields["user"].label = "Foydalanuvchi"
        form.fields["student"].label = "Bola"
        form.fields["phone"].label = "Telefon raqami"
        form.fields["address"].label = "Manzil"

        return form



@method_decorator(teacher_required, name="dispatch")
class ParentDeleteView(DeleteView):
    model = Parent
    template_name = "parents/parent_delete.html"
    success_url = reverse_lazy("parent_list")