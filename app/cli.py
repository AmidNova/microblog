import os
from flask import Blueprint
import click

bp = Blueprint('cli', __name__, cli_group=None)


@bp.cli.group()
def translate():
    """Translation and localization commands."""
    pass


@translate.command()
@click.argument('lang')
def init(lang):
    """Initialize a new language."""
    if os.system('pybabel extract -F babel.cfg -k _l -o messages.pot .'):
        raise RuntimeError('extract command failed')
    if os.system(
            'pybabel init -i messages.pot -d app/translations -l ' + lang):
        raise RuntimeError('init command failed')
    os.remove('messages.pot')


@translate.command()
def update():
    """Update all languages."""
    if os.system('pybabel extract -F babel.cfg -k _l -o messages.pot .'):
        raise RuntimeError('extract command failed')
    if os.system('pybabel update -i messages.pot -d app/translations'):
        raise RuntimeError('update command failed')
    os.remove('messages.pot')


@translate.command()
def compile():
    """Compile all languages."""
    if os.system('pybabel compile -d app/translations'):
        raise RuntimeError('compile command failed')


@bp.cli.command()
@click.option('--reset', is_flag=True,
              help='Delete all users, posts and messages before seeding.')
def seed(reset):
    """Fill the database with a demo community."""
    import random
    from datetime import datetime, timedelta, timezone
    import sqlalchemy as sa
    from app import db
    from app.models import (User, Post, Message, Notification, Task,
                            followers)
    from app.seed_data import (USERS, FOLLOWS, MESSAGES, DEMO_PASSWORD,
                               DEMO_LAST_READ_HOURS_AGO)

    existing = db.session.scalar(sa.select(sa.func.count(User.id)))
    if existing and not reset:
        raise click.ClickException(
            f'The database already has {existing} user(s). '
            'Run "flask seed --reset" to replace its content.')
    if reset:
        for table in (Notification, Message, Task):
            db.session.execute(sa.delete(table))
        db.session.execute(followers.delete())
        db.session.execute(sa.delete(Post))
        db.session.execute(sa.delete(User))
        db.session.commit()
        db.session.expunge_all()     # drop objects the bulk deletes made stale

    rng = random.Random(42)          # same dataset on every run
    now = datetime.now(timezone.utc)

    users = {}
    for username, about_me, _ in USERS:
        user = User(username=username, email=f'{username}@example.com',
                    about_me=about_me, last_seen=now - timedelta(
                        minutes=rng.randint(5, 3 * 24 * 60)))
        user.set_password(DEMO_PASSWORD)
        db.session.add(user)
        users[username] = user

    posts = 0
    for username, _, user_posts in USERS:
        for language, body in user_posts:
            assert len(body) <= 140, f'post too long: {body!r}'
            db.session.add(Post(
                body=body, language=language, author=users[username],
                timestamp=now - timedelta(minutes=rng.randint(30, 30 * 24 * 60))))
            posts += 1

    follows = 0
    for username, targets in FOLLOWS.items():
        for target in targets:
            users[username].follow(users[target])
            follows += 1

    for sender, recipient, hours_ago, body in MESSAGES:
        db.session.add(Message(author=users[sender],
                               recipient=users[recipient], body=body,
                               timestamp=now - timedelta(hours=hours_ago)))
    demo = users['demo']
    demo.last_message_read_time = now - timedelta(
        hours=DEMO_LAST_READ_HOURS_AGO)
    db.session.flush()
    demo.add_notification('unread_message_count', demo.unread_message_count())
    db.session.commit()

    click.echo(f'Seeded {len(users)} users, {posts} posts, {follows} follows '
               f'and {len(MESSAGES)} messages.')
    click.echo(f'Log in as "demo" / "{DEMO_PASSWORD}" '
               '(every demo user has the same password).')
