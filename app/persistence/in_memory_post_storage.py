import threading
from app.model.post import Post
from .post_storage import PostStorage


class InMemoryPostStorage(PostStorage):
    """
    Class to manage posts in a thread-safe manner.
    """

    def __init__(self):
        self._posts: list[Post] = []
        self._posts_lock = threading.Lock()

    def add_post(self, post: Post):
        with self._posts_lock:
            self._posts.append(post)

    def get_posts(self):
        with self._posts_lock:
            return self._posts.copy()

    def clear(self):
        with self._posts_lock:
            self._posts.clear()
