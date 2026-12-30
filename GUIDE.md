# The Grid Down Starter Kit

Offline AI, Wikipedia and maps on one USB stick, before the lights go out.
A free guide from Joseph, The Wired Watchman.

When the power's out and the internet's gone, your phone turns into a very expensive flashlight. I've spent nearly 30 years fixing machines at 2 A.M., and the first rule I learned is simple: have the manual *before* you need it. This kit is how I keep useful knowledge on a stick that lives in an ammo can. No account, no subscription, and after setup, no internet.

## What goes on the stick

| Layer | What it does | Status |
|---|---|---|
| **1. The AI** | A chat assistant that runs on your own computer. My free AI Survival USB guide walks you through it: the free Ollama program plus an open AI model, copied to the drive. Repo: [github.com/wiredwatchman/AI-Survival-USB](https://github.com/wiredwatchman/AI-Survival-USB) | **Works today.** Free guide on GitHub since October. |
| **2. The library** | Kiwix, a free reader that opens Wikipedia with no internet. In 2022, Kiwix listed English Wikipedia at about 91 GB with pictures, 46 GB without, and 12 GB for the "mini" summaries. Files grow, so check the size before you buy a drive. | Free and ready to download. |
| **3. The maps** | An offline map app on your phone (Organic Maps is free) with your county and the routes to family already downloaded. Print a paper road map too. Batteries die; paper just gets wrinkly. | Free. Download at home, on Wi-Fi. |
| **4. The paper pack** | Printed official guides for power outages and safe water, plus your family's phone numbers. See [the paper pack](#the-paper-pack-print-these-theyre-free) below. | Print it tonight. |

## What you need

| Item | For the AI only | AI + full Wikipedia |
|---|---|---|
| Computer | Windows PC, 8 GB RAM minimum, 16 GB better (Mac and Linux notes are in the AI Survival USB repo) | Same |
| USB drive | 16 GB or larger (32 GB suggested), USB 3.0 if you can | 128 GB or larger |
| Internet | Only for setup, about 5 GB of downloads | Plus the Wikipedia file |
| Time | About an hour, mostly waiting on downloads | Longer; let it run overnight |
| Storage | A metal ammo can with a tight lid | Same |

## Build checklist

- [ ] 1. Watch the original build video: [Free Survival USB: Build Your Own Offline AI](https://www.youtube.com/watch?v=hiqTf9G573w&utm_source=claude_duet&utm_campaign=free_guide_grid_down_starter&utm_medium=github).
- [ ] 2. Follow the README in the [AI Survival USB repo](https://github.com/wiredwatchman/AI-Survival-USB), one step at a time. Don't skip the test.
- [ ] 3. **Turn Wi-Fi off and test it.** If it only works online, it isn't a survival USB yet.
- [ ] 4. Add Kiwix and the Wikipedia file that fits your drive.
- [ ] 5. Download offline maps for your area on every family phone.
- [ ] 6. Print the paper pack below and put it in the can with the stick.
- [ ] 7. Label the drive and write the start steps on a card. Future you, at night, with a flashlight in your teeth, will say thank you.
- [ ] 8. Test it every few months. I do mine when I change the smoke detector batteries.

## The one rule: look it up, then check it twice

> An AI answers from memory, and it can sound dead sure and still be wrong. On a normal day that's annoying. When the question is a medicine dose, how to treat your water, or whether that plant is safe to eat, wrong can hurt somebody. So for anything about health, water or electricity, use the printed official guide and check more than one source. The AI is a helper for finding things, not the final word. In a real emergency, call 911 if you can.

## The paper pack (print these, they're free)

| Print this | Why |
|---|---|
| [Ready.gov power outage info sheet (PDF)](https://www.ready.gov/sites/default/files/2024-08/ready.gov_power-outage_info-sheet.pdf) | What to do before, during and after an outage, including food and generator safety. |
| [CDC: How to Make Water Safe in an Emergency](https://www.cdc.gov/water-emergency/about/) | Boiling, disinfecting and storing water, straight from the source. Print it; don't ask the AI. |
| Your own family card | Phone numbers, meeting place, and a list of each person's medicines and allergies. Your phone's contact list won't help when the phone's dead. |
| Survival field manuals | U.S. Army survival manuals are government works and free to print. Hesperian Health Guides offers free health books to download; follow their sharing terms. |

## Coming next: the Grid Down AI upgrade

**This part is a build plan, not a finished product.** I'm building it now, and when it runs with the internet unplugged, I'll film it and post the guide free, same as the first one. Here's the plan:

- **The brain:** a smaller, newer open model (Qwen 3.5, the 2B or 4B size) so it fits on more machines.
- **The engine:** the free llama.cpp program run from the stick, with a chat page in your browser and nothing installed.
- **The library:** Kiwix plus my own survival library: water, medical, food, shelter, power and radio.
- **The rule:** the AI looks up the page in the library first, quotes it, and tells you which guide it came from.
- **The power:** a Raspberry Pi 5 with a small solar panel and battery. Kiwix can turn a Pi into its own offline Wi-Fi network so family phones can connect.

## Straight answers

| Question | Answer |
|---|---|
| **Is an ammo can an EMP shield?** | No. It's a good, dry, sturdy box with some shielding. I won't tell you it's more than that. |
| **Does it need the internet?** | Only to set it up. After that, test it with Wi-Fi off. |
| **Will it run on any computer?** | No. Today's build wants at least 8 GB of RAM, and the main guide is for Windows. Test yours before you need it. |
| **Can it charge my phone?** | No. I asked. |

## Keep learning with me

Watch the new video, [the Grid Down AI build plan](https://www.youtube.com/watch?v=pGWod21MXn8&utm_source=claude_duet&utm_campaign=free_guide_grid_down_starter&utm_medium=github), and [subscribe on YouTube](https://www.youtube.com/@TheWiredWatchman?utm_source=claude_duet&utm_campaign=free_guide_grid_down_starter) so you catch the unplugged test. More free tools and factory-floor stories at [thewiredwatchman.com](https://thewiredwatchman.com/?utm_source=claude_duet&utm_campaign=free_guide_grid_down_starter).

*I'm Joseph, The Wired Watchman. Stay curious, and stay ready.*

---

Free to print and share with your family. General information only; not medical, electrical or legal advice. In an emergency, call 911. Version 1, Dec 29, 2026.
