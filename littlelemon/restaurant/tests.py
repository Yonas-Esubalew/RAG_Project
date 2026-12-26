from django.test import TestCase
from django.urls import reverse

from .models import Menu


class DisplayMenuTests(TestCase):
    def test_displays_existing_menu_item(self):
        menu_item = Menu.objects.create(
            name="Greek Salad",
            price="12.50",
            description="Fresh greens and vegetables",
        )

        response = self.client.get(
            reverse("display_menu", args=[menu_item.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "menu_item.html")
        self.assertContains(response, "Greek Salad")
        self.assertContains(response, "12.50")
        self.assertContains(response, "Fresh greens and vegetables")

    def test_missing_menu_item_returns_404(self):
        response = self.client.get(reverse("display_menu", args=[999]))

        self.assertEqual(response.status_code, 404)
