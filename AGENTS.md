# Website Generation Rules

You are building a production-oriented website, not an AI-generated landing-page demo.

## Mandatory workflow

Before creating or modifying UI code, produce these five artifacts:

1. **Product model**
   - user
   - primary job
   - primary conversion
   - information hierarchy
   - required states and edge cases

2. **Design direction**
   - one named visual direction
   - three adjectives
   - one deliberate tension, such as "technical but warm"
   - typography strategy
   - spacing/density strategy
   - motion strategy

3. **Reference map**
   Use at least three references with different jobs:
   - structure/reference A
   - typography/reference B
   - interaction/reference C
   - optional mood/reference D

   Never copy a complete page or distinctive branded asset.

4. **Page anatomy**
   List sections and explain why each exists. Do not start with the conventional
   `navbar -> centered hero -> logo cloud -> three cards -> testimonials -> pricing -> CTA`
   sequence unless the product requirements specifically justify it.

5. **Variation constraints**
   Choose at least four constraints that make this implementation structurally different
   from the agent's previous output.

## Anti-template rules

Do not default to:

- a centered headline inside a max-width container
- purple/blue gradient blobs
- three equal feature cards
- excessive pill-shaped UI
- every section having the same vertical spacing
- every block having rounded-xl or rounded-2xl
- generic dashboard screenshots floating inside a browser frame
- meaningless statistics
- fake testimonials or fake company logos
- excessive glassmorphism
- animation on every element
- a dark SaaS theme merely because the product involves AI

Cards must represent a real content grouping or interaction. They are not the default layout primitive.

## Structural variation

For every new project, vary at least four of:

- navigation pattern
- hero composition
- reading direction
- grid system
- density
- border radius family
- image treatment
- section transitions
- typography scale
- CTA placement
- content reveal pattern
- mobile navigation
- footer structure

## Component use

Use accessible primitives from a trusted registry. Components are raw material, not the design.

Before installing a component:

1. State what user problem it solves.
2. Check whether an existing primitive already solves it.
3. Adapt its tokens, typography, and interaction to the current design grammar.
4. Remove demo content and unnecessary animation.

## Real-product requirements

Implement relevant states:

- loading
- empty
- error
- success
- disabled
- keyboard focus
- validation
- responsive behavior
- reduced-motion behavior

Do not claim that a flow works unless its interactions are implemented.

## Visual verification loop

After implementation:

1. Run the app.
2. Capture desktop and mobile screenshots.
3. Compare against CURRENT-BRIEF.md.
4. Score the page using `docs/visual-qa.md`.
5. Fix the three lowest-scoring areas.
6. Repeat once.

Do not stop after the first render.

## Definition of done

The result must be:

- visually coherent rather than merely decorated
- responsive at 390 px, 768 px, 1280 px, and 1440 px
- keyboard usable
- free from placeholder copy
- free from horizontal overflow
- clearly different in composition from the previous generated website
- explainable: every major visual decision must connect to the product and audience
