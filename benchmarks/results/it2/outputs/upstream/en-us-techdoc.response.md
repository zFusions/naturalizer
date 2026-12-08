**First rewrite**

## Getting started

This section covers setup. You'll need Node.js 20.11 or later.

1. **Clone the repository:** `git clone https://github.com/example/quillmark.git`
2. **Install dependencies:** `npm ci` installs the packages and gives a reproducible setup.
3. **Start the server:** `npm run dev -- --port 4173`

Quillmark is now set up.

**Tells that survived the first rewrite**

- Bold labels on every list item (§19).
- "This section covers setup": the text describing itself (§25).
- A closing line that adds nothing (§2).

**Final rewrite**

## Getting started

You need Node.js 20.11 or later.

1. Clone the repository with `git clone https://github.com/example/quillmark.git`.
2. Install the dependencies with `npm ci`, which gives a reproducible setup.
3. Start the server with `npm run dev -- --port 4173`.

Quillmark should now be running on port 4173.

All commands are unchanged. I removed the emojis, the welcome and "let's dive in" wrapper, and the bold labels. Technical text stays neutral and plain.
