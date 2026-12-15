# Navigation and indexing

Use report source IDs as stable anchors. Exporters derive the contents, hierarchical numbering, figure and table lists, appendix index and numbered evidence references. Declare subject terms and their anchors in the source; terms are sorted alphabetically. Supply abbreviations and glossary definitions as term/meaning pairs. Do not add unused entries.

Use `[label](#anchor-id)` for internal links. The Word exporter uses a native REF field when a link label equals the target's generated label, and an ordinary bookmark link for custom wording. Page numbers are determined at layout time. PDF lists link to target locations and display logical page labels. Word provides TOC, SEQ, REF, PAGE, PAGEREF, XE and INDEX fields as applicable. Its static fallback lists use live bookmark links.
