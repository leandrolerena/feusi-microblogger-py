from app.model.post import Post
from app.model.user import User
from app.persistence import InMemoryPostStorage


def test_clear_removes_all_posts():
    storage = InMemoryPostStorage()
    author = User(name="test_user")
    storage.add_post(Post(content="first", user=author))
    storage.add_post(Post(content="second", user=author))

    storage.clear()

    assert storage.get_posts() == []
