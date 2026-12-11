# SPEC — Vintro Designs · "From one line to a world"

GOAL:    a GCC business owner watching on a phone feels "this studio can take my idea all the way", and remembers the VD mark and «نصمم المستقبل بذكاء».
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, 9:16 (TikTok / Reels / Shorts safe band 288–1248 px down, 120–888 px across).
TIME:    30.5 s x 30 = 915 frames. No music bed yet (no source signed in): picture carries it; SFX only.
LOOK:    three grounds, one per act, all from the brand kit:
         · pearl sky  #F5F2FA → #E6DAF8 → #C9AEF2 (vertical), grain 3%  (idea)
         · brand gradient 160° #C9AEF2 → #8A5BCD 45% → #2C0C61 with 108° blade lines at 9% lavender (UI)
         · photoreal night worlds: Blender Cycles renders from the brand kit, re-rendered natively at 1260x2240 (worlds)
         · ink #0B0812 with a #4B2391 radial from the bottom at 55% (claim / end)
         ink: #0B0812 on pearl, #FFFFFF on everything else. Accent lavender #B48DEB only on «بذكاء», «intelligently.», the CTA.
         Arabic display Alexandria 200/300/700, Arabic text Readex Pro 300/500, Latin display Unbounded 300/600, Latin text Geist 400/500.
         Arabic headlines 96–150 px, never letter-spaced; Latin 28–44 px. Min readable 28 px.
         Glass only in the UI act: rgba(255,255,255,.16) fill, 28 px backdrop blur, 1.5 px rgba(255,255,255,.5) edge, radius 44, shadow 0 30 80 rgba(20,5,50,.35).
OBJECTS: the real VD symbol and wordmark PNGs (never redrawn); construction lines that follow its real geometry (V outer edge, V thin stroke, D bowl ellipse, D stem, cap line, baseline);
         a glass notification from «فينترو للتصميم»; a slider الإبداع ↔ الذكاء; a pill with a rolling word; six rendered worlds: reception, billboard, phone app, packaging, merch, storefront.
MOTION:  arrivals expo.out / power4.out; camera and floods power2.inOut; zoom-through and exits power3.in.
         Titles: per-word blur 6→0 px in 0.13 s, 0.067 s apart, no translate; dead still once landed.
         World push: scale 1.00 → 1.07 over its 1.9 s, power1.inOut. Exits 40–50% shorter than entrances.
SHOTS:   000–108  idea   · «كل هوية عظيمة» on frame 0; construction lines draw (0.7 s each, 0.12 s stagger); «تبدأ بخط واحد» blurs in at 0.9 s; the mark fills top→bottom at 1.4 s; lines exit 2.3 s; mark carried to the icon slot (0.8 s power3.inOut).
         108–330  ui     · gradient floods from the mark (iris); glass card grows out of the icon; notification reads «لديك فكرة؟ لنصنع منها هوية.»; card morphs into a slider, knob runs from الإبداع to the centre (pop); «حيث يلتقي الإبداع بالذكاء» + EN; card morphs into a pill: «نبتكر» + rolling word الحملات → المنتجات الرقمية → الهويات; zoom through the icon tile.
         330–672  worlds · the tile's mark becomes the reception wall's backlit mark. Six worlds x 1.9 s; transitions whip-V, zoom-through, iris, whip-H, dip cut. Title «هوية واحدة / في كل مكان» builds one word per cut and holds still; «One identity. Everywhere.» on the storefront.
         672–780  claim  · push into the storefront's mark, colour flood to ink; «نصمم المستقبل بذكاء» per word, «Designing the future, intelligently.»
         780–915  end    · the mark carried up from the glow (riser → impact), wordmark wipes in, «أبعد من التصميم · Beyond design.», CTA «ابدأ مشروعك معنا», hold 2.5 s.
BANNED:  dark void with small floating things; glow/particles/lens flares; glass outside the UI act; everything centred AND fading up; titles that drift; docked corner logo; three cards in a row; letter-spaced Arabic; per-letter Arabic animation; personal names anywhere; invented URLs/handles; typing into a prompt box as the opener.
QA:      f0 (thumbnail readable), 1.6 s (construction + mark), 4.5 s (card), 7.4 s (slider + line), 10.2 s (pill), 11.4 s (match into reception), each world mid-hold, 23.6 s (claim), 29.5 s (end card); every seam ±0.2 s; phone-width legibility.
