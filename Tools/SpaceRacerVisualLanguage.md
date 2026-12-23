# SpaceRacer visual language

Translate the user's description internally into actionable Unreal Engine terms. Keep replies in the user's language. Briefly state the interpreted visual goal when starting substantial work, then proceed. Explain unfamiliar terms in everyday language when useful. Preserve all explicit constraints and reference details. Ask only when plausible interpretations would produce materially different results and context cannot resolve them.

## Vocabulary and interpretation

| Everyday description | Possible Unreal concepts |
| --- | --- |
| More metallic | Material Metallic, Roughness and environment reflections |
| Softer light on the curve | Light source size, intensity, exposure and specular highlights |
| Less plastic | Roughness variation, normal detail and material response |
| Glow briefly on impact | Animated Emissive intensity in a dynamic material instance, with fade-out |
| Transparent energy shield | Shield mesh, translucent material, Fresnel and localized impact ripple |
| More depth in the fog | Exponential Height Fog, volumetric scattering and lighting |
| Cleaner HUD | UMG or existing HUD drawing, alignment, spacing, hierarchy and contrast |
| Stronger feeling of speed | Camera FOV, motion cues and controlled motion blur |
| Less glaring neon | Emissive intensity, bloom and exposure |

Treat these as candidate interpretations. Inspect existing assets and settings before selecting changes. A request can have several visual causes. Avoid changing global exposure for a localized material problem without evidence.

## Workflow

1. Identify the target object, desired appearance, reference and what should remain visually consistent.
2. Translate the request into concrete Unreal properties, assets and observable acceptance criteria.
3. Implement within existing Blueprint, material and VFX architecture. Keep tunables exposed where appropriate.
4. Compare actual gameplay screenshots at comparable camera angles and lighting when visual work is requested. Check readability at racing speed and relevant performance impact.
5. Report briefly what changed and what was verified. Distinguish visual evidence from assumptions.

## Project aesthetic

Use the user's current references. The established direction is bright minimalist futuristic architecture, ice blue and cyan accents, clean white surfaces and restrained HUD elements. Gameplay warnings can use distinct red or orange. Preserve deliberate variations requested by the user.

## Upstream attribution

The project adaptation draws on Cursor P-Stack's `reframe` workflow. Original skills and license are in `Tools/PStack/`. Source is https://github.com/cursor/plugins/tree/main/pstack.
