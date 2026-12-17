# Notater til skillen haven-3d-blender (AP1), samlet før G2

Fra romslag-tråden (PDD_romslaget-hologramrommet_2026-12-17), 17.12 18:48Z:
1. En primitiv som er rotert 90° om Y beholder lokale akser i `object.scale`: en sylinders lengdeakse er lokal z, så skaler (0.55, 0.8, 1), ikke (1, 0.8, 0.55).
2. Freestyle-blekklinjer kan begrenses til én samling (`lineset.select_by_collection`). Gjennomsiktige glødeobjekter skal ligge i egen samling, ellers får de brune omriss.
3. En annen PDDs scene kan gjenbrukes uendret ved å lese `scene.py` fram til en markør og kjøre den med `exec` (eksempel: `_worktrees/cpd-romslaget/Deliverables/PDD_romslaget-hologramrommet_2026-12-17/images/kilde/romslag_scene.py`). Legg en stabil markør i `scene.py` før den endres.

Fra denne tråden: verdens `TexCoord Generated` Z går fra -1 til 1 (trenger MapRange); bloom via `bpy.data.node_groups.new(...,'CompositorNodeTree')` og `scene.compositing_node_group` i Blender 5.1.
