from django import forms
from django.core.exceptions import ValidationError

from .models import EquipmentRequest, SupportTicket


class TicketCreateForm(forms.ModelForm):
    class Meta:
        model = SupportTicket
        fields = ("category", "equipment_name", "subject", "description", "attachment")
        labels = {
            "category": "Issue category",
            "equipment_name": "Affected equipment / system",
            "subject": "Short issue title",
            "description": "Describe the problem",
            "attachment": "Photo evidence (optional)",
        }
        widgets = {
            "category": forms.Select(attrs={"class": "form-control"}),
            "equipment_name": forms.TextInput(attrs={"placeholder": "e.g. Office desktop computer"}),
            "subject": forms.TextInput(attrs={"placeholder": "e.g. Computer will not turn on"}),
            "description": forms.Textarea(attrs={"rows": 5, "placeholder": "Explain what happened, when it started, and any steps already tried."}),
            "attachment": forms.ClearableFileInput(attrs={"accept": "image/*"}),
        }

    def clean_equipment_name(self):
        value = self.cleaned_data["equipment_name"].strip()
        if len(value) < 2:
            raise ValidationError("Enter the name of the affected equipment or system.")
        return value

    def clean_subject(self):
        value = self.cleaned_data["subject"].strip()
        if len(value) < 5:
            raise ValidationError("The issue title must contain at least 5 characters.")
        return value

    def clean_description(self):
        value = self.cleaned_data["description"].strip()
        if len(value) < 15:
            raise ValidationError("Please provide at least 15 characters so IT Support can understand the issue.")
        return value

    def clean_attachment(self):
        attachment = self.cleaned_data.get("attachment")
        if attachment and attachment.size > 5 * 1024 * 1024:
            raise ValidationError("The image must be 5 MB or smaller.")
        return attachment


class TicketAdminUpdateForm(forms.Form):
    status = forms.ChoiceField(
        choices=SupportTicket.Status.choices,
        label="Ticket status",
    )
    update_message = forms.CharField(
        required=True,
        min_length=3,
        max_length=1000,
        label="Report to the staff member",
        widget=forms.Textarea(attrs={"rows": 5, "placeholder": "Explain what you found or how you fixed the issue. This report will appear on the staff member's ticket."}),
    )

    def __init__(self, *args, ticket, **kwargs):
        super().__init__(*args, **kwargs)
        self.initial.setdefault("status", ticket.status)

    def clean_update_message(self):
        message = self.cleaned_data["update_message"].strip()
        if not message:
            raise ValidationError("Write a report for the staff member before saving.")
        return message


class TicketTechnicianUpdateForm(forms.ModelForm):
    update_message = forms.CharField(
        label="Work update",
        min_length=5,
        max_length=1000,
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Describe the inspection, troubleshooting, or repair performed."}),
    )

    class Meta:
        model = SupportTicket
        fields = ("status", "resolution_notes")
        widgets = {
            "resolution_notes": forms.Textarea(attrs={"rows": 4, "placeholder": "Required when marking the ticket Solve / Done."}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["status"].choices = [
            (SupportTicket.Status.ACKNOWLEDGED, "Acknowledged"),
            (SupportTicket.Status.IN_PROGRESS, "In Progress"),
            (SupportTicket.Status.RESOLVED, "Solve / Done"),
        ]

    def clean(self):
        cleaned = super().clean()
        if (
            self.instance.pk
            and self.instance.status == SupportTicket.Status.IN_PROGRESS
            and cleaned.get("status") == SupportTicket.Status.ACKNOWLEDGED
        ):
            self.add_error("status", "A ticket in progress cannot move back to acknowledged.")
        if cleaned.get("status") == SupportTicket.Status.RESOLVED and not (cleaned.get("resolution_notes") or "").strip():
            self.add_error("resolution_notes", "Add resolution notes before marking this ticket Solve / Done.")
        return cleaned


class EquipmentRequestForm(forms.ModelForm):
    class Meta:
        model = EquipmentRequest
        fields = ("item", "other_item", "quantity", "purpose")
        labels = {
            "item": "Equipment",
            "other_item": "Other equipment",
            "quantity": "Quantity",
            "purpose": "How will you use it?",
        }
        widgets = {
            "item": forms.Select(attrs={"class": "form-control"}),
            "other_item": forms.TextInput(attrs={"placeholder": "Name the equipment you need"}),
            "quantity": forms.NumberInput(attrs={"min": 1, "max": 20}),
            "purpose": forms.Textarea(attrs={"rows": 5, "placeholder": "Tell us why you need this equipment and when you need it."}),
        }

    def clean_other_item(self):
        value = (self.cleaned_data.get("other_item") or "").strip()
        if self.cleaned_data.get("item") == EquipmentRequest.Item.OTHER and not value:
            raise ValidationError("Name the equipment you want to borrow.")
        return value

    def clean_purpose(self):
        value = self.cleaned_data["purpose"].strip()
        if len(value) < 10:
            raise ValidationError("Please provide at least 10 characters of detail.")
        return value


class EquipmentRequestDecisionForm(forms.Form):
    decision = forms.ChoiceField(choices=(
        (EquipmentRequest.Status.APPROVED, "Approve request"),
        (EquipmentRequest.Status.REJECTED, "Reject request"),
    ), label="Decision")
    admin_response = forms.CharField(
        required=False,
        max_length=1000,
        label="Message to staff member",
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "A reason is required when rejecting a request."}),
    )

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("decision") == EquipmentRequest.Status.REJECTED and not (cleaned.get("admin_response") or "").strip():
            self.add_error("admin_response", "Give the staff member a reason for the rejection.")
        cleaned["admin_response"] = (cleaned.get("admin_response") or "").strip()
        return cleaned
