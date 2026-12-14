#!/bin/bash
# Natural Earth (public domain) vector data used by sf/geo.py
mkdir -p "$VIDEO_WORK/assets/geo" && cd "$VIDEO_WORK/assets/geo" || exit 1
for n in 50m/cultural/ne_50m_admin_0_countries 10m/cultural/ne_10m_admin_0_countries 50m/physical/ne_50m_land; do
  b=$(basename $n); [ -d "$b" ] && continue
  curl -sSL -o "$b.zip" "https://naciscdn.org/naturalearth/$n.zip" && unzip -o -q "$b.zip" -d "$b"
done
ls
