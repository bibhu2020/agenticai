# Structurizr DSL files

This folder contains Structurizr DSL source files for the AgenticAI monorepo architecture.

## Files

- `agenticai.dsl` — complete workspace model with system context, container, and component views
- `agenticai-system-context.dsl` — system context view
- `agenticai-container.dsl` — container view
- `agenticai-component.dsl` — component views for each app

## Using Structurizr

Import one of these files into Structurizr Lite, Structurizr for Java, or a compatible Structurizr tooling pipeline.

Example:

```bash
structurizr-cli push -workspace agenticai.dsl
```

If you are using the CLI tooling with the workspace from this folder, point it to the DSL file and publish or render the diagrams from there.
