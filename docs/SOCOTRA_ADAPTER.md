# Socotra Adapter

Socotra is the first downstream reference target.

The current adapter emits a Socotra-flavored draft configuration with:

- product name and code
- policy term
- exposure name
- required rating inputs
- coverage and trigger semantics
- rating formula reference
- underwriting guardrails

This is not yet a complete tenant export. It is the first platform contract: every field must trace back to the canonical spec, and no Socotra-specific choice should invent new product logic.

## Next Adapter Milestones

1. Map rating variable types to Socotra data types.
2. Emit coverages, exposures, underwriting questions, and rating table stubs separately.
3. Add validation against a checked Socotra template.
4. Add tenant-specific packaging once an implementation target is selected.
