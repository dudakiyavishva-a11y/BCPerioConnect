
from django.test import TestCase
from django.contrib.auth.models import User
from .models import UserProfile


class UserProfileTest(TestCase):

    def test_patient_profile_creation(self):
        user = User.objects.create_user(
            username='patient1',
            password='test12345'
        )

        profile = UserProfile.objects.create(
            user=user,
            role='patient',
            phone='9876543210'
        )

        self.assertEqual(profile.role, 'patient')
        self.assertEqual(profile.phone, '9876543210')

    def test_dentist_profile_creation(self):
        user = User.objects.create_user(
            username='dentist1',
            password='test12345'
        )

        profile = UserProfile.objects.create(
            user=user,
            role='dentist'
        )

        self.assertEqual(profile.role, 'dentist')

    def test_default_role(self):
        user = User.objects.create_user(
            username='patient2',
            password='test12345'
        )

        profile = UserProfile.objects.create(user=user)

        self.assertEqual(profile.role, 'patient')
