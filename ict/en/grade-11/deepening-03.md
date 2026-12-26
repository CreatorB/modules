---
title: A Qibla Direction and Zuhr Time Program
grade: 11
semester: 3
number: 3
status: deepening
strand: Programming
prerequisite: 'This book, Grade 11: Advanced Python (functions and the math module).'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Understand latitude and longitude coordinates.
2. Calculate the qibla direction with a spherical trigonometry formula.
3. Understand estimating Zuhr time from longitude, time zone, and the equation of time.
4. Write a program and compare it with official data.
5. Recognise the limits of a learning program compared with official determinations by astronomy (falak) experts.

::: note In the workplace
Prayer-time and qibla apps are used by millions of Muslims. Behind them are mathematics, astronomy, and programming that must be accurate. A real example of programming that serves worship.
:::

## 1. Coordinates

Latitude (φ): degrees north (+) or south (−) of the equator. Longitude (λ): degrees east (+) or west (−) of Greenwich. The Ka'bah is at about **21.4225° N, 39.8262° E**.

## 2. The Qibla Direction Formula

```
q = atan2( sin(Δλ),  cos φ · tan φk − sin φ · cos Δλ )
Δλ = λk − λ      (φk, λk = the Ka'bah's coordinates)
The result in degrees, measured clockwise from NORTH (0–360°)
```

```
import math
KAABA = (21.4225, 39.8262)
def qibla(lat, lon):
    p1, l1 = math.radians(lat), math.radians(lon)
    p2, l2 = map(math.radians, KAABA)
    dl = l2 - l1
    q = math.atan2(math.sin(dl), math.cos(p1)*math.tan(p2) - math.sin(p1)*math.cos(dl))
    return math.degrees(q) % 360

print(round(qibla(-6.2088, 106.8456), 2))   # Jakarta
```

::: small
For Jakarta the result is about **295.15°**, slightly north of due west. This direction follows a great circle (the shortest path on the earth's surface), not a straight line on a flat map.
:::

## 3. Estimating Zuhr Time

```
Zuhr ≈ 12:00 + (zone × 15 − longitude) × 4 minutes − equation of time + ihtiyat
zone: WIB = 7, WITA = 8, WIT = 9 · the equation of time changes every day
ihtiyat (precautionary margin), e.g. +2 minutes
```

The other prayer times (Asr, Maghrib, Isha, Fajr) need longer sun-altitude formulas. That can be a follow-up project.

## 4. Checking the Results

- Compare your schedule with the official Ministry of Religious Affairs schedule for the same city.
- The qibla direction can be checked at **Rashdul Qiblah**: twice a year (around 27–28 May and 15–16 July) the sun is directly above the Ka'bah. Where the sun is still visible at that moment, the qibla is the direction from the tip of an upright object's shadow towards the object (facing the sun).
- Compasses are affected by nearby iron and electricity, so calibrate them and keep them away from metal.

::: warning Limits of this program
This program is for learning. The qibla of a mosque and official schedules are determined by falak experts and the Ministry of Religious Affairs. If your result differs greatly, follow the official one and ask an ustadz.
:::

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Calculate one city's qibla with a scientific calculator following the formula, then compare with the program.
:::
+++
::: note AI way
Example prompt:<br>*"Explain step by step the atan2 qibla direction formula for senior high students, including why the result needs mod 360."*
:::
:::

**Check before using an AI answer:**

1. Match the program's results with official sources.
2. Check the units: radians inside trigonometric functions.
3. Do not use this program to determine a mosque's qibla.

## Adab: Praying on Time and Facing the Qibla

::: adab Praying on Time and Facing the Qibla
::: verse Qur'an, An-Nisa': 103
إِنَّ الصَّلَاةَ كَانَتْ عَلَى الْمُؤْمِنِينَ كِتَابًا مَّوْقُوتًا
+++
Indeed, prayer has been decreed upon the believers at specified times.
:::

::: verse Qur'an, Al-Baqarah: 144
فَوَلِّ وَجْهَكَ شَطْرَ الْمَسْجِدِ الْحَرَامِ ۚ وَحَيْثُ مَا كُنتُمْ فَوَلُّوا وُجُوهَكُمْ شَطْرَهُ
+++
So turn your face towards al-Masjid al-Haram. And wherever you are, turn your faces towards it.
:::

The sciences of reckoning and astronomy developed in the Islamic world partly to serve worship: determining prayer times and the qibla. Using knowledge and technology to perfect worship is a noble deed, together with referring to the experts.
:::

## Summary

- Latitude (+ north), longitude (+ east). The Ka'bah ± 21.42° N, 39.83° E.
- Qibla = atan2(sin Δλ, cos φ tan φk − sin φ cos Δλ), clockwise from north.
- Zuhr ≈ 12:00 + (zone×15 − longitude)×4 minutes − equation of time + ihtiyat.
- Check against the Ministry schedule and Rashdul Qiblah.
- Official determination by falak experts and the Ministry.

## Self-Study Exercises

1. The angle unit used by Python's math.sin?
2. Why is the atan2 result taken mod 360?
3. The WITA time zone value in the Zuhr formula?
4. When does Rashdul Qiblah occur?

::: answers
**Self-study answer key** (check after you finish): **1.** Radians · **2.** So the result lies in 0–360° (not negative). · **3.** 8 · **4.** Around 27–28 May and 15–16 July.
:::
