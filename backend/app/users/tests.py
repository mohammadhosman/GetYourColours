from django.contrib.auth import get_user_model
from django.test import TestCase
from django.db import IntegrityError
from django.core.exceptions import ValidationError

class UserModelTests(TestCase):
    def test_create_user_with_email(self):
        User = get_user_model()
        user = User.objects.create_user(
            username='testuser',
            email='test@email.com',
            password='testpass'
        )
        self.assertEqual(user.username, 'testuser')
        self.assertEqual(user.email, 'test@email.com')
        self.assertTrue(user.check_password('testpass'))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
    
    def create_user_with_name(self):
        User = get_user_model()
        user = User.objects.create_user(
            username='testuser',
            email='test@email.com',
            password='testpass',
            first_name='Moh',
            last_name='Osman'
        )
        self.assertEqual(user.first_name, 'Moh')
        self.assertEqual(user.last_name, 'Osman')
        self.assertEqual(user.email, 'test@email.com')
        self.assertEqual(user.username, 'testuser')

    def test_unique_email_constraint(self):
        User = get_user_model()
        email = 'user@email.com'
        User.objects.create_user(
            username='user1',
            password='pass1',
            email=email
        )
        with self.assertRaises(IntegrityError):
            User.objects.create_user(
                username='user2',
                password='pass2',
                email=email
            )

    def test_create_super_user(self):
        User = get_user_model()
        user = User.objects.create_superuser(
            username = 'admin',
            email = 'admin@email.com',
            password = 'adminpass'
        )
        self.assertEqual(user.email, 'admin@email.com')
        self.assertEqual(user.username, 'admin')
        self.assertTrue(user.check_password('adminpass'))
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)

    def test_first_name_max_length(self):
        User = get_user_model()
        user = User.objects.create_user(
            username="testuser",
            email='test@email.com',
            first_name='Moh' * 31,
            last_name='Osman'
        )

        with self.assertRaises(ValidationError):
            user.full_clean()

    def test_last_name_max_length(self):
        User = get_user_model()
        user = User.objects.create_user(
            username='testuser',
            email='test@email.com',
            password='testpass',
            first_name='Moh',
            last_name='Osman' * 31
        )
        with self.assertRaises(ValidationError):
            user.full_clean()