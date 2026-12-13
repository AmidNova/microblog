"""Demo dataset used by the ``flask seed`` command.

Everything here is fictional. Each user has a short bio and a pool of posts
(max 140 characters, like the web form). A few users post in French or
Spanish so the "Translate" link shows up in the feed.
"""

DEMO_PASSWORD = 'demo1234'

# username, about_me, posts as (language, body)
USERS = [
    ('demo', 'Demo account. Look around, follow people, send a message.', [
        ('en', 'Hello Microblog! First post from the demo account.'),
        ('en', 'Trying out the explore page. Lots of interesting people here.'),
    ]),
    ('lea_martin', 'Backend dev in Lyon. Python, coffee and too many browser tabs.', [
        ('fr', 'Premier café, premier bug. La journée commence bien.'),
        ('en', 'Rewrote a 300-line function into four small ones. Tests still green. Best feeling.'),
        ('fr', 'Qui a eu l’idée de mettre une migration de base de données un vendredi à 17h ?'),
        ('en', 'Flask app factories make testing so much easier. One config per environment, done.'),
        ('en', 'Reminder: a passing test that never failed proves nothing. Watch it go red first.'),
        ('fr', 'Lyon sous la neige ce matin. Télétravail validé.'),
        ('en', 'SQLAlchemy 2.0 typed models are a joy once you get used to Mapped[...].'),
        ('en', 'Code review tip: ask questions instead of giving orders. Works better every time.'),
        ('fr', 'J’ai enfin compris les fixtures pytest. Tout devient plus simple.'),
    ]),
    ('kofi_mensah', 'Data engineer in Accra. Football on weekends, pipelines on weekdays.', [
        ('en', 'Our nightly pipeline ran in 12 minutes instead of 40. Partitioning is magic.'),
        ('en', 'Big match tonight. Laptop closed at 7, no exceptions.'),
        ('en', 'Data quality checks caught a null explosion before it hit the dashboard. Worth every line.'),
        ('en', 'If your DAG has 200 tasks, maybe it should be three DAGs.'),
        ('en', 'Jollof debate in the office again. Ghana wins, obviously.'),
        ('en', 'Learning dbt tests this week. Schema tests for free, why did I wait so long?'),
        ('en', 'Idempotent jobs: run them twice, get the same result. Sleep better at night.'),
        ('en', 'Three goals in the last ten minutes. What a game.'),
    ]),
    ('sofia_garcia', 'QA engineer in Madrid. I break things for a living.', [
        ('es', 'Hoy encontré un bug que nadie podía reproducir. Era la zona horaria, como siempre.'),
        ('en', 'Boundary values: test 0, 1, max and max+1. You will be surprised how often max+1 passes.'),
        ('en', 'Flaky test? It is not flaky, it is telling you something about your app.'),
        ('es', 'Primer día con Playwright. Los selectores por rol son una maravilla.'),
        ('en', 'Exploratory testing session today: 90 minutes, 4 bugs, 1 very confused developer.'),
        ('en', 'A test plan is a conversation, not a document nobody reads.'),
        ('es', 'Madrid, 18 grados en diciembre. No me quejo.'),
        ('en', 'Wrote my first Gherkin scenario with the product owner sitting next to me. Game changer.'),
        ('en', 'Unicode usernames break more apps than you think. Try one today.'),
    ]),
    ('yuki_tanaka', 'Frontend dev. Tokyo to Paris. Self-appointed ramen critic.', [
        ('en', 'Found a ramen place near République that tastes like home. Not sharing the address.'),
        ('en', 'CSS grid finally clicked. Three lines replaced a whole layout library.'),
        ('en', 'Accessibility audit done. Turns out our buttons were not buttons.'),
        ('en', 'Dark mode shipped. Users asked for it for two years.'),
        ('en', 'Paris metro at 8:30 is a full-body workout.'),
        ('en', 'Small UI tip: empty states deserve design too. An empty page feels broken.'),
        ('en', 'Learning French: I can now order a croissant without panicking.'),
    ]),
    ('omar_haddad', 'DevOps student. If it is not in CI, it does not exist.', [
        ('en', 'Pipeline went from 14 minutes to 4 by caching dependencies. Do it today.'),
        ('en', 'Branch protection on main, PR reviews required. My team hates me now. They will thank me later.'),
        ('en', 'Nightly builds catch the bugs nobody pushed. Dependencies change while you sleep.'),
        ('en', 'Docker image down from 1.2 GB to 140 MB with a slim base and a multi-stage build.'),
        ('en', 'GitHub Actions matrix: one YAML, three Python versions, zero excuses.'),
        ('en', 'Rule of thumb: if you deploy it by hand twice, script it the third time.'),
        ('en', 'Green pipeline, green tea, good day.'),
        ('en', 'Pinned all dependencies. Reproducible builds or nothing.'),
    ]),
    ('chloe_dubois', 'Product designer. Cares about empty states more than most people.', [
        ('fr', 'Un bon formulaire, c’est un formulaire qui explique ses erreurs.'),
        ('en', 'User interviews this week. Five people, five completely different ways to use the same button.'),
        ('fr', 'Je teste chaque maquette sur un vieux téléphone. Toujours.'),
        ('en', 'Microcopy matters. "Something went wrong" helps nobody.'),
        ('fr', 'Exposition Matisse ce weekend. Les couleurs, quelle claque.'),
        ('en', 'Design systems are less about components and more about decisions people stop re-making.'),
        ('en', 'Onboarding flow cut from 7 steps to 3. Sign-ups up 20%.'),
    ]),
    ('arjun_patel', 'ML engineer. Turning coffee into models since 2019.', [
        ('en', 'Model accuracy 94%. Then we checked the test set for leakage. Now 81%. Honest numbers only.'),
        ('en', 'Feature store finally in production. No more "which version of the data was this?"'),
        ('en', 'Unit testing ML code is possible. Start with the data transformations.'),
        ('en', 'Chai > coffee. Fight me.'),
        ('en', 'Reproducibility: fix your random seeds, pin your libraries, log your data version.'),
        ('en', 'Spent the day labeling data. Respect to everyone who does this full time.'),
        ('en', 'Small models that ship beat big models that do not.'),
    ]),
    ('emma_schmidt', 'Security researcher in Berlin. Please rotate your keys.', [
        ('en', 'Found an API that accepted an empty password. In 2026. Report sent.'),
        ('en', 'Input validation on the server, always. The frontend is a suggestion.'),
        ('en', 'Your .env file is not a secret if it is in the repo history.'),
        ('en', 'Berlin Christmas markets are open. Glühwein and threat modeling, my favourite combo.'),
        ('en', 'Token expiry is a feature. One hour is plenty for most APIs.'),
        ('en', 'Fuzzing found a crash on a null JSON body. Always test the weird inputs.'),
        ('en', 'Least privilege: give the CI token only what it needs, nothing more.'),
    ]),
    ('lucas_bernard', 'Teaching assistant in software testing. Ask me about mutation testing.', [
        ('en', 'Coverage tells you what you executed, not what you checked. Mutation testing tells you the rest.'),
        ('fr', 'Correction des TP ce soir. Beaucoup de tests sans assertions…'),
        ('en', 'Test pyramid reminder: many unit tests, some integration, a few end-to-end.'),
        ('en', 'Red, green, refactor. The refactor step is the one everybody skips.'),
        ('en', 'A good bug report has steps, expected, actual. That is it.'),
        ('fr', 'Meilleure question de la semaine : « Pourquoi mon test passe alors que le code est faux ? »'),
        ('en', 'Equivalence partitioning saves you from writing 100 tests that check the same thing.'),
    ]),
    ('nina_ivanova', 'Bookworm and Rust learner. Currently reading Dune again.', [
        ('en', 'The borrow checker and I are on speaking terms now.'),
        ('en', 'Re-reading Dune. Still the best opening chapter in sci-fi.'),
        ('en', 'Library card is my most-used subscription.'),
        ('en', 'Rewrote my CLI tool in Rust. 40x faster, 10x more compiler errors along the way.'),
        ('en', 'Book club pick for January: The Left Hand of Darkness.'),
        ('en', 'Rainy Sunday, tea, and a 600-page novel. Perfect.'),
    ]),
    ('mamadou_diallo', 'Engineering student in Paris. Chess, code and late-night debugging.', [
        ('fr', 'Partie d’échecs perdue en 20 coups. J’ai encore oublié de roquer.'),
        ('en', 'Group project tip: agree on the Git workflow on day one, not day thirty.'),
        ('fr', 'Exam de réseaux demain. Le modèle OSI n’a plus de secrets pour moi (presque).'),
        ('en', 'My first pull request got 14 comments. Learned more from it than from a full course.'),
        ('en', 'Debugging at 2am: the bug was a missing comma. Every time.'),
        ('fr', 'Le RER B en retard, quelle surprise.'),
        ('en', 'Finally beat my roommate at blitz. Revenge tastes sweet.'),
    ]),
    ('grace_okafor', 'Mobile dev in Lagos. Flutter by day, jollof by night.', [
        ('en', 'Shipped offline mode for our app. Users on slow networks are users too.'),
        ('en', 'Widget tests in Flutter are underrated. Fast and reliable.'),
        ('en', 'Lagos traffic gave me time to finish a whole podcast series.'),
        ('en', 'App size down 30% after removing unused assets. Check your bundle today.'),
        ('en', 'Jollof wars: Nigeria, of course. Sorry Kofi.'),
        ('en', 'Accessibility labels on every icon button. Screen reader users notice.'),
    ]),
]

# Who follows whom. Every user listed follows the users after the arrow.
FOLLOWS = {
    'demo': ['lea_martin', 'kofi_mensah', 'sofia_garcia', 'omar_haddad', 'chloe_dubois',
             'lucas_bernard'],
    'lea_martin': ['sofia_garcia', 'omar_haddad', 'lucas_bernard', 'yuki_tanaka', 'demo'],
    'kofi_mensah': ['arjun_patel', 'grace_okafor', 'omar_haddad', 'demo'],
    'sofia_garcia': ['lucas_bernard', 'emma_schmidt', 'lea_martin', 'demo'],
    'yuki_tanaka': ['chloe_dubois', 'lea_martin', 'nina_ivanova'],
    'omar_haddad': ['lea_martin', 'emma_schmidt', 'kofi_mensah', 'mamadou_diallo'],
    'chloe_dubois': ['yuki_tanaka', 'sofia_garcia', 'demo'],
    'arjun_patel': ['kofi_mensah', 'nina_ivanova', 'emma_schmidt'],
    'emma_schmidt': ['omar_haddad', 'sofia_garcia', 'arjun_patel'],
    'lucas_bernard': ['sofia_garcia', 'lea_martin', 'mamadou_diallo'],
    'nina_ivanova': ['arjun_patel', 'yuki_tanaka', 'emma_schmidt'],
    'mamadou_diallo': ['omar_haddad', 'lucas_bernard', 'kofi_mensah', 'lea_martin'],
    'grace_okafor': ['kofi_mensah', 'yuki_tanaka', 'arjun_patel'],
}

# Private messages: (sender, recipient, hours ago, body).
# Messages to 'demo' sent after its last read time show up as unread.
MESSAGES = [
    ('demo', 'lea_martin', 70, 'Hi Léa, loved your post about pytest fixtures. Any resource to start?'),
    ('lea_martin', 'demo', 68, 'The official pytest docs are great. Start with fixtures and parametrize.'),
    ('kofi_mensah', 'demo', 30, 'Welcome to Microblog! Ping me if you want to talk data pipelines.'),
    ('sofia_garcia', 'demo', 5, 'Hey! Found a bug on the explore page, want to pair on it tomorrow?'),
    ('lucas_bernard', 'demo', 2, 'Reminder: test reports are due Friday. Coverage numbers too, please.'),
]
DEMO_LAST_READ_HOURS_AGO = 48
