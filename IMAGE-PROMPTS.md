# Propelxai: Image Generation Prompts

Prompts for the Propelxai homepage imagery, written for Midjourney, GPT-image and Ideogram-style tools. Each slot lists the exact filename, aspect ratio, target size, where the image is used, a prompt you can paste as-is, and a negative prompt.

## Keeping a consistent look

All 13 images should look like one shoot. Before you start:

- **Colour grade:** bright, clean, slightly lifted shadows. Saturated sky blue (close to #4A90E2–#6FB1F5), fresh spring greens, soft warm highlights. Lime (#C8F031) only as a small glowing accent, never a colour cast. No teal-orange grading and no heavy HDR.
- **Light:** soft natural daylight, either late morning or early golden hour, with the sun high-left or side-left in every shot. Shadows fall the same way throughout.
- **Lens and camera feel:** medium-format editorial photography, 35mm for wide scenes, 50–85mm for portraits and details, gentle shallow depth of field, fine film grain (Kodak Portra / Fuji Pro 400 feel).
- **Mood:** dreamy, cinematic, slightly surreal, calm and premium. Lots of breathing room and negative space.
- **People:** Indian / South Asian where it fits, styled in a natural, modern, everyday way. No stereotypes, no costume props, no posed stock-photo smiles.
- **Never in frame:** text, letters, numbers, logos, UI copy, watermarks, signatures.
- **Tool tips:** in Midjourney, add `--style raw --v 7` (or the current version) and the `--ar` shown for each slot. Once you have a hero you like, pass it as a style reference (`--sref <hero-url>`) for all the others. In GPT-image and Ideogram, state the aspect ratio in the request and attach the hero as a reference image for style.

## File delivery

- Put every file in the site's **`/images/`** folder.
- Export everything as **`.jpg`** (quality 80–85, sRGB, progressive) **except `footer-hills.png`**, which is a PNG so it can keep its transparency.
- Generate at or above the target size, then crop or downscale to the exact pixels listed. Don't upscale a small render by more than 2x.

---

## 1. `hero-hills.jpg`

- **Aspect ratio:** 16:9
- **Target size:** 2400 x 1350 px
- **Used in:** full-bleed homepage hero background, behind the main headline and CTA.

**Prompt**

> A vast, luminous bright-blue sky filled with soft, sculpted cumulus clouds, taking up the top two-thirds of the frame, with a large calm area of open sky in the upper-left. Below, smooth rolling green grassy hills with gentle curves and a few tiny scattered wildflowers fill the bottom third, lit by soft late-morning sun from the left. Along the bottom edge the hills dissolve into soft white mist and low fog that fades almost to pure off-white (#F3F3EE), so the image blends into a light web page. Dreamy, cinematic, slightly surreal editorial landscape photography, medium format, fine film grain, clean and premium.
> `--ar 16:9`

**Negative prompt:** text, logos, watermark, people, animals, buildings, roads, power lines, trees blocking the sky, dark or stormy clouds, sunset orange, harsh shadows, oversaturated HDR, vignette, lens flare.

---

## 2. `about-portrait.jpg`

- **Aspect ratio:** 4:5
- **Target size:** 1200 x 1500 px
- **Used in:** About / "Who we are" section, next to the founder-led story.

**Prompt**

> A surreal editorial side-profile portrait of a young South Asian person, shown from the shoulders up, wearing a light off-white linen jacket, set against a clear, vivid blue sky. Bright orange and yellow marigolds, small white daisies and delicate wildflowers grow organically over part of the head and shoulders, as if the person is blooming, with leaves and petals woven into the hair and collar. Soft natural daylight from the left, gentle shallow depth of field and a calm, thoughtful expression make it a quiet metaphor for organic growth. Cinematic, dreamy and slightly surreal, in the style of a fine-art fashion magazine cover, medium format, fine film grain.
> `--ar 4:5`

**Negative prompt:** text, logos, watermark, face fully covered, creepy or horror, insects, decay, wilted flowers, heavy makeup, traditional costume, jewellery overload, studio backdrop, cluttered background, distorted anatomy, extra fingers.

---

## 3. `service-seo.jpg`

- **Aspect ratio:** 16:10
- **Target size:** 1600 x 1000 px
- **Used in:** Services grid: **SEO** (Google Search and Google Maps visibility).

**Prompt**

> A single oversized, softly glowing map-location pin made of smooth matte white material with a subtle lime-green (#C8F031) inner glow, standing upright on the crest of a rolling green hill at early golden hour. The pin casts a long soft shadow across the grass, and gentle hills and a pale-blue sky with wispy clouds stretch out behind it. It should feel like a landmark that can be seen from far away. Dreamy, cinematic, slightly surreal editorial photography, 35mm, shallow depth of field, clean premium mood.
> `--ar 16:10`

**Negative prompt:** text, logos, Google branding, map UI, watermark, multiple pins, red pin, cartoon, 3D render look, plastic toy, cityscape, people, harsh sunset orange.

*Alternative concept (same negatives):* a lone white lighthouse on a green hill, its soft beam sweeping over misty valleys at blue hour, with a faint lime tint in the beam.

---

## 4. `service-aeo.jpg`

- **Aspect ratio:** 16:10
- **Target size:** 1600 x 1000 px
- **Used in:** Services grid: **AEO** (answer engine optimisation and visibility in AI search answers).

**Prompt**

> A tall, smooth, translucent monolith of frosted glass, softly lit from inside, standing in the middle of a lush wildflower meadow of white, yellow and violet blooms under a vivid blue sky. Faint threads of light and floating particles drift from the meadow into the monolith and come out as one calm, clear beam of lime-tinted (#C8F031) light, suggesting an AI forming an answer. Soft late-morning daylight, gentle haze, quiet and awe-inspiring rather than sci-fi. Cinematic, dreamy, slightly surreal editorial photography, 35mm, fine film grain.
> `--ar 16:10`

**Negative prompt:** text, symbols, logos, watermark, robots, humanoid AI, faces, holographic UI, neon cyberpunk, dark night scene, spaceship, alien, cartoon, glitch effects.

---

## 5. `service-automation.jpg`

- **Aspect ratio:** 16:10
- **Target size:** 1600 x 1000 px
- **Used in:** Services grid: **AI automation** (WhatsApp lead follow-ups and workflow automation).

**Prompt**

> A close-up of a South Asian person's hand, with clean natural nails and a light shirt cuff, gently touching a floating translucent interface made of glowing circuit-like light paths. Soft green and lime (#C8F031) lines of light branch and flow outward from the fingertip like messages being routed automatically, forming small connected nodes. The background is a softly blurred bright outdoor scene with a blue sky and green hills, and daylight comes from the left. Calm, premium, slightly surreal editorial photography, 85mm, shallow depth of field.
> `--ar 16:10`

**Negative prompt:** text, chat bubbles with words, WhatsApp logo, app icons, logos, watermark, dark sci-fi lab, matrix code, blue cyberpunk neon, extra fingers, distorted hand, robotic hand.

---

## 6. `service-web.jpg`

- **Aspect ratio:** 16:10
- **Target size:** 1600 x 1000 px
- **Used in:** Services grid: **Website development**.

**Prompt**

> A sleek, thin silver laptop sitting open on a simple light-oak wooden desk placed outdoors on a grassy hilltop, with rolling green hills and a vivid blue sky full of soft clouds behind it. The screen glows with an abstract, modern website layout: off-white panels, near-black blocks and a single lime-green (#C8F031) accent shape. It has clear structure but no readable text. A small ceramic cup and a sprig of wildflowers sit beside it, in soft late-morning light from the left. Dreamy, cinematic, slightly surreal editorial still life, 50mm, shallow depth of field.
> `--ar 16:10`

**Negative prompt:** readable text, letters, numbers, Apple logo, brand logos, watermark, people, cluttered desk, cables, dark office, reflections hiding the screen, fisheye distortion.

---

## 7. `service-software.jpg`

- **Aspect ratio:** 16:10
- **Target size:** 1600 x 1000 px
- **Used in:** Services grid: **Software development** (custom software, CRMs, internal tools).

**Prompt**

> An extreme macro close-up of a dark matte-black circuit board with fine gold traces and tiny components. A single bright lime-green (#C8F031) streak of light flows along one trace like data in motion. Very shallow depth of field, with the foreground and background melting into soft bokeh and only a thin slice of the board in sharp focus. The side lighting is soft and cool with subtle reflections, giving a precise, premium and calm feel. Cinematic macro photography, 100mm macro lens, fine grain.
> `--ar 16:10`

**Negative prompt:** text, chip labels, part numbers, logos, watermark, dust, burn marks, rainbow RGB lighting, blue cyberpunk glow, cluttered composition, hands, cartoon.

---

## 8. `framework-clinic.jpg`

- **Aspect ratio:** 16:9 (target 1800 x 1000, which is roughly 16:9; crop slightly to fit)
- **Target size:** 1800 x 1000 px
- **Used in:** Growth framework / industries section: **Clinics and healthcare**.

**Prompt**

> A bright, modern, minimal clinic reception in an Indian tier-2 city, with a light wood and white counter, soft sage-green accents, a potted plant and large windows letting in soft natural daylight. In the foreground on the counter lies a smartphone whose screen shows a simple abstract map with a single glowing location pin and no readable text. A receptionist and a waiting patient, both South Asian, are softly out of focus in the background. The mood is calm, clean, trustworthy and quietly premium. Editorial interior photography, 35mm, shallow depth of field, gentle film grain.
> `--ar 16:9`

**Negative prompt:** readable text, signage, logos, brand names, watermark, hospital ward, medical gore, syringes, cluttered posters, fluorescent green cast, crowded waiting room, distorted faces.

---

## 9. `framework-showroom.jpg`

- **Aspect ratio:** 16:9
- **Target size:** 1800 x 1000 px
- **Used in:** Growth framework / industries section: **Home and furniture retail showrooms**.

**Prompt**

> The glass-front storefront of a stylish home and furniture showroom in a Maharashtra town at dusk, glowing with warm interior light. A soft sofa, wooden dining table, pendant lamps and plants are visible through the large windows. The street in front is clean and calm with a few soft reflections on the pavement, and a deep blue evening sky shows a hint of fading light. A South Asian family is about to step inside, seen from behind and slightly blurred. The mood is welcoming, aspirational and local without being cliché. Cinematic editorial photography, 35mm, gentle film grain.
> `--ar 16:9`

**Negative prompt:** readable text, shop signs, logos, brand names, watermark, neon signs, traffic jam, clutter, rain, night darkness, harsh flash, mall interior, distorted people.

---

## 10. `framework-coaching.jpg`

- **Aspect ratio:** 16:9
- **Target size:** 1800 x 1000 px
- **Used in:** Growth framework / industries section: **Coaching institutes and education**.

**Prompt**

> A clean, airy coaching-institute classroom filled with soft morning daylight through large windows, with a few green plants on the sill. Several South Asian students in their late teens, dressed in casual everyday clothes, study with focus at simple wooden desks, writing in notebooks and quietly helping each other. The whiteboard at the front is out of focus and blank. The mood is hopeful, focused and calm, with warm natural light and a view of trees and blue sky outside. Editorial documentary photography, 35mm, shallow depth of field, gentle film grain.
> `--ar 16:9`

**Negative prompt:** readable text, writing on the board, logos, posters, watermark, school uniforms, stressed or crying students, crowded cramped room, fluorescent lighting, posed stock smiles, distorted faces or hands.

---

## 11. `cta-landscape.jpg`

- **Aspect ratio:** 16:9
- **Target size:** 2400 x 1350 px
- **Used in:** Final call-to-action band ("Let's grow your business" section) as a full-bleed background.

**Prompt**

> A cinematic wide shot of a single vintage cream-coloured CRT television set sitting on a grassy hilltop among wildflowers, placed in the lower-right third of the frame. Its rounded screen glows a soft, pure white with no image or text. Behind it, a vivid blue sky with large soft cumulus clouds stretches across the frame, leaving a wide, calm open area in the upper-left. Soft late-morning sunlight comes from the left, and the grass and flowers sway gently, giving a quiet, dreamlike and slightly surreal mood. Medium-format editorial photography, 35mm, fine film grain, an original composition.
> `--ar 16:9`

**Negative prompt:** text on screen, static noise, logos, brand names, watermark, cables, people, multiple TVs, broken or rusty TV, dark sky, sunset, cluttered foreground, fisheye.

---

## 12. `founder-card-bg.jpg`

- **Aspect ratio:** 4:3
- **Target size:** 1600 x 1200 px
- **Used in:** Soft background behind the founder quote card. The image sits behind UI, so it needs to stay quiet.

**Prompt**

> A soft, low-angle view looking up through tall swaying green grass and scattered wildflowers (white daisies, small yellow blooms and a few marigolds) toward a bright, clear blue sky with faint wispy clouds. The foreground grass is gently blurred, and the middle of the frame is calm and open, leaving clean space for an overlaid quote card. The daylight is airy and backlit from the upper-left with soft glowing grass tips. Dreamy, minimal, slightly surreal editorial photography, 50mm, very shallow depth of field, fine film grain.
> `--ar 4:3`

**Negative prompt:** text, logos, watermark, people, animals, insects close-up, busy high-contrast detail, dark areas, harsh sun flare, buildings.

---

## 13. `footer-hills.png`

- **Aspect ratio:** 5:1
- **Target size:** 2400 x 480 px
- **Used in:** Decorative strip at the very bottom of the site footer, sitting on the near-black (#111111) footer.
- **Format:** PNG with a **transparent background** if your tool supports it. Otherwise render it on solid #111111 and remove the background afterwards, or keep it on #111111 to match the footer.

**Prompt**

> A wide panoramic strip of smooth, stylised rolling hills and flowing grass waves in bright lime green (#C8F031), seen from a low angle, filling only the bottom half of the frame with layered, overlapping curves. Strong soft side-light from the left gives each hill a subtle highlight and shading gradient from vivid lime to a deeper green on the shadow side, with a fine combed-grass texture on the crests. The top half is completely empty: transparent background (or solid #111111). The style is minimal, graphic and premium, halfway between photography and a clean 3D illustration.
> `--ar 5:1`

**Negative prompt:** text, logos, watermark, sky, clouds, sun, trees, buildings, people, gradients in the empty area, noise or texture in the background, dull olive green, yellow cast, cartoon outlines.

---

## Founder photo

The existing founder photo, **`ravish-khan.jpg` (800 x 800 px)**, is reused as-is in `/images/`. Don't AI-generate or alter the founder's face.

If you want a refreshed version that matches the new look:

- **Shoot:** outdoors in bright late-morning daylight with the sun to the side-left (matching the rest of the set). Frame head and shoulders against an open blue sky, from a slightly low angle so the sky fills the background, or with soft green hills far behind.
- **Wardrobe:** light, plain clothing such as an off-white, light-grey or pale-blue shirt or a light linen jacket. No logos or busy patterns.
- **Camera:** 50–85mm lens at f/2–f/2.8, natural expression, eyes to camera or slightly off-camera.
- **Edit:** crop square at 800 x 800 (also keep a 1600 x 1600 master). Lift the shadows slightly, keep skin tones natural and true, push the sky toward the same vivid blue as the hero, add light film grain, and don't over-smooth the skin. Export as sRGB `.jpg` at quality 85 and save it over `/images/ravish-khan.jpg`.
