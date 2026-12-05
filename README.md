# MindStream · v0.1

An English-language, mobile-first personal knowledge feed. Working name and dark green aesthetic are provisional. No paid dependency, accounts, or analytics. This is an independently authored prototype, not a clone or official integration of any competitor.

## Use
Open `index.html` for a basic standalone preview. Local-file/browser restrictions may prevent embeds, install or persistent storage; original-source links remain available. For the installable app, publish the folder on HTTPS using GitHub Pages.

## GitHub deployment
Repository: Maxi1412/mindstream. The selected GitHub Pages source is Deploy from a branch, main, /(root). The PWA files are served directly from the root; no custom deployment workflow is active. The intended URL is https://maxi1412.github.io/mindstream/. Open it in Android Chrome after Pages publishes the commit. Use Install app / Add to Home screen. Do not upload progress exports or credentials to a public repo.

## Optional daily content refresh
The starter app requires no key. The original discovery script and both workflow templates are preserved, but the templates in docs/workflows/ are inactive. To enable automatic discovery, configure a restricted YouTube Data API v3 key as the YOUTUBE_API_KEY Actions secret and choose a compatible deployment strategy. In branch-source mode, commits made with the built-in GITHUB_TOKEN do not trigger a new Pages build; use the alternative custom Pages workflow only after explicitly switching Pages source to GitHub Actions. No live key-dependent fetch has been validated. The discovery script checks approved public embeddable 30–900 second videos and never downloads video media.

## Features implemented
- Vertical scroll-snap, keyboard navigation, one embedded player at a time, external fallback.
- Ten starter items: six public source video entries, four independently authored concept cards, quizzes and reflection notes.
- Explore with local search and topic filters, external YouTube search, library, learning progress, goals, streak, review queue, preferences and local export/restore.
- Audio of original overview via device speech synthesis, not extraction of video audio.
- Offline app shell (not offline video), manifest, icons, update-on-network, local storage.

## Product roadmap
V0.2: Verify Android install, embeds, exact source durations, source-link validity, automatic discovery and review workflow; add multiple vetted creators, language preferences, duration filters, hide/show-more preferences, better library collections and content quality checks. V0.3: source-linked original book explainers, deeper topic paths, richer visual diagrams, validated learning exercises, optional sync and accessibility testing. Future: personalized ranking and human editorial verification; not a claim of proprietary competitor algorithm replication.

## Source and policy notes
TED-Ed official YouTube source entries: FWTNMzK9vG4, f2O6mQkFiiw, dqONk48l5vY, MMmOLN5zBLY, p7HKvqRI_Bo. TED official talk uses TED's embed. The four idea cards are original teaching notes with references, not copied paid summaries. TED usage policy: https://www.ted.com/about/our-organization/our-policies-terms/ted-talks-usage-policy ; YouTube player: https://developers.google.com/youtube/player_parameters ; YouTube policies: https://developers.google.com/youtube/terms/developer-policies ; YouTube search: https://developers.google.com/youtube/data/reference/rest/v3/search/list . Review terms for broader distribution or commercialization. Video player availability may vary by region and provider.

## V0.2 immersive discovery
Full-height scroll-snap reels, full-bleed previews, unobstructed embedded playback, direct native video, next/previous buttons during playback. Native landscape media and third-party embeds preserve original aspect ratio during playback. Live provider adapters: Wikimedia Commons (license/creator attribution), NASA Image and Video Library, Wikipedia extracts (CC BY-SA). Four additional TED talks curated from TED's site. Discovery is paginated, deduplicated and loaded in batches; retries are available when an upstream source runs out or fails. Native media duration is checked when loaded; unverified source duration is not represented as a verified duration. Existing state key unchanged, remote entries retained for saved/learned items. Live provider and Android behavior require device testing. No new API key needed for the three new adapters. Source providers are contacted when feed loads; no video files downloaded into repo.

V0.2.1: 26 bundled entries (22 videos, 4 original ideas), 10 additional duration-verified TED talks from official playlists and two attributed native videos (including a portrait NASA eclipse animation). Proactive source prefetch and native autoplay muted for duration-known clips. Portrait native video uses an edge-to-edge player; embedded third-party players remain unobstructed. External provider requests and actual Android playback still require live testing.
