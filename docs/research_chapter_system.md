# Research: decision groups and story cycles (CK3 1.20.1.1)

Purpose: technical basis for the AWR chapter system (checklist step 7).
Sources: vanilla `.info` files and vanilla examples in `game/` (version 1.20.1.1).

---

## 1. Decision groups (`common/decision_group_types/`)

Definition (from `_decision_group_types.info`):
```
awr_chapters = {
	sort_order = 350                    # Higher number = higher in the decision list. Default 0.
	gui_tags = { big_button }           # Size in the list: none, big_button, extra_big_button
	important_decision_group = yes      # Decisions in this group are "important" by default
}
```
- Localization key: `decision_group_type_<key>`, for example `decision_group_type_awr_chapters: "Kapitel"`.
- `important_decision_group = yes`: when a decision of this group can be taken,
  the game shows an Action (alert) at the top of the screen. The player can switch this off for each decision.
- A decision joins the group with `decision_group_type = <key>` in the decision.
- Vanilla `sort_order` values: oaths 400, dynastic_cycle 300, **story_cycle_hasan 300**, adventurer 250,
  nomad_major 225, roman 225, major 200, realm 100, religious 100, admin 50.
  A value of 350 puts our chapters above everything except oaths.

Useful decision keys (from `common/decisions/_decisions.info`):

| Key | Function |
|---|---|
| `is_shown` | The decision is visible in the list only if true. |
| `is_valid` | Conditions; the list shows all of them with ✔/✘. Use for the chapter goals. |
| `is_valid_showing_failures_only` | Conditions that show only when they fail (for example `is_available_adult`). |
| `cost` | gold / prestige / piety |
| `cooldown` | Time before the decision can be taken again |
| `effect` | Result |
| `confirm_text`, `selection_tooltip` | Text for button and tooltip |
| `widget` | Optional custom widget, for example an option list (`decision_option_list_controller`) |
| `ai_potential` | Use `always = no` (or `is_ai = no`) for player-only chapter decisions |

## 2. Story cycles (`common/story_cycles/`)

A story cycle is an object with an **owner** (a character) and its own **variables**.
It has effect groups that run at fixed intervals. It can show its state in the
**Situations window** (HUD button, the same list as struggles and situations).

Structure (from `_story_cycles.info`):
```
awr_story_aurora = {
	visible = yes                       # Show in the Situations window. Default: no
	icon = { reference = "gfx/interface/icons/…dds" }          # Optional, with optional trigger
	background = { reference = "gfx/interface/illustrations/event_scenes/…dds" }
	visualization = {
		custom_string_key = "AWR_STORY_AURORA_INFO"            # Text; scope "Story" available
		character = { variable_name = "awr_foe" label = "AWR_FOE" }
		basic_counter = { variable_name = "awr_poi_points" min = 0 max = 25 label = "AWR_POI_POINTS" }
		tug_of_war_counter = { … }                             # Counter from min to max with a centre
		decisions = { awr_aurora_chapter_1_decision … }        # Links to decisions
		modifiers = { … }
		traits = { … }
	}
	on_setup = { }                      # After create_story
	on_end = { }                        # After end_story
	on_owner_death = { }                # Use make_story_owner = <heir> or end_story = yes
	effect_group = {
		months = 1                      # or days/weeks/years, also a range { 20 40 }
		chance = 100                    # Optional
		trigger = { }                   # Optional
		first_valid = { triggered_effect = { trigger = { } effect = { } } }
		# also: triggered_effect (all valid), random_valid, fallback
	}
}
```
- Localization: `<key>` = name, `<key>_desc` = description (see `story_hasan`, `story_el_cid`).
- Root scope in all blocks = the story. The owner is `story_owner`.
- Variables: `set_variable` / `var:x` on the story. Text example:
  `[Story.MakeScope.Var('awr_poi_points').GetValue]`, `[Story.GetOwner.GetShortUIName]`.
- **Several `basic_counter` blocks are possible.** The GUI uses a list (`Story.GetBasicCounters`).
  The GUI shows a counter only if the variable exists. Set all counter variables in `on_setup`.
- Character effects and triggers:
  - `create_story = { type = <key> save_scope_as = story }`
  - `any_owned_story = { type = <key> }`, `random_owned_story = { type = <key> … }`
  - in the story: `end_story = yes`, `make_story_owner = <character>`

## 3. Vanilla model: "The Legend of Hasan Sabbah" (Ep3)

It is the closest vanilla example of a chapter structure for a landless character:
- **Own decision group** `story_cycle_hasan` (sort_order 300, big_button), loc "Hasan Story Decisions".
- **Story cycle** `story_hasan`
  (`common/story_cycles/ep3_story_cycle_hasan_sabbah.txt`):
  - `visible = yes`.
  - It lists its 6 decisions in `visualization.decisions`.
  - A `basic_counter` `radical_points` 0–15 shows the progress.
  - A `character` field shows the final enemy.
  - The variable `story_phase` holds the chapter.
  - An effect group every 6 months fires the next story event when the points are reached.
  - A second effect group every 40–60 days ends the story when its conditions are no longer true.
- **Decisions** (`common/decisions/dlc_decisions/ep_3/06_ep3_hasan_story_cycle_decisions.txt`):
  - `is_shown` = landless + `any_owned_story = { type = story_hasan }`.
  - `is_valid` = goal conditions.
  - The effect triggers an event, and the event changes the story variables.

Other useful examples:
- `story_el_cid`: background, `custom_string_key` with variables, `tug_of_war_counter`.
- `mpo_story_cycle_greatest_of_khans`: an end decision in `decisions`, text with a deadline year.

## 4. Consequences for the AWR chapter system (proposal)

1. **One decision group** `awr_chapters` with `important_decision_group = yes`
   and `sort_order = 350`. All chapter decisions of all players go into it.
2. **One story cycle per player character** (`awr_story_norbert`, `awr_story_aurora`, …),
   created in `awr_on_game_start_after_lobby`. Each one has its own text, its own
   counters and its own decision list. The variable `awr_chapter` (1–n) holds the chapter.
3. **Chapter end by a decision**: `is_valid` holds the goals of the chapter. The player sees ✔/✘
   in the list and gets an Action when all goals are true.
   The effect sets `awr_chapter + 1` and fires a chapter event.
   Alternative for goals that cannot fail: an effect group checks every month and ends
   the chapter automatically.
4. **Counters** for goals with numbers, for example Aurora's POI points (0–25): show the variable in the story.
   Then copy `awr_poi_points` to the story, or count it on the story directly.
5. `on_owner_death`: for Aurora `end_story = yes` (game over). For the others,
   `make_story_owner` to the player heir, if the chapter should continue.
6. AI: `ai_potential = { always = no }` in all chapter decisions.

Open points to test:
- Does a story with `visible = yes` show for its owner only, or for other players too?
- Does `visualization.decisions` link to decisions that `is_shown` hides?
