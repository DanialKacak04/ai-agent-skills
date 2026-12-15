# Pagination and fields

PDF cover numbering is hidden. Preliminary pages use Roman numerals. The first report body page starts Arabic numbering at 1. Landscape applies to a top-level section and its child headings. Set `landscape` on that section. The renderer repeats table headers and keeps captions with the first table rows or the figure. Split wide tables by subject when they remain difficult to read in landscape.

The built-in renderer computes the PDF contents and indexes over multiple layout passes and validates the saved PDF's printed numbers, logical labels, bookmarks and linked references. Regenerate the PDF after any source edit. Independent PDF and Word layouts can have different pagination.

In Word, evaluate native fields and validate the result before distribution if Word pagination is required. On Windows with desktop Word, use `scripts/update_fields.py`. In the UI, update the entire table of contents, select all document text and update fields, and update header/footer fields. Repaginate and repeat, then inspect page numbers and cross-references in the final viewing application. The PDF renderer does not fill Word caches. Set the source's page_total flag for X of Y pagination in the Arabic PDF section. Word uses PAGE fields and leaves the total to the publishing workflow. Record supplied approvals with the approvals array.
