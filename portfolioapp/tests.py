from django.test import TestCase
from django.urls import reverse

from portfolioapp.models import Contact


class PortfolioViewsTests(TestCase):
    def test_home_page_renders_valid_assets(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ambika_Kumari_Resume.pdf')
        self.assertContains(response, 'singhambika040@gmail.com')
        self.assertContains(response, 'github.com/Ambika-kumari-2004')
        self.assertContains(response, 'linkedin.com/in/ambika-kumari-93500435b')
        self.assertContains(response, 'SAIL / BSL')
        self.assertContains(response, 'Todo / Task Management Web App')
        self.assertContains(response, 'Expense Tracker')
        self.assertContains(response, 'Introduction to Machine Learning')
        self.assertContains(response, 'Unlocking AI for Everyone')
        self.assertContains(response, 'js/main.js')
        self.assertNotContains(response, 'django.pdf')
        self.assertNotContains(response, 'pro.png')

    def test_contact_get_redirects_to_contact_section(self):
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], f"{reverse('home')}#contact")

    def test_contact_post_valid_normalizes_phone_and_saves(self):
        response = self.client.post(
            reverse('contact'),
            {
                'name': 'Test Visitor',
                'email': 'visitor@example.com',
                'number': '+91 93343-11934',
                'content': 'Hello Ambika, interested in collaborating on an AI project.',
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Contact.objects.count(), 1)
        contact = Contact.objects.first()
        self.assertEqual(contact.number, '9334311934')
        self.assertEqual(str(contact), 'Test Visitor (visitor@example.com)')
        self.assertContains(response, 'Thank you for reaching out! Your message has been sent.')

    def test_contact_post_invalid_phone_preserves_input_and_shows_error(self):
        response = self.client.post(
            reverse('contact'),
            {
                'name': 'Test Visitor',
                'email': 'visitor@example.com',
                'number': '12345',
                'content': 'Hello Ambika, testing validation.',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Contact.objects.count(), 0)
        self.assertContains(response, 'Please enter a valid 10-digit phone number.')
        self.assertContains(response, 'value="Test Visitor"')

    def test_contact_post_invalid_email_shows_error(self):
        response = self.client.post(
            reverse('contact'),
            {
                'name': 'Test Visitor',
                'email': 'not-an-email',
                'number': '9334311934',
                'content': 'Hello Ambika, testing email validation.',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Contact.objects.count(), 0)
        self.assertContains(response, 'Please enter a valid email address.')
