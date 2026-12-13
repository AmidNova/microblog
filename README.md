# Welcome to Microblog!

This is an example application featured in my [Flask Mega-Tutorial](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world). See the tutorial for instructions on how to work with it.

The version of the application featured in this repository corresponds to the 2024 edition of the Flask Mega-Tutorial. You can find the 2018 and 2021 versions of the code [here](https://github.com/miguelgrinberg/microblog-2018). And if for any strange reason you are interested in the original code, dating back to 2012, that is [here](https://github.com/miguelgrinberg/microblog-2012).

## Demo data

A fresh install is empty. To fill it with a small fictional community (13 users, 90 posts in English, French and Spanish, follows and private messages):

```bash
flask db upgrade
flask seed            # refuses to run on a non-empty database
flask seed --reset    # wipes users, posts and messages, then seeds again
```

Log in as `demo` / `demo1234` (every demo user has the same password). The demo account follows six people and has three unread messages.

The dataset lives in `app/seed_data.py` and is the same on every run, so tests can rely on it.
