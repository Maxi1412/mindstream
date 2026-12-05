# MindStream · v0.1

An English-language, mobile-first personal knowledge feed. Working name and dark green aesthetic are provisional. No paid dependency, accounts, or analytics. This is an independently authored prototype, not a clone or official integration of any competitor.

## Use
Open `index.html` for a basic standalone preview. Local-file/browser restrictions may prevent embeds, install or persistent storage; original-source links remain available. For the installable app, publish the folder on HTTPS using GitHub Pages.

## GitHub deployment
Repository: Maxi1412/mindstream. Add the remaining prototype files, including `.github/workflows`. Under Settings → Pages, select GitHub Actions as the source. Run the Deploy MindStream workflow. Once Pages reports its actual URL, open it in Android Chrome and use Install app / Add to Home screen. Do not upload progress exports or credentials to a public repo.

## Optional daily content refresh
The starter app requires no key. For automatic discovery, enable YouTube Data API v3 in a Google Cloud project, create a restricted API key and store it as a GitHub Actions repository secret named `YOUTUBE_API_KEY`. Enable Actions and run Refresh educational catalog manually once. The scheduled job requests daily refresh; GitHub does not guarantee exact timing. It checks an allowlisted channel's identity before selecting public embeddable 30–900 second videos. Catalog data older than 30 days is excluded from the app. No video files, captions, or paid book content are copied. The workflow and live key-dependent fetch are not end-to-end tested yet; do not assume production readiness.

## Features implemented in local prototype
- Vertical scroll-snap, keyboard navigation, one embedded player at a time, external fallback.
- Ten starter items: six public source video entries, four independently authored concept cards, quizzes and reflection notes.
- Explore with local search and topic filters, external YouTube search, library, learning progress, goals, streak, review queue, preferences and local export/restore.
- Audio of original overview via device speech synthesis, not extraction of video audio.
- Offline app shell (not offline video), manifest, icons, update-on-network, local storage.

## Product roadmap
V0.2: Verify Android install, embeds, exact source durations, source-link validity, automatic discovery and review workflow; add multiple vetted creators, language preferences, duration filters, hide/show-more preferences, better library collections and content quality checks. V0.3: source-linked original book explainers, deeper topic paths, richer visual diagrams, validated learning exercises, optional sync and accessibility testing. Future: personalized ranking and human editorial verification; not a claim of proprietary competitor algorithm replication.

## Source and policy notes
TED-Ed official YouTube source entries: FWTNMzK9vG4, f2O6mQkFiiw, dqONk48l5vY, MMmOLN5zBLY, p7HKvqRI_Bo. TED official talk uses TED's embed. The four idea cards are original teaching notes with references, not copied paid summaries. TED usage policy: https://www.ted.com/about/our-organization/our-policies-terms/ted-talks-usage-policy ; YouTube player: https://developers.google.com/youtube/player_parameters ; YouTube policies: https://developers.google.com/youtube/terms/developer-policies ; YouTube search: https://developers.google.com/youtube/data/reference/rest/v3/search/list . Review terms for broader distribution or commercialization. Video player availability may vary by region and provider.
