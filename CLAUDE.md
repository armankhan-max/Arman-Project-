# Arman ke preferences (hamesha follow karo)

## Fast download
- Jo bhi video, thumbnail ya koi bhi media file user ko deni ho, wo **fast download hone layak** honi chahiye.
- Isliye:
  - Video: H.264 (libx264) + AAC, `-movflags +faststart`, `-crf 23` ke aas-paas, `-preset medium`/`slow`; 1080p se bada nahi jab tak maanga na jaye. Size chhota rakho (visual quality bigad'e bina).
  - Thumbnail: JPEG (quality ~85-90, progressive) ya optimized PNG; 1280x720, 2MB se kam (idealy <500KB).
  - Audio: AAC/MP3 128-192 kbps.
  - Kabhi bhi bina zaroorat huge/uncompressed file mat do.
- File dene se pehle size check karo (`ls -lh`) aur batao kitni badi hai.
