from django.test import TestCase
from django.urls import reverse

from .models import Reservation


class ReservationViewTests(TestCase):
    def test_valid_post_saves_reservation_and_renders_success(self):
        response = self.client.post(
            reverse("reservation"),
            {
                "first_name": "Ada",
                "last_name": "Lovelace",
                "email": "ada@example.com",
                "phone": "555-0100",
                "date": "2026-12-31",
                "time": "18:30",
                "guest_count": "2",
                "comments": "Window seat",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Reservation submitted successfully!")
        self.assertEqual(Reservation.objects.count(), 1)
        reservation = Reservation.objects.get()
        self.assertEqual(reservation.first_name, "Ada")
        self.assertEqual(reservation.guest_count, 2)

    def test_invalid_post_renders_errors_without_saving(self):
        response = self.client.post(
            reverse("reservation"),
            {"first_name": "Ada"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")
        self.assertEqual(Reservation.objects.count(), 0)
