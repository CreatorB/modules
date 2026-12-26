---
title: Device Care and Troubleshooting
grade: 8
semester: 3
number: 1
status: deepening
strand: Devices and Systems
prerequisite: 'This book, Grade 8: Hardware.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Apply an orderly problem diagnosis method.
2. Handle common problems: won't power on, black screen, slow, no internet, printer.
3. Use built-in Windows tools: Task Manager, ipconfig, ping.
4. Do routine maintenance and back up before repairs.
5. Treat electronic waste responsibly.

::: note In the workplace
IT support technician is an entry point into IT careers with many vacancies. At home and at the pesantren too, someone who can fix computer problems is a great help.
:::

## 1. The Diagnosis Method

::: steps
- Identify the symptom<br><span class="small">what exactly?</span>
- What changed?<br><span class="small">before it broke</span>
- Hypotheses<br><span class="small">simplest first</span>
- Test one at a time
- Record and prevent
:::

::: small
Start with the **simplest and cheapest** causes: cables, buttons, plugs, settings. Many "faults" turn out to be a loose cable.
:::

## 2. Common Problems

::: table 24% -
| Symptom | Check in order |
|---|---|
| PC won't power on | Socket and power cable → PSU switch at the back → power button → indicator lights |
| On but the screen is black | Is the monitor on? → video cable → the monitor's input choice (HDMI/VGA) → RAM seated properly (by the teacher) |
| Very slow | Task Manager (Ctrl+Shift+Esc): CPU/memory/disk at 100%? → startup apps → disk full → updates running |
| No internet | Cable/Wi-Fi → `ipconfig` (is there an IP address?) → `ping 8.8.8.8` (route out) → `ping google.com` (DNS) |
| Printer won't print | Power and paper → correct default printer → stuck print queue (clear it) → driver |
:::

## 3. Routine Maintenance

- Clean dust and keep ventilation clear. Excess heat shortens a device's life.
- Install system updates and run Windows Security.
- Free up disk space: delete temporary files, move archives.
- **Back up before repairing anything.** Reinstall the system only after the data is safe, with the owner's permission.

## 4. Electronic Waste

Batteries, phones, and circuit boards contain hazardous materials. Do not throw them in ordinary bins or burn them. Repair when possible, donate if still usable, and hand over to e-waste collectors when completely broken.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Follow the diagnosis method and record every step already tried before asking.
:::
+++
::: note AI way
Example prompt:<br>*"My Windows laptop is slow. Task Manager shows Disk 100%. Here is what I have tried: \[list\]. What is the next safe check?"*
:::
:::

**Check before using an AI answer:**

1. Do not run commands you do not understand.
2. Do not open the casing or change the BIOS without the teacher.
3. Back up before any big step.

## Adab: Causing No Corruption

::: adab Causing No Corruption
::: verse Qur'an, Ar-Rum: 41
ظَهَرَ الْفَسَادُ فِي الْبَرِّ وَالْبَحْرِ بِمَا كَسَبَتْ أَيْدِي النَّاسِ لِيُذِيقَهُم بَعْضَ الَّذِي عَمِلُوا لَعَلَّهُمْ يَرْجِعُونَ
+++
Corruption has appeared on land and sea because of what people's hands have earned, so He may let them taste part of what they have done, that perhaps they will return.
:::

Caring for devices so they last, repairing rather than discarding, and not dumping e-waste carelessly are part of avoiding corruption on earth. Lab equipment is also a trust to be guarded.
:::

## Summary

- Diagnosis: symptom → what changed → simple hypotheses first → test one at a time → record.
- Built-in tools: Task Manager, ipconfig, ping.
- Back up before repairing.
- Maintenance: dust, updates, disk space.
- E-waste goes to collectors, not ordinary bins.

## Self-Study Exercises

1. ping 8.8.8.8 works, ping google.com fails. The likely problem?
2. The shortcut to open Task Manager?
3. The required step before reinstalling the system?
4. The monitor is on but shows "No Signal". What do you check?

::: answers
**Self-study answer key** (check after you finish): **1.** DNS · **2.** Ctrl+Shift+Esc · **3.** Back up the data and get the owner's permission. · **4.** The video cable and the monitor's input choice.
:::
