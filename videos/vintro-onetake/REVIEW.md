# REVIEW — Vintro Designs · "From one line to a world" (v1)

Output: renders/vintro-designs-onetake-9x16.mp4 — 1080x1920, 30 fps, 31.5 s, H.264 + AAC.

## Creative calls
- Built storyline A (STORYLINES.md); B ("the brief that answers itself") and C (type on the beat) are written, not built.
- The six worlds are the brand kit's own Blender scenes re-rendered natively in 9:16 (1260x2240, Cycles 112 spp, OpenCV denoise); facade and merch cameras were reframed after a first pass.
- The logo, wordmark and fonts (Alexandria, Readex Pro, Unbounded, Geist) are the brand's own files. No personal names, no invented URL or handle.
- The glass UI (notification, slider, pill) is styled after the reference video; it is a brand metaphor, not a real product screen.

## Measured
- `hyperframes check`: 0 errors. Warnings kept on purpose:
  - `line_unread` on "المنتجات الرقمية" (0.3 s): a slot-machine roll that lands on "الهويات".
  - `timeline_track_too_dense` (6 worlds in one scene, kept together for the transitions).
- Safe zones (TikTok / Reels / Shorts): clean after narrowing the text boxes to 192–888 px.
- Audio: integrated loudness −12.3 LUFS (SFX only). It was measured, not heard.

## Not done / weakest
- **No music bed.** HeyGen isn't signed in, and the ElevenLabs key has no music or SFX permission. Add the studio's track, or sign in (`npx hyperframes auth login`) and use the catalog.
- Weakest shot: the claim (23.4 s) opens on 0.3 s of plain ground before the words. With more time: carry the storefront's sign light into the claim's glow.
- The facade floor at the bottom of the frame is empty. A lower camera or a reflective wet floor would fill it.
- The billboard render includes the brand kit's illustrative URL in tiny type ("vintrodesigns.com"); swap it if that is not the real domain.
