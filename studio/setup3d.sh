#!/bin/sh
# After setup.sh, for Bad Idea Greg only: the 3D kit (g3d.py) draws without a graphics card through Mesa.
set -e
pip install --break-system-packages --root-user-action=ignore -q moderngl
mkdir -p /tmp/s
cd /home/claude/studio
t() { python3 -c "import g3d; g3d.Kit(64, 64) if hasattr(g3d, 'Kit') else None" 2>/dev/null; }
t || { apt-get update -qq; apt-get install -y -qq libegl1 libegl-mesa0 libgl1-mesa-dri libgles2 > /dev/null; t; }
echo ready 3d
