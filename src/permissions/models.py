class User:
    def __init__(self, user_id, name, is_admin=False):
        self.id = user_id
        self.name = name
        self.is_admin = is_admin


class Post:
    def __init__(self, post_id, title, author_id, is_public=False):
        self.id = post_id
        self.title = title
        self.author_id = author_id
        self.is_public = is_public
