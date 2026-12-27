# Daily Shorts: Format and Pipeline

How to post one AI-made short a day to Instagram Reels and TikTok, and let yesterday's numbers write tomorrow's script. Learned 27 December 2026 from two posts.

## The format: "But... So you build..."

Reference: [@AylaTechAI](https://x.com/AylaTechAI/status/2136719675396338093), 26 Dec 2026. 100s, 9:16, 752K views, 7.4K likes, 1.6K bookmarks.

**Measured with `tools/flow_report.py`:** one hard cut in 100 seconds, -8.8 LUFS. It's one continuous 3D world; the camera glides from step to step. It doesn't need cuts because the world keeps changing.

**The script is a chain.** Premise, then problem, fix, new problem, fix, until the last fix is the payoff:

```
If you put a baby lion in your house, he has a home.
But as he grows, your house becomes too small.
So you turn part of your backyard into a secure space...
But rain wets the ground... So you build a wooden shelter... That's the den.
But the shelter only shades his bed... So you extend the roof...
But the den takes his running space... So you build a second area...
But the path separates them... So you connect them with a tunnel... That's the tunnel.
But the tunnel blocks your path... So you raise it on posts...
But the entrance is too high... So you add a ramp at each end.
Now your lion has his own bridge. And that's how.
```

Eight "But"s, eight "So"s. Every fix causes the next problem: causation, not a list. Each structure gets a name the moment it's done ("That's the den."), which is the line people repeat. The last line, "And that's how.", is cut short so the video loops into its own first line.

**The look:**
- Toon-shaded 3D with soft ink outlines, flat colours, a sunny suburban backyard. One world for the whole film.
- The world accumulates: nothing built is ever removed, so the last frame shows every step at once.
- Captions in 2 to 4 word chunks, white with a dark outline, low centre, one keyword per chunk in yellow ("strong **fencing**", "a **mesh** roof").
- Labels pop in 3D as the name lands: "DEN", "TUNNEL", "2 YEARS". Red X on a problem, yellow arrows on a fix, one thought bubble.
- One calm AI narrator, no music swells.

**Why it works:** the premise is a picture ("a baby lion in your house"), every 8 to 12 seconds there's a new problem (a fresh hook), and the build is satisfying to watch for the same reason a home renovation is.

**Episode ideas in the same chain:** a pet shark in an apartment, a giraffe that needs a bedroom, a penguin in Dubai, a growing elephant in a houseboat. For a brand: "If your startup gets 10 users, a spreadsheet works. But at 10,000..." and the product is the last fix.

### Building it here

| Part | How | Note |
| --- | --- | --- |
| Script | Claude writes the chain from the template above: premise, 6 to 9 But/So pairs, a name per structure, a cut-short last line | 80 to 100s at 155 wpm is about 230 to 260 words |
| World | Three.js in HyperFrames, `MeshToonMaterial` plus an inverted-hull outline; fences, posts, ramps and roofs are boxes and cylinders, which code draws well | Follow `docs/code-3d-playbook.md`: stills, grey version, critic |
| The animal | A licensed or CC0 rigged model, checked before use. Code draws animals badly, so don't generate the hero | Rigging tools in the playbook's repo list (UniRig) if a model has no bones |
| Camera | One continuous move, a glide or orbit per beat, locked to the voice | The world is the cut |
| Voice | `/media-use` (TTS) | One voice for the whole series |
| Captions | HyperFrames captions from the voice's word timings, keyword in yellow | `references/captions.md` in `/hyperframes` |
| Labels and marks | `/kinetic-type` for "DEN", "TUNNEL"; red X and arrows as 3D sprites | |

## The pipeline: script, video, queue, post, data, script

The loop from a Threads post by @barron_li88 (screenshot shared 27 Dec 2026). They claim 38M views and 30K followers in about a month, organic, with a dashboard showing 38,878,763 views and 37,397 followers. Their tools: Claude writes, Hype Shifu animates, Google Drive queues, Manus posts, Gmail reports, Google Sheets logs.

Our version, with what's already connected to this workspace:

| Step | Ours | Status |
| --- | --- | --- |
| 1. Read yesterday's numbers, write today's script | A Claude scheduled task, daily, in a fresh cloud session. Reads the results sheet, picks the angle that won, writes the script into `daily/<date>/SCRIPT.md` | Ready to set up |
| 2. Script to video | A HyperFrames series template (one project, the episode's script and assets as variables), rendered to 9:16 MP4 in the cloud session | To build once per format |
| 3. Queue | Upload the MP4 and caption to a Google Drive "Queue" folder (Drive connector) | Ready |
| 4. Post | One of the three routes below | Needs your accounts |
| 5. Numbers | Instagram Insights and TikTok video stats, 24h and 72h after posting | Needs the same tokens |
| 6. Log, then repeat | A results sheet: date, premise, hook line, views, watch time, shares, saves. Winners get a new episode in the same chain the next day | Ready |

### Posting: three routes

1. **A scheduler with one API for both** (Blotato, Postiz, Buffer and the like). One key, posts to Reels and TikTok, and they've already passed TikTok's audit. Fastest to set up. Monthly fee.
2. **The platforms' own APIs.**
   - Instagram: the Content Publishing API needs a Professional account and a Meta app. The video has to be at a public URL when you publish. The 24-hour cap is 50 posts on Meta's quota page (another page says 100), so read `content_publishing_limit` at runtime ([Meta docs](https://developers.facebook.com/docs/instagram-platform/content-publishing/)).
   - TikTok: the Content Posting API. **Until the app passes TikTok's audit, every Direct Post is private** and at most 5 users can post in 24 hours ([TikTok docs](https://developers.tiktok.com/doc/content-posting-api-get-started), [guidelines](https://developers.tiktok.com/doc/content-sharing-guidelines)). The audit needs a website with terms and privacy pages and a demo video of the flow.
3. **Human in the loop.** The pipeline does everything up to step 3 and sends the file and caption to your phone. You tap post. Zero API approval, 30 seconds a day, and a person checks every video before it's public.

Start with route 3 for the first two weeks, so every video gets a human look while the template settles. Then move to route 1.

### Rules for an unattended daily run

- The run works only in its own folder and only posts to the named accounts.
- Every video passes `npx hyperframes check`, the critic subagent and a spelling check before it reaches the queue. One failure means no post that day, and a note instead.
- Never use a real person's likeness, a real brand's character, or a copyrighted character. Original animals and places only.
- Keys go through the environment's network secrets (`request_credential`), never into the repo.
- A weekly summary of what won and why goes into the sheet, so a human can steer.
