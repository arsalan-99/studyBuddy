from django.test import TestCase


class RoomApiTests(TestCase):
    def test_anonymous_cannot_create_room(self):
        res = self.client.post('/api/rooms/', {'name': 'x'})
        self.assertEqual(res.status_code, 403)
