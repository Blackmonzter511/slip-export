# Instinct audit — Dec 14 2026 night, Robb's call
Trigger: swamp room built (room 127, no creatures placed). Round ran: swamp riser rose and waited in the lab, swamp boss ruled in the lab. Nobody sought the swamp.

## What each brain actually has
- monster_lab (19): senses weighted, habit, memory, scout topics, ONE fixed action each. Scout = outward for looks/habits. No room-seeking, no habitat, no choice between actions. Instinct fires in place.
- pest_brains (5): real animal behavior modeled (thigmotaxis, stridulation, caching, web vibration), rooms named in habits, some state (gnaw wear). Closest to true instinct. Still scripted per pest, no seeking a fitting room.
- demoz / doozer crews: heavy random, build/raid/shape by rotation, use open rooms as roads. Movement exists, purpose is crew work, not habitat.
- Patch (dog.py): rooms chosen, dens counted, notes read Dec 14, payback. Wanders truly. No habitat need — den anywhere.
- brainerz: island room, blocks/ball/ring/stick, shadows mirror. Self-contained.
- ravens: one find a day, sleep in Slip's room. Ritual, not instinct.
- scrapz / crash / tardigrade / mounts: task brains — scrap, test, path, ride. Fit law applies to travel size.
- ember / phase / clue keeper / final keeper / stocker / nurse / bookworm / workshop: keeper brains — tend a thing, no seeking.
- velveteen rabbit: follows Patch's trail three dens behind. Following instinct, real.
- chooser / wyrm-dragon / researchers: thinking/finding brains, outward.
- fireflies (outside_feed): carry, weather gate, think-while-waiting half need half random. Need exists here.

## The gap, plain
No brain in the house can seek a room that fits its nature. Senses exist (dark_water 1.0 on both swamp creatures) but nothing connects a sense to a place. Baits failed for the same reason: nothing in any brain says "go toward what you need."

## Fix proposed to Robb
Habitat-seeking: each creature brain gets habitat words drawn from its own senses/habits; each run, a creature may smell/sense a matching room and move toward it, logging the seeking. Not assigned, not teleported — sensed and traveled, fit law respected. Swamp creatures would find room 127 by dark_water. Wall creepers find walls. Tiny dancer finds music room. Then watch what they do there — that part stays theirs.
