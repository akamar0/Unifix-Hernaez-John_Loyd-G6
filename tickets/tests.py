from django.test import Client, RequestFactory, TestCase, override_settings
from django.urls import reverse

from accounts.models import User
from unifix.views import server_error
from .models import SupportTicket, TicketUpdate


PASSWORD = "A-Strong-Test-Password-2026!"


class SupportTicketHardeningTests(TestCase):
    def setUp(self):
        self.reporter = self.make_user("reporter", User.Role.UNIVERSITY_PERSONNEL)
        self.other_reporter = self.make_user("other", User.Role.UNIVERSITY_PERSONNEL)
        self.it_admin = self.make_user("itadmin", User.Role.IT_ADMIN)
        self.technician = self.make_user("tech", User.Role.IT_TECHNICIAN)
        self.other_technician = self.make_user("othertech", User.Role.IT_TECHNICIAN)
        self.ticket = self.make_ticket(self.reporter)

    @staticmethod
    def make_user(username, role):
        return User.objects.create_user(
            username=username,
            email=f"{username}@example.test",
            password=PASSWORD,
            role=role,
        )

    @staticmethod
    def make_ticket(reporter, **fields):
        data = {
            "category": SupportTicket.Category.HARDWARE,
            "equipment_name": "Office desktop",
            "subject": "Computer will not start",
            "description": "The computer does not start after pressing the power button.",
        }
        data.update(fields)
        return SupportTicket.objects.create(created_by=reporter, **data)

    def login(self, user):
        self.client.force_login(user)

    def test_valid_ticket_submission_creates_reporter_owned_pending_ticket(self):
        self.login(self.reporter)
        response = self.client.post(reverse("tickets:create"), {
            "category": SupportTicket.Category.SOFTWARE,
            "equipment_name": "Library laptop",
            "subject": "Application keeps closing",
            "description": "The application closes every time I open a document.",
        })
        self.assertEqual(response.status_code, 302)
        created = SupportTicket.objects.get(subject="Application keeps closing")
        self.assertEqual(created.created_by, self.reporter)
        self.assertEqual(created.status, SupportTicket.Status.PENDING)
        self.assertEqual(response.url, reverse("tickets:detail", args=[created.pk]))

    def test_invalid_ticket_submission_does_not_save_record(self):
        self.login(self.reporter)
        response = self.client.post(reverse("tickets:create"), {
            "category": SupportTicket.Category.HARDWARE,
            "equipment_name": "X",
            "subject": "Bad",
            "description": "Too short",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "at least 5 characters")
        self.assertEqual(SupportTicket.objects.count(), 1)

    def test_ticket_creation_requires_login(self):
        response = self.client.get(reverse("tickets:create"))
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={reverse('tickets:create')}")

    def test_non_personnel_cannot_create_ticket(self):
        self.login(self.it_admin)
        response = self.client.post(reverse("tickets:create"), {})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(SupportTicket.objects.count(), 1)

    def test_reporter_cannot_view_another_users_ticket_by_changing_id(self):
        self.login(self.other_reporter)
        response = self.client.get(reverse("tickets:detail", args=[self.ticket.pk]))
        self.assertEqual(response.status_code, 404)

    def test_reporter_cannot_edit_another_users_ticket(self):
        self.login(self.other_reporter)
        response = self.client.post(reverse("tickets:edit", args=[self.ticket.pk]), {
            "category": SupportTicket.Category.SOFTWARE,
            "equipment_name": "Changed system",
            "subject": "Changed title",
            "description": "Changing a ticket belonging to another reporter.",
        })
        self.assertEqual(response.status_code, 404)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.subject, "Computer will not start")

    def test_delete_endpoint_rejects_get_requests(self):
        self.login(self.reporter)
        response = self.client.get(reverse("tickets:delete", args=[self.ticket.pk]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(SupportTicket.objects.filter(pk=self.ticket.pk).exists())

    def test_reporter_can_delete_own_pending_ticket_with_post(self):
        self.login(self.reporter)
        response = self.client.post(reverse("tickets:delete", args=[self.ticket.pk]))
        self.assertRedirects(response, reverse("tickets:list"))
        self.assertFalse(SupportTicket.objects.filter(pk=self.ticket.pk).exists())

    def test_admin_can_update_status_and_send_report_to_reporter(self):
        self.login(self.it_admin)
        response = self.client.post(reverse("tickets:manage", args=[self.ticket.pk]), {
            "status": SupportTicket.Status.RESOLVED,
            "update_message": "Replaced the faulty power supply and confirmed startup.",
        })
        self.assertRedirects(response, reverse("tickets:detail", args=[self.ticket.pk]))
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, SupportTicket.Status.RESOLVED)
        self.assertEqual(self.ticket.resolution_notes, "Replaced the faulty power supply and confirmed startup.")
        self.assertEqual(TicketUpdate.objects.get(ticket=self.ticket).author, self.it_admin)

    def test_admin_cannot_resolve_ticket_without_a_report(self):
        self.login(self.it_admin)
        response = self.client.post(reverse("tickets:manage", args=[self.ticket.pk]), {
            "status": SupportTicket.Status.RESOLVED,
            "update_message": "",
        })
        self.assertEqual(response.status_code, 200)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, SupportTicket.Status.PENDING)
        self.assertFalse(TicketUpdate.objects.filter(ticket=self.ticket).exists())

    def test_technician_can_only_update_a_ticket_assigned_to_them(self):
        self.ticket.assigned_to = self.technician
        self.ticket.status = SupportTicket.Status.IN_PROGRESS
        self.ticket.save()
        self.login(self.other_technician)
        response = self.client.post(reverse("tickets:technician_update", args=[self.ticket.pk]), {
            "status": SupportTicket.Status.IN_PROGRESS,
            "resolution_notes": "",
            "update_message": "Checked the power cable and adapter.",
        })
        self.assertEqual(response.status_code, 404)
        self.assertFalse(TicketUpdate.objects.filter(ticket=self.ticket).exists())

    def test_assigned_technician_can_record_a_work_update(self):
        self.ticket.assigned_to = self.technician
        self.ticket.status = SupportTicket.Status.ACKNOWLEDGED
        self.ticket.save()
        self.login(self.technician)
        response = self.client.post(reverse("tickets:technician_update", args=[self.ticket.pk]), {
            "status": SupportTicket.Status.IN_PROGRESS,
            "resolution_notes": "",
            "update_message": "Initial diagnostics completed successfully.",
        })
        self.assertRedirects(response, reverse("tickets:detail", args=[self.ticket.pk]))
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, SupportTicket.Status.IN_PROGRESS)
        update = TicketUpdate.objects.get(ticket=self.ticket)
        self.assertEqual(update.author, self.technician)

    def test_technician_cannot_move_an_in_progress_ticket_back_to_acknowledged(self):
        self.ticket.assigned_to = self.technician
        self.ticket.status = SupportTicket.Status.IN_PROGRESS
        self.ticket.save()
        self.login(self.technician)
        response = self.client.post(reverse("tickets:technician_update", args=[self.ticket.pk]), {
            "status": SupportTicket.Status.ACKNOWLEDGED,
            "resolution_notes": "",
            "update_message": "Tried to move the ticket backward.",
        })
        self.assertEqual(response.status_code, 200)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, SupportTicket.Status.IN_PROGRESS)
        self.assertFalse(TicketUpdate.objects.filter(ticket=self.ticket).exists())

    def test_invalid_ticket_id_returns_not_found(self):
        self.login(self.it_admin)
        response = self.client.get(reverse("tickets:detail", args=[999999]))
        self.assertEqual(response.status_code, 404)

    def test_reporter_cannot_open_missing_or_unowned_attachment(self):
        self.login(self.other_reporter)
        response = self.client.get(reverse("tickets:attachment", args=[self.ticket.pk]))
        self.assertEqual(response.status_code, 404)

    def test_ticket_post_requires_csrf_token(self):
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.force_login(self.reporter)
        response = csrf_client.post(reverse("tickets:create"), {
            "category": SupportTicket.Category.HARDWARE,
            "equipment_name": "Office desktop",
            "subject": "Computer will not start",
            "description": "The computer does not start after pressing the power button.",
        })
        self.assertEqual(response.status_code, 403)
        self.assertEqual(SupportTicket.objects.count(), 1)

    @override_settings(DEBUG=False)
    def test_invalid_url_uses_custom_404_page(self):
        response = self.client.get("/this-page-does-not-exist/")
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")

    def test_server_error_handler_returns_custom_500_page(self):
        request = RequestFactory().get("/unavailable/")
        response = server_error(request)
        self.assertEqual(response.status_code, 500)
        self.assertContains(response, "We couldn't complete that request.", status_code=500)
