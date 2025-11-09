
## Project Structure & File Roles (Low-Code Frontend)

### Architectural Overview
This project is built on a metadata-driven low-code platform, using Vue.js as the frontend framework. All user interface (UI), data models, business logic, and API contracts are described using JSON-based or domain-specific language (DSL) metadata files. These metadata files are processed and transformed into Vue runtime configuration files, enabling rapid development and easy maintenance.

#### Key Concepts
- **Metadata-Driven Development:** All aspects of the application (UI, data, logic, API, routing) are defined in metadata, not hardcoded.
- **Code Generation:** The system automatically generates Vue.js configuration and code artifacts from metadata, reducing manual coding.
- **Separation of Concerns:** Design-time metadata is kept separate from runtime artifacts, making the system extensible and maintainable.

### Key Files & Directories (Detailed)

- `workspace.json`: Defines the workspace-level configuration, including project paths, development servers, deployment targets, and global settings. It acts as the entry point for the workspace environment.

- `gspproject.json`: Contains the project’s unique identity, namespace, and high-level metadata. It is used to distinguish this project from others in a multi-project workspace.

- `metadata/app.config.json`: Serves as the locator for pageflow metadata, specifying which pageflow or navigation structure to use for the application.

- `metadata/bo-aimservice-Front.mdproj`: Describes the metadata project, including its dependencies, included metadata files, and project-level settings. It is essential for build and packaging processes.

- `metadata/components/*.frm`: Form or page metadata files. Each `.frm` file defines a UI form or page, including its layout, UI components, data bindings, commands (actions), and the associated view model. These files are the core of the UI definition.

- `metadata/components/*.vo`: ViewModel or entity mapping files. `.vo` files describe the data structure, business entities, and their properties, as well as business actions that can be performed on them. They bridge the UI and backend data models.

- `metadata/components/*.eapi`: External API contract files. `.eapi` files define the RESTful API endpoints, including CRUD operations, session management, batch processing, and custom operations. They specify how the frontend communicates with backend services.

- `metadata/route/*.pf`: Pageflow and routing metadata. `.pf` files describe the navigation structure, page transitions, and routing logic for the application, enabling dynamic navigation flows.

- `metadata/components/*.sm`: State machine metadata files. `.sm` files define the UI state machine, controlling the visibility, enablement, and transitions of UI components based on user actions or data changes.

- `metadata/components/*.webcmd` / `*.webcmp`: Extension point files. `.webcmd` files define custom commands or actions, while `.webcmp` files define custom UI components or widgets that extend the platform’s capabilities.

- `metadata/components/*.res` / `*.properties` / `*.resmap`: Internationalization (i18n) resource files. These files provide translations and resource mappings for UI text, labels, and messages, supporting multi-language applications.

- `src/vuewebdev/*.json`: Vue runtime configuration files generated from metadata. These include:
	- `*.json` (page): Page configuration for Vue runtime.
	- `*.command.json`: Command/action configuration.
	- `*.eapi.json`: API contract for runtime.
	- `*.resource.json`: Resource/i18n mapping for runtime.
	- `*.route.json`: Routing configuration for Vue router.
	- `*.sm.json`: State machine configuration for runtime UI control.
	These files are not manually edited; they are generated from the metadata and consumed by the Vue.js application at runtime.

- `bin/*.mdpkg`, `publish/metadata/*.mdpkg`: Metadata package artifacts. These are packaged versions of the metadata, used for deployment or distribution. They may be consumed by other tools or environments.

- `maven/config/settings.xml`: Maven build configuration file. It defines build settings, repositories, and dependency management for the project, ensuring consistent builds and dependency resolution.

### Metadata-to-Runtime Transformation Process
1. **Design Phase:** Developers and business analysts define UI, data models, APIs, and navigation in metadata files (`.frm`, `.vo`, `.eapi`, `.pf`, `.sm`).
2. **Build/Generation Phase:** A build tool or code generator processes the metadata, producing Vue.js runtime configuration files in `src/vuewebdev/*.json`.
3. **Runtime Phase:** The Vue.js application loads the generated JSON configs, rendering the UI, binding data, handling commands, and managing navigation and state according to the metadata definitions.
4. **Extensibility:** Custom logic or UI can be added via `.webcmd` and `.webcmp` extension points, and internationalization is handled via resource files.

### Example Workflow
- To add a new page: Create a new `.frm` file in `metadata/components/`, define its layout and data bindings, and update the routing in `.pf` and `.route.json` as needed.
- To expose a new API: Define it in a `.eapi` file, and the system will generate the corresponding runtime config for frontend consumption.
- To support a new language: Add translations in `.properties` or `.res` files, and the build process will include them in the runtime resources.

### LLM Prompt (Minimal)
All UI, data, API, and routing in this project are described by metadata (`*.frm`, `*.vo`, `*.eapi`, `*.pf`, `*.sm`). These are automatically transformed into Vue runtime config (`src/vuewebdev/*.json`) for low-code development. The system supports extensibility via extension points and i18n via resource files.