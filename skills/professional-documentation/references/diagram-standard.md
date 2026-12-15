# Technical diagrams

Choose a diagram type by the relationship being explained. Use directed, labeled connectors for topology, storage, virtualization, high availability, deployment and data flow. Use Mermaid sequence syntax for interaction order and a flowchart or Graphviz for workflows. Label security boundaries, trust zones and interfaces only where evidence supports them.

Review nodes and edges against configuration or an authoritative architecture record. Group by verified boundaries, use a legend for ambiguous notation, and label flow direction and protocol when known. Keep source under version control. Render SVG for vector-compatible publication and 300 DPI PNG for the report. Check font size, overlap, clipping and line routing at final scale.

Use `generate_diagram.py` with a reviewed local `.dot` or `.mmd` when the respective optional CLI is available. The bundled JSON renderer handles simple grid layouts with explicit coordinates and labeled edges. Use [Mermaid documentation](https://mermaid.js.org/) for more complex diagrams.
