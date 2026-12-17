# Swimlane diagrams

A process across actors: one lane per team, role or system, with the steps in the lane of whoever does them. Use it when the question is **who does each step**: incident response, an approval chain, onboarding, an order passing between systems, a support escalation. When there is only one actor, draw a flowchart (`flow.md`). When the question is which messages pass between systems, in what order, draw a sequence diagram (`sequence.md`).

Template: `templates/swimlanes.drawio`: incident response across four lanes (monitoring, on-call engineer, incident commander, support and comms), with a severity decision, a loop back from "resolved?", and work running in parallel lanes.

## Lanes

One lane per actor, stacked top to bottom, all the same width. Order them by when they first act, so the process starts top left and works down and right. Name lanes for roles or systems (`On-call engineer`, `Payments service`), not for people.

Lanes are draw.io swimlanes with the title running up the left side:

```xml
<mxCell id="lane-oncall" value="On-call engineer" style="swimlane;horizontal=0;startSize=36;html=1;whiteSpace=wrap;fontSize=12;fontStyle=1;fillColor=#F1F5F9;strokeColor=#CBD5E1;fontColor=#334155;swimlaneFillColor=#FFFFFF;collapsible=0;" vertex="1" parent="1">
  <mxGeometry x="20" y="150" width="1640" height="220" as="geometry" />
</mxCell>
```

- Lanes sit edge to edge at `x=20`: each `y` is the previous `y + height`. A lane is 130 tall for one row of steps, 220 for two.
- The 36px title band takes `x` 20 to 56; the first step starts at `x=90`.
- Width is the last step's right edge plus 60.

## Steps

Steps stay `parent="1"` with absolute coordinates inside their lane's band, not children of the lane: edges between children of different containers route badly. Center a step in a one-row lane at `lane y + 35` (60 tall), or in a two-row lane at `lane y + 35` and `lane y + 145`.

| Element | Role and shape |
|---|---|
| Start, trigger | person (an actor starts it) or external (an event, an alert), pill |
| Step | service, 170–180×60: a short phrase saying what happens, the tool or channel on the second line (`Declare incident` / `#inc channel · bridge`) |
| Decision | queue colors, `rhombus`, 140×90, phrased as a question (`Sev 1 or 2?`) |
| Failure, stop | failure |
| End, outcome | store colors, pill |

**Time runs left to right.** A step that happens later sits further right than the step before it, even when it is in another lane. Steps that happen at the same time share an x. Step columns are about 220–240px apart, so labeled handoffs fit between them.

## Edges

- An edge into another lane is a **handoff**. Label it with what changes hands (`pages`, `assigns`, `approves`) when the target alone does not say it. Edges within a lane need no label.
- Edges leave a step's right or bottom and enter the next step's left or top (`EX`/`EN` sides in `layout.md`), so handoffs drop cleanly from one lane to the next.
- Every exit of a decision is labeled (`yes`, `no`, `sev 3+`). The expected answer continues right; the other goes down to the lane or row where it is handled.
- A loop back (`no` from a check) runs under the steps in its own lane, through waypoints, into the target's bottom:
  ```xml
  <mxGeometry relative="1" as="geometry">
    <Array as="points">
      <mxPoint x="1270" y="300" />
      <mxPoint x="1085" y="300" />
    </Array>
  </mxGeometry>
  ```
- Work that forks into two lanes (mitigate while posting status updates) gets two edges from the same step, one right and one down; it rejoins only if a later step waits for both.

## Size

Three to six lanes and up to about fifteen steps. A longer process splits into pages by phase (detect, respond, follow up), each with the same lanes in the same order.

## Checks

- [ ] Every step is in the lane of the actor who does it, and lanes are named for roles or systems
- [ ] Time reads left to right across all lanes; parallel steps share an x
- [ ] Handoffs are labeled when the target does not explain them; every decision exit is labeled
- [ ] Steps are absolute (`parent="1"`) and sit inside their lane's band
- [ ] Rendered and checked: no edge through a step or a lane title, no label on a lane border
