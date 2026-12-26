---
title: 'Accessibility: Technology for Everyone'
grade: 9
semester: 3
number: 3
status: deepening
strand: Design and Communication
prerequisite: 'This book, Grade 9: HTML and CSS.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Know the range of user needs: blind, low vision, colour blind, deaf, motor.
2. Apply the principles of accessible documents and websites.
3. Write good image alternative text.
4. Calculate and check colour contrast ratios.
5. Audit and fix a document or web page.

::: note In the workplace
Many countries and organisations require accessible websites and documents. Designers and developers who understand accessibility make products more people can use.
:::

## 1. Who Is Helped?

::: table 18% 36% -
| Need | Difficulty | Solution |
|---|---|---|
| Blind | Cannot see the screen, uses a screen reader | Alternative text, ordered headings, descriptive links |
| Low vision | Small text and low contrast are hard to read | Large enough text, high contrast, zoomable |
| Colour blind | Hard to tell red from green | Do not rely on colour alone; add icons/text |
| Deaf | Cannot hear video audio | Subtitles and transcripts |
| Motor | Difficulty using a mouse | Every function works with the keyboard |
:::

## 2. Accessible Writer Documents

- Use **Styles** Heading 1, 2, 3 in order, not just big bold text.
- Give images alternative text: right-click the image → Properties → Options → Alternative (Text only).
- Use Tools → Check Accessibility (recent LibreOffice versions) to find problems.
- Tables have header rows. Links say clearly where they go ("Registration Form", not "click here").

## 3. Accessible Web

```
<html lang="en">
<img src="mosque.jpg" alt="Santri praying in congregation in the pesantren mosque">
<label for="name">Name</label> <input id="name">
<button>Send</button>   <!-- not a <div> given a click handler -->
```

## 4. Good Alternative Text

Describe the image's **content and purpose** briefly. ✘ "image1.jpg" ✘ "photo" ✔ "Chart of memorisation recitals rising from 3 to 5 pages per week". Decorative images can have an empty alt.

## 5. Contrast Ratio

The international web accessibility standard (WCAG) recommends a contrast ratio of at least **4.5 : 1** for normal text. Formula: (L lighter + 0.05) ÷ (L darker + 0.05), where L is the colour's relative luminance (0 = black, 1 = white).

```
def lum(hexcolour):
    r, g, b = (int(hexcolour[i:i+2], 16) / 255 for i in (1, 3, 5))
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def contrast(a, b):
    l1, l2 = sorted([lum(a), lum(b)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)

print(round(contrast("#777777", "#FFFFFF"), 2))   # 4.48 → just below 4.5
```

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Audit your own document with the checklist and try navigating with the keyboard only.
:::
+++
::: note AI way
Example prompt:<br>*"Write a short alternative text (at most 15 words) for the image I describe: \[description of the image\]."*
:::
:::

**Check before using an AI answer:**

1. Make sure the alt matches the image's actual content.
2. Test with a screen reader if available (e.g. NVDA).
3. Check contrast by calculation.

## Adab: Not Neglecting People with Special Needs

::: adab Not Neglecting People with Special Needs
::: verse Qur'an, 'Abasa: 1–4
عَبَسَ وَتَوَلَّىٰ ﴿١﴾ أَن جَاءَهُ الْأَعْمَىٰ ﴿٢﴾ وَمَا يُدْرِيكَ لَعَلَّهُ يَزَّكَّىٰ ﴿٣﴾ أَوْ يَذَّكَّرُ فَتَنفَعَهُ الذِّكْرَىٰ
+++
He frowned and turned away because the blind man came to him. And what would make you know? Perhaps he might be purified, or be reminded and the reminder would benefit him.
:::

These verses were revealed concerning the blind Companion Abdullah ibn Umm Maktum, who came wanting to learn. Allah admonished so that someone wanting to learn would not be neglected because of a limitation. Making technology everyone can use is a form of this care.
:::

## Summary

- Varied needs: blind, low vision, colour blind, deaf, motor.
- Writer: heading Styles, alt text, Check Accessibility, clear links.
- Web: lang, alt, label, real buttons, keyboard navigation.
- Alt text describes the image's content and purpose.
- Text contrast at least 4.5 : 1.

## Self-Study Exercises

1. Good alt text for a photo of a calligraphy contest?
2. Why must information not be distinguished by colour alone?
3. The minimum contrast ratio for normal text?
4. The correct HTML element for a button?

::: answers
**Self-study answer key** (check after you finish): **1.** E.g. "Santri writing calligraphy at the pesantren's Maulid contest" · **2.** Colour-blind people cannot tell it apart. · **3.** 4.5 : 1 · **4.** `<button>`
:::
