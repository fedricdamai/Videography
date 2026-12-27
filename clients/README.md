# Clients

This repo is the studio. Each client gets a brand kit here, and each video is a project folder that starts from that kit.

```
clients/<client>/BRAND.md     colours, type, logo geometry, brand world, the Never list, past projects
clients/<client>/logo/        official logo files (fonts stay out of git)
examples/<client>-<project>/  one HyperFrames project per video
docs/, .claude/skills/        the shared method every client gets
```

## A new video for a client

1. **Branch.** One branch per job, as before (`claude/<name>`). The brand kit lives on the main line, so every branch has it.
2. **Scaffold:** `tools/new-project.sh adi christmas-2027`. That makes `examples/adi-christmas-2027/` with the logos and a SCRIPT.md stub that links the kit.
3. **Decide** with `/creative-director`: blueprint, three concepts, flow, threads. Check every concept against the kit's **Never** list before it goes further. (New Year 2027 v1 used a firework; ADI's guideline bans fireworks. The kit caught it.)
4. **Build** with `/hyperframes` (and `/stageshow` for product UI). For 3D, follow `docs/code-3d-playbook.md`: stills, grey version, fresh critic, then the final render.
5. **Measure** with `tools/flow_report.py`; critique with the creative-director rubric.
6. **Learn.** Every client note goes back into `BRAND.md` with its source, the same day. "Skyline footage is basic and bad" became a Never rule; the next video can't repeat it.

## Reuse across a client's films

Seasonal films share a system so they read as a series. ADI's Christmas and New Year pieces use the same end card: the official lockup, a Staff XXX Condensed headline with the year in Electric Orange, a one-line subline, Burgundy night. Copy the end-card composition from the last project instead of redesigning it.

## Kits

| Client | Kit |
| --- | --- |
| ADI (ADI Chain) | `adi/BRAND.md` |

New client: copy `_template/` to `clients/<client>/` and fill it from their brand guideline and first brief.
