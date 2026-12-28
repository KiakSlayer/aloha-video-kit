# ALOHA video kit

**English** | [ไทย](README.th.md)

Everything the ALOHA team needs to make our videos with Claude:

- **Talking videos:** you film yourself, Claude edits it in our style (zooms, real photos behind you, Thai captions, sound, end card).
- **No-face videos:** no filming. Claude makes the video from a text and product pictures.

The brand, logo, mascot, product photos and approved claims are inside, so Claude follows them by itself.

> **Private.** For the ALOHA team only. Do not share this kit or use its style for another brand.

---

## What you need

| | |
|---|---|
| Computer | A Mac with an Apple chip (M1 or newer), or a Windows 10/11 PC. 8 GB of memory or more, 16 GB is better |
| Free space | About 10 GB |
| Claude | A paid Claude plan (Pro, Max, Team) or an API account |
| GitHub | A free account at [github.com](https://github.com). Send your username to Kiak, then accept the invitation in your email |

The setup downloads about 4 GB, so use good Wi-Fi.

---

## Step 1. Install the programs (once)

### Mac

1. Open the app **Terminal** (press Cmd + Space, type `Terminal`, press Enter).
2. Install Homebrew: go to [brew.sh](https://brew.sh), copy the command there, paste it in Terminal, press Enter. At the end it shows two or three lines under "Next steps": paste those too.
3. Paste this and press Enter:

```bash
brew install git gh node ffmpeg uv
```

4. Install Claude Code:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

5. Close Terminal and open it again.

### Windows

1. Open **PowerShell** (press the Windows key, type `PowerShell`, press Enter). Not "as administrator".
2. Paste these lines one by one. Click Yes when Windows asks.

```powershell
winget install -e --id Git.Git
winget install -e --id GitHub.cli
winget install -e --id OpenJS.NodeJS.LTS
winget install -e --id Gyan.FFmpeg
winget install -e --id astral-sh.uv
irm https://claude.ai/install.ps1 | iex
```

3. Close PowerShell and open it again. This matters: the new programs are only found in a new window.

---

## Step 2. Get the kit (once)

The same on Mac and Windows. Paste the first line and answer: **GitHub.com**, **HTTPS**, **Yes**, **Login with a web browser**.

```bash
gh auth login
```

Then:

```bash
cd ~
gh repo clone KiakSlayer/aloha-video-kit
cd aloha-video-kit
claude
```

Claude opens. The first time, sign in, and choose **Yes** when it asks if you trust this folder.

The kit is now the folder `aloha-video-kit` in your home folder. Keep it there: in OneDrive, iCloud or Google Drive it gets slow and can break.

---

## Step 3. Let Claude set it up (once)

In Claude, type:

```text
Set up the kit
```

Claude downloads the tools and tests each one. Say yes when it asks to run `bash kit.sh setup`. You can do something else meanwhile. When you see **ready**, you are done.

It stopped halfway? Type `Set up the kit` again. It continues where it stopped.

---

## Make a video

Open Terminal or PowerShell every time like this:

```bash
cd ~/aloha-video-kit
claude
```

**You filmed something**

```text
I finished a recording. It is in my Downloads folder, called IMG_1234.MOV. It is about how to photograph a bag. Edit it.
```

Tips for filming: hold the phone upright, one person facing the camera, a quiet room, HDR video off (iPhone: Settings, Camera, Record Video). Mistakes are fine: say the sentence again and Claude keeps the last good one.

**You have no footage**

```text
Make a no-face video: 4 tips for selling old sneakers. Use our sneaker photos.
```

You can write to Claude in Thai or English. It shows you pictures on the way and tells you where the finished file is. For a one-minute talking video a fast Mac needs about 10 minutes of computing, an older PC clearly longer.

**Before you post**

1. Watch it with sound. Claude cannot hear, so your ears are the only check.
2. Read the captions and the facts once more.
3. Kiak sees it before it goes online. Claude never posts anything by itself.

---

## Get the newest version

Our approved claims and brand rules change. Before a new video, type:

```text
Update the kit
```

Your own videos are never touched. They are in the folder `working` (talking videos) and `motion-lemo` (no-face videos), only on your computer. Back up the ones you want to keep.

---

## When something goes wrong

| You see | Do this |
|---|---|
| `gh repo clone` says not found | Accept the invitation from GitHub in your email, and check with `gh auth status` that you are signed in with that account |
| `claude`, `gh` or `winget` is not recognised | Close every window, open a new one, try again. Still wrong: repeat step 1 |
| `Missing on this computer: ...` | Repeat step 1 for that program, then open a new window |
| A line with **FAIL** in the test | Type `Fix the FAIL lines`. If that does not help, send Kiak a screenshot |
| Windows: the commands run in PowerShell and fail | Git is missing. Repeat `winget install -e --id Git.Git`, then restart Claude |
| Windows: strange errors about a path | Your Windows user name may have Thai letters or spaces. Tell Kiak |
| The colours look pale | The recording is in HDR. Switch it off on the phone; Claude can convert this one |
| Anything else | Copy the message into Claude and ask what it means |

**Windows note (December 2026):** the kit is built for Windows, but so far only tested on a Mac. If you are the first on Windows, please send Kiak the result of step 3, also when it works.

---

## What is inside

| Folder | What |
|---|---|
| `.claude/skills/` | The instructions Claude follows: talking videos, no-face videos, sound, brand, Thai copy, claims check |
| `brand/` | CI 4.0: start with `ALOHA-CI-v4.pdf`. Logo, mascot, fonts, colours |
| `_context/` | Approved claims, Thai wording, sizes, audience |
| `_assets/products/` | Product photos |
| `motion-lemo/_style/` | The no-face style and our sound rules |
| `working/` | Your videos and the downloaded tools. Not shared |
| `kit.sh` | Runs every tool. Claude uses it for you |

What the setup downloads, all free to use for our own videos: the film library [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) with recorded instruments, [earshot](https://github.com/Leonxlnx/earshot) for sound effects, Whisper for finding words in speech, MODNet for cutting out the speaker, and Skia for drawing. Licences: [CREDITS.md](CREDITS.md). Recordings are edited on your own computer and are not uploaded to a video service. Claude does see the text of what you say and some still frames, so that it can edit.

---

## For Kiak: add someone

On GitHub: the repository, **Settings**, **Collaborators**, **Add people**, their username. Remove them there when they leave the team.
