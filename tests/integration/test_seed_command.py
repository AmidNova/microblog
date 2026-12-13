"""Integration tests for the ``flask seed`` demo-data command."""
import pytest
import sqlalchemy as sa

from app import create_app, db
from app.models import User, Post, Message
from app.seed_data import USERS, MESSAGES, DEMO_PASSWORD
from config import Config


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite://'
    ELASTICSEARCH_URL = None


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def count(model):
    return db.session.scalar(sa.select(sa.func.count(model.id)))


def test_seed_fills_an_empty_database(app):
    result = app.test_cli_runner().invoke(args=['seed'])

    assert result.exit_code == 0, result.output
    assert count(User) == len(USERS)
    assert count(Post) == sum(len(posts) for _, _, posts in USERS)
    assert count(Message) == len(MESSAGES)


def test_demo_account_can_log_in_and_has_unread_messages(app):
    app.test_cli_runner().invoke(args=['seed'])
    demo = db.session.scalar(sa.select(User).where(User.username == 'demo'))

    assert demo.check_password(DEMO_PASSWORD)
    assert demo.following_count() > 0
    assert demo.unread_message_count() > 0


def test_seed_refuses_a_non_empty_database(app):
    runner = app.test_cli_runner()
    runner.invoke(args=['seed'])

    result = runner.invoke(args=['seed'])

    assert result.exit_code != 0
    assert '--reset' in result.output
    assert count(User) == len(USERS)


def test_seed_reset_replaces_existing_data(app):
    u = User(username='someone', email='someone@example.com')
    db.session.add(u)
    db.session.commit()

    result = app.test_cli_runner().invoke(args=['seed', '--reset'])

    assert result.exit_code == 0, result.output
    assert count(User) == len(USERS)
    assert db.session.scalar(
        sa.select(User).where(User.username == 'someone')) is None


def test_every_seeded_post_respects_the_140_character_limit():
    for _, _, posts in USERS:
        for _, body in posts:
            assert 1 <= len(body) <= 140, body
