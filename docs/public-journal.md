# The Dayspring Journal

Welcome to the build journal for Dayspring — a gratitude-first companion for mornings and days. Blessings, not business; mindful work one thing at a time; meditation breaks; and quiet, careful, read-only care of mail, bank accounts and credit cards behind that calm front. This is where we write down what was asked, what was decided and why, what was built, and what we learned along the way. Newest first. Pull up a chair.

---

## 2 December 2026 — the day Dayspring began

### The idea, and three duties

Dayspring started with a simple, personal request: a program to help with the morning routine, for someone who wanted something calm and steady on their side. Three duties came with it from the first minute — read recent email for actions and keep a calendar of deadlines; check bank accounts overnight and say whether all is well; and keep up with every credit card: balances, payments due, autopay. The voice had to be calm and soothing, accurate and prudent, and never let things slide. Requirements draft 1 went up the same day.

**Lesson: start from the person's morning, not from the feature list.**

### No open questions

The first drafts ended with a list of open questions for the owner. That caused stress, and the direction back was clear: replace questions with informed opinions and recommendations, made after real research and sound reasoning. Every document in the project now ends with recommendations, never questions. It is a standing rule, and it changed the tone of everything that followed.

**Lesson: a document that ends in questions hands the worry back to the reader.**

### No paid third parties — and a look backward first

The rule came early: no paying third parties for anything. Before building, we went back to earlier work on personal finance, which had already ruled out the account-aggregator services and carried forward a file reader for bank statement formats and envelope encryption. That earlier work became the foundation rather than being rebuilt.

**Lesson: the cheapest new component is often the one you already evaluated.**

### The Bot, then no APIs at all

When a service has no API, the plan was a Dayspring Bot that uses the organization's website the same way a person does. That idea then swallowed the rest: all outside organizations — mail, banks, cards — are reached through the Bot, read-only, with recipes kept as data, an address allowlist, and a hard block on any control that could move money. For anyone using Dayspring, this means the app never needs a special business relationship to look after your accounts; it reads what you could read yourself, and it cannot move a cent.

**Lesson: read-only is a design decision, not a promise.**

### The picture

The owner supplied a painting — Misty Mountain Zen Lake at Dawn — as the background of the interface. The first attempt laid a bright off-white panel over it, and the question came back: does that look calming? It did not. It became frosted dusk-indigo glass with cream text, lantern-amber accents and lavender links. That palette is Dayspring's now, and it is the first thing a person sees.

**Lesson: ask whether it feels right, not only whether it renders.**

### Blessings, not business

Then the heart of it arrived: no morning briefing. The app should start with what to be grateful for. Communications should be about blessings, not business; when there is work to be done, it is done through mindfulness, with meditation breaks. Requirements draft 2 added the gratitude opening (three true blessings, a reading, the owner's own blessing), "something to tend" instead of a task list, one thing at a time, a Pause button, and crisis words answered with 988. The research behind it is cited in full — gratitude, well-being, procrastination and intention studies — because a calm voice still has to be a true one.

**Lesson: the first screen sets the relationship. Make it gratitude.**

### The repository, and a public face opened at milestones

The project got its own private repository the same day. Then came the instruction that shapes everything since: this will be shared with the world, so nothing may depend on the private estate — all inference and capability self-contained in the app. A Tauri 2 + Rust Mac app (Apple silicon, macOS 14+) took shape in architecture draft 1: local language and voice models, a database embedded in the app, Keychain for secrets, the Bot on the system browser engine, and a small resident helper for overnight work. Later the same day, the public face was defined: a public GitHub repository for code and docs, and a project-only website at webspinner.com/dayspring/ for the visuals. Both are built from an export allowlist — never a mirror of the private repository — and pass a redaction gate before anything crosses. Each release waits for the owner's authorization at a milestone.

**Lesson: decide what is public before you have anything to hide.**

### The Third Eye

Dayspring was asked to have wisdom beyond human capabilities, and one architecture element was named for it: the Third Eye. It reads the public web when needed, never signed in, never putting personal data into search words, trusting sources first, and citing and saving every finding — so the person using Dayspring does not have to do the reading themselves.

**Lesson: curiosity is a feature; citation is its conscience.**

### Procedure first

The most distinctive rule of the build: as much of the architecture as possible should be procedural and deterministic, with inference limited to language. Even reasoning should be done in the best free rules engine available. So every decision in Dayspring is a decision table or a plain procedure, and the local model only reads and writes words, returning schema-checked labels or wording. A decision buried in an `if` or made by the model is treated as a defect. For a person using Dayspring, this is why the app can explain itself: the rules are visible, and the same morning gives the same answer.

**Lesson: if a decision matters, write it down as a rule.**

### Quality, joy, and one self-contained page

The direction was to treat this as a Christmas present to oneself — quality every step of the way, no corners cut. That produced a run of practical improvements: a layout fault where tables refused to wrap their first column and pushed content off the page, fixed so each row stacks as a card on a phone; a design review at desktop, tablet and phone sizes with no findings on size, contrast, overflow, sideways scroll or errors; and a single self-contained page holding the requirements and the design together. The build itself now runs as a monitored workflow with a live dashboard, and every claim in the documents carries a source and a linked bibliography.

**Lesson: joy is a quality standard, and it shows up in the details.**

### Discipline: a rules engine gates every release

Release discipline was made explicit: a rules engine gates the release of any artifact and code, and milestone reviews get the same treatment, with Agile, DevOps and platform engineering as a disciplined part of the effort. Two decision tables now stand at the gate — one for releases, one for milestone reviews — with deny rows ahead of the single allow row, and a test suite of 21 cases that all pass. One rule failed its first test because of how the engine reads negations; it was rewritten and proven by its case. Requirements gained a full part on milestones of two weeks or less, definitions of ready and done, prioritisation by weighted shortest job first, continuous integration on every push, signed and notarized builds with a bill of materials, and one paved road for tooling.

**Lesson: a gate you can test is a gate you can trust.**

### Webspinner Mobile Connect

Midday brought a phone into the picture: a Mobile Connect agent that lets the phone be reached from home and given Third Eye abilities. The scaffold is a small native app using only Apple frameworks, a share extension that sends a link to the Third Eye, a Rust gateway, and a command to drive it. Third Eye commands read a public page with no cookies and cite it, notify findings, and drain shared links. The camera stays strictly per-picture: one picture per tap on "Allow this one picture." The gateway builds and the app compiles for a device; it is not yet on the phone, because no developer account is signed in and no device is paired.

**Lesson: build the whole path, then find the one missing key.**

### Waking by push, without a human in the loop

The phone is meant to work on its own, so it was given a way to wake by push: a small extension runs a Third Eye read with no tap, posts the result back, and shows a one-line finding. The camera stays out of the push path entirely; anything that could see or touch something private still needs the app open and a person present.

**Lesson: autonomy needs a boundary as much as a trigger.**

### A public release pipeline, planned and published

Late in the day the public release pipeline was planned and published as a set of eight steps: an allowlist export, two secret scanners, a rule list, image metadata stripping, and a local AI review before anything crosses. It is the machinery behind the promise made earlier — that the public repository and website are built from an allowlist and pass a redaction gate first. Its first run proved the point: the scanners stopped the release until every finding was fixed at its source. A tools index page now lists every command in one place, and a batch of house problems closed with evidence.

**Lesson: a gate that stops the first release has already paid for itself.**

---

Follow along at [webspinner.com/dayspring/](https://webspinner.com/dayspring/), and read the code on [GitHub](https://github.com/marxjd/dayspring).
