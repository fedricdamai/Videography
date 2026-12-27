#!/usr/bin/env bash
# Start a client video from the client's brand kit.
#
#   tools/new-project.sh <client> <project-slug>
#   tools/new-project.sh adi new-year-2027
#
# Makes examples/<client>-<slug>/ as a HyperFrames project, copies clients/<client>/logo into
# its assets/logo, and writes SCRIPT.md from the blueprint and visual-brief templates with the
# client's brand kit linked at the top. Fonts stay out of git (copy them in by hand).
set -euo pipefail
cd "$(dirname "$0")/.."

client=${1:?usage: tools/new-project.sh <client> <project-slug>}
slug=${2:?usage: tools/new-project.sh <client> <project-slug>}
kit="clients/$client"
dir="examples/$client-$slug"

if [ ! -f "$kit/BRAND.md" ]; then
  echo "No brand kit at $kit/BRAND.md. Copy clients/_template to $kit and fill it first." >&2
  exit 1
fi
if [ -e "$dir" ]; then echo "$dir already exists" >&2; exit 1; fi

node .claude/skills/hyperframes/scripts/plugin-cli.mjs init "$dir" --skip-skills --skill=hyperframes >/dev/null
mkdir -p "$dir/assets/logo" "$dir/assets/fonts"
if [ -d "$kit/logo" ]; then cp "$kit/logo/"* "$dir/assets/logo/"; fi

cat > "$dir/.gitignore" <<'EOF'
# Renders, review stills, client fonts and licensed media stay out of git.
renders/
snapshots/
assets/fonts/
assets/footage/
.hyperframes/
.src/
preview/
EOF

{
  echo "# ${client^^}: $slug"
  echo
  echo "Brand kit: \`../../$kit/BRAND.md\`. Read its **Never** list before the first concept."
  echo
  sed -n '1,200p' .claude/skills/creative-director/templates/video-blueprint.md
  echo
  sed -n '1,200p' .claude/skills/creative-director/templates/visual-brief.md
} > "$dir/SCRIPT.md"

echo "Made $dir"
echo "Next: fill $dir/SCRIPT.md with /creative-director, then build with /hyperframes."
echo "Fonts: copy the client's licensed files into $dir/assets/fonts/ (git-ignored)."
