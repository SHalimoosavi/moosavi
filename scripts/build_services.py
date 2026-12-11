#!/usr/bin/env python3
"""Generate the Phase 2 service pages and add the Services route to every site page."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

BASE = "https://shalimoosavi.github.io/moosavi/"
PERSON = BASE + "#person"
ORG = BASE + "#org"
EMAIL = "shalimoosavi@gmail.com"

SERVICES = [
{
"slug":"full-stack-developer-hyderabad.html","title":"Full-Stack Developer in Hyderabad | Moosavi Lab",
"description":"Full-stack engineering across APIs, data models and interfaces, grounded in public Python, TypeScript and product repositories.",
"name":"Full-Stack Development","type":"Full-stack software development",
"answer":"I build full-stack software by connecting the interface, application logic, data model and operational boundaries into one coherent system. My public projects show Python and FastAPI backends, TypeScript and Next.js applications, SQLAlchemy persistence, authentication and workflow-focused product interfaces. I work from the actual problem and repository evidence, not a preselected framework.",
"intro":"Full-stack work is not simply a frontend placed in front of an API. The important decisions sit at the boundaries: what the interface promises, what the API validates, how data is represented, who is allowed to change it, and what happens when a request fails. My project work approaches those boundaries as one engineering problem. The public portfolio includes API-led products, workflow tools, inventory concepts and intelligence software. They are independent engineering projects, not a list of client deployments.",
"what":[
("Start with the domain, not the framework","A useful application begins with the entities, states and decisions that matter to its users. SYJ OpenTrade Logic is a clear example of domain-first backend work: its public case study describes DAG-based GRI classification, SQLAlchemy data models, a FastAPI API, catalog import, PBKDF2 password hashing, JWT and role-based access control. That combination shows why the domain model and permission model should be designed together. The goal is to make the rules understandable before adding screens."),
("Connect the user journey to the data lifecycle","QuickStock Sync explores inventory workflows around capture, scanning, local persistence and synchronization. Its portfolio page describes an offline-first browser and PWA-friendly direction. That is a different full-stack concern from a conventional online dashboard: the interface must account for local state and a later synchronization boundary. I treat those transitions as explicit parts of the product rather than hidden implementation details."),
("Build the interface around real operations","NexusIntel AI and NexusRank AI represent product directions that connect application interfaces to API and data services. Their public descriptions reference Next.js, TypeScript and FastAPI. These projects provide evidence of the technologies and architectural areas I work with; they do not establish customer deployments, commercial outcomes or service-level guarantees. The design question is always whether the screen makes the underlying operation clear and whether the backend can enforce the same rules.")
],
"process":[
("1. Discovery and scope","We identify the users, the core workflow, the data that must be stored, and the decisions the software must support. I separate confirmed requirements from assumptions and identify the smallest useful first release."),
("2. Architecture and contracts","I map the UI, API, data model and trust boundaries. Endpoint shapes, validation rules, authorization and error responses are considered before implementation spreads across the codebase."),
("3. Build in vertical slices","Rather than completing a large frontend and then a separate backend, I prefer end-to-end slices: a user action, its API contract, persistence behaviour and a visible result. This exposes integration problems earlier."),
("4. Verify and document","The relevant checks depend on the repository: automated tests, schema checks, manual workflow review, responsive checks and documentation. A passing test suite is evidence for the checks run, not a blanket guarantee about every deployment environment.")
],
"stack":"Python, FastAPI, SQLAlchemy, JWT and RBAC from SYJ OpenTrade Logic; TypeScript, Next.js and FastAPI from NexusIntel AI and NexusRank AI; HTML, CSS, JavaScript and PWA/offline workflows from QuickStock Sync; PostgreSQL, Prisma, Fastify, Redis and MinIO appear in DevXchange as an early architecture study, not a completed marketplace.",
"projects":[("SYJ OpenTrade Logic","projects/opentrade.html","Domain model, persistence, API services, authentication and RBAC."),("NexusIntel AI","projects/nexusintel-ai.html","A business-intelligence and AI automation product concept."),("NexusRank AI","projects/nexusrank-ai.html","SEO intelligence product work using FastAPI and a Next.js/TypeScript interface."),("QuickStock Sync","projects/quickstock.html","Inventory workflow concept with offline persistence and synchronization.")],
"engagement":"An engagement starts with a written scope, the intended users, the current state of any repository and the definition of a useful first milestone. I do not publish fixed prices, delivery dates or guaranteed outcomes because those depend on requirements and constraints that have not been established on this portfolio. Before work begins, we would agree what is included, what is excluded, how decisions are reviewed, what access is needed and what evidence will be used to accept a milestone. If the request is exploratory, I will label it as a prototype or technical investigation rather than describe it as a production delivery. Existing public repositories demonstrate my own engineering work; they are not represented as client case studies.",
"faqs":[
("What does full-stack development include?","It can include interface implementation, API design, data modelling, validation, authentication, authorization, integration and documentation. The exact scope is agreed before work starts."),
("Which frameworks do you use?","Public projects show Python, FastAPI, SQLAlchemy, TypeScript, Next.js, HTML, CSS, JavaScript and PWA patterns. The stack is selected according to the requirements and existing system."),
("Can you work on an existing codebase?","Yes, after reviewing its structure, setup, tests, dependencies and current constraints. The initial scope should include a repository assessment rather than assume the codebase is ready for changes."),
("Are the projects on this site client deployments?","No. They are my public engineering projects and product explorations. A project is described according to its published status; no client relationship or production deployment is implied."),
("How do I discuss a project?","Email shalimoosavi@gmail.com with the problem, relevant links, current constraints and the outcome you want to evaluate.")
]
},
{
"slug":"blockchain-developer-hyderabad.html","title":"Blockchain Developer in Hyderabad | Moosavi Lab",
"description":"Blockchain engineering and protocol research informed by the public SAYANJALI Layer-1 and backend infrastructure repositories.",
"name":"Blockchain Development","type":"Blockchain software and protocol engineering",
"answer":"I work on blockchain software and protocol engineering, with public project evidence centred on SAYANJALI Blockchain: an independent Layer-1 engineering project exploring proof-of-work, signed transactions, ECDSA wallets, persistence, API and CLI infrastructure. The work is presented as research and software development, not as a live financial network or an investment proposition.",
"intro":"Blockchain engineering is systems engineering with unusually strict correctness requirements. A protocol must define what constitutes valid state, how transactions are authenticated, how participants agree on updates and how failures or conflicting inputs are handled. The portfolio's central example is SAYANJALI Blockchain, an independent Layer-1 project whose published scope includes proof-of-work, ECDSA wallet and transaction signing, persistence, API and command-line surfaces. The repository and case study should be read as engineering evidence, not a claim of production financial infrastructure.",
"what":[
("Protocol rules and state transitions","A blockchain implementation needs explicit rules for transactions, blocks, validation and state changes. The SAYANJALI Blockchain case study describes these as separate engineering layers. That separation matters: transaction signatures do not by themselves establish consensus, and a working API does not prove that a network is secure. I treat protocol rules as specifications that need tests and adversarial review, not as marketing language."),
("Cryptographic identity and transaction handling","The public project describes ECDSA wallets and signed transactions. In a system built around signatures, the implementation must define what is signed, how public keys are represented, how signatures are checked and how malformed or replayed data is rejected. These are correctness concerns. A cryptographic library can provide primitives, but the application still has to use them consistently and validate inputs at every boundary."),
("Consensus, persistence and operator interfaces","The project explores proof-of-work and persistent blockchain data, with FastAPI and CLI infrastructure described in its case study. Consensus behaviour, durable state and operator tooling should remain independently testable. A node that can accept commands is not automatically a safe or production-ready network participant. The public page explicitly leaves protocol hardening, security review and network-scale validation as research work.")
],
"process":[
("1. Read the protocol and repository","We start by examining the current implementation, its documented rules, tests, open limitations and target environment. The first deliverable may be a gap analysis rather than new code."),
("2. Define invariants","We write down the conditions that must always hold: transaction validity, signature checks, block linkage, state consistency and any consensus-specific rules in scope. Ambiguity here becomes expensive later."),
("3. Implement narrow protocol changes","Changes are isolated around one rule or interface at a time. Tests should cover valid inputs, invalid inputs, boundary cases and regression scenarios. Cryptographic and consensus changes require especially careful review."),
("4. Validate the stated boundary","The validation plan distinguishes unit tests, integration tests, multi-node experiments and independent security review. Results are reported only for checks actually performed; no test count is treated as proof of network safety.")
],
"stack":"The SAYANJALI Blockchain project page documents Python, proof-of-work, ECDSA, FastAPI and SQLAlchemy, with API and CLI engineering. SYJ OpenTrade Logic documents Python, FastAPI, SQLAlchemy, JWT and RBAC as adjacent backend and data-integrity experience. SYJ Logistics Fabric documents a Pure Go interoperability layer as a separate federated-systems research project; it is not described as a blockchain.",
"projects":[("SAYANJALI Blockchain","projects/sayanjali-blockchain.html","Layer-1 engineering research covering PoW, ECDSA, persistence, API and CLI layers."),("SYJ OpenTrade Logic","projects/opentrade.html","Adjacent backend evidence: domain rules, persistence, authentication and authorization."),("SYJ Logistics Fabric","projects/logistics-fabric.html","Separate Go-based federated interoperability research, not a blockchain implementation.")],
"engagement":"A blockchain engagement needs unusually clear boundaries. Before agreeing to implementation work, we would identify whether the task concerns protocol specification, an existing codebase, transaction handling, wallet integration, API/CLI tooling, test infrastructure or a research prototype. We would also define what is explicitly out of scope, especially independent security audits, economic guarantees, regulatory advice, token-market support and production network operations unless separately scoped and supported. I do not quote a standard price or promise a launch date on this page. A proposal would follow repository and requirements review, with acceptance criteria tied to specific code and tests. Research outcomes remain research outcomes; they are not presented as audited or production-ready systems.",
"faqs":[
("Is SAYANJALI Blockchain a live production network?","The portfolio describes it as an independent Layer-1 engineering research project. It does not claim production financial infrastructure or network-scale security validation."),
("Which blockchain technologies are shown publicly?","The case study documents proof-of-work exploration, ECDSA wallets and signed transactions, persistent state, FastAPI and CLI infrastructure."),
("Do you provide smart-contract audits?","The public portfolio does not establish a smart-contract audit service or independent audit credentials. Any security review scope would need to be explicitly defined and appropriately qualified."),
("Can you help with an existing blockchain repository?","A repository review can establish its language, architecture, tests and limitations first. Work should be scoped to verifiable changes and validation evidence."),
("How should I make an enquiry?","Email shalimoosavi@gmail.com with the repository or protocol material, the specific engineering question and the environment involved.")
]
},
{
"slug":"website-development-hyderabad.html","title":"Website Development in Hyderabad | Moosavi Lab",
"description":"Website and web-product development using the HTML, CSS, JavaScript, Next.js and PWA patterns shown in public projects.",
"name":"Website Development","type":"Website and web application development",
"answer":"I build websites and web interfaces with attention to structure, responsive behaviour, accessibility basics, metadata and the workflows behind each page. Public project evidence includes HTML, CSS, JavaScript and PWA-oriented work, alongside Next.js and TypeScript applications. The scope can be a focused website or a larger interface connected to application services.",
"intro":"A website is more than a set of screens. It has to explain the subject clearly, work across screen sizes, load the right assets, expose useful navigation and make its purpose understandable to both people and machines. My public work spans static portfolio pages, product interfaces and offline-oriented web application concepts. I use those projects to show the technologies and design concerns I work with, while keeping prototype status distinct from completed commercial delivery.",
"what":[
("Information architecture before visual polish","The first job is to organise the content. Visitors should be able to understand what a page offers, find supporting evidence and reach the next relevant action without guessing. A page structure also affects internal links, headings, metadata and search discovery. I prefer a clear hierarchy and direct copy over decorative complexity that obscures the message."),
("Responsive and useful interfaces","QuickStock Sync is a product-focused inventory concept built around HTML, CSS, JavaScript, PWA patterns and offline workflows. Its public description includes scanning, local persistence and synchronization. That project illustrates a web interface where usability is connected to operational state: the user needs to understand what has been captured locally and where synchronization fits. It is a concept and public repository, not a claim of a deployed customer inventory platform."),
("Web applications with a product layer","NexusRank AI and NexusIntel AI show another category: web products with Next.js and TypeScript interfaces alongside FastAPI services. DevXchange is documented as an early marketplace architecture study planned around Kubernetes, PostgreSQL, MinIO, Redis, Prisma, Fastify and Next.js; the portfolio states that its repository is currently empty and that the architecture is early-stage. I keep that status visible rather than presenting a plan as a delivered marketplace.")
],
"process":[
("1. Content and audience","We establish the audience, page purpose, key information, calls to action and the evidence available to support claims. Missing content is identified instead of filled with invented testimonials or statistics."),
("2. Structure and visual direction","I map page sections, navigation, mobile layout and the relationship between content and interface. The design should support reading and action, not compete with them."),
("3. Build and integrate","Implementation uses the appropriate static or application stack. If the site needs data or workflows, we define the API and integration boundary rather than hiding it in front-end code."),
("4. Check the delivered scope","Checks may include internal links, metadata, structured data syntax, responsive review, keyboard navigation, image loading and deployment configuration. The final report distinguishes completed checks from anything not run.")
],
"stack":"QuickStock Sync documents HTML, CSS, JavaScript, PWA and offline workflows. NexusRank AI and NexusIntel AI document Next.js, TypeScript and FastAPI. DevXchange lists Kubernetes, PostgreSQL, MinIO, Redis, Prisma and Fastify as an early architecture study, not a finished platform. The portfolio itself also demonstrates semantic HTML, canonical metadata, Open Graph and Twitter metadata, JSON-LD and sitemap generation.",
"projects":[("QuickStock Sync","projects/quickstock.html","Web product concept with browser persistence, PWA and offline workflow concerns."),("NexusRank AI","projects/nexusrank-ai.html","SEO intelligence product work with Next.js, TypeScript and FastAPI."),("NexusIntel AI","projects/nexusintel-ai.html","Business intelligence product concept with a web application layer."),("DevXchange","projects/devxchange.html","Early marketplace architecture study; the public page says the repository is currently empty.")],
"engagement":"Website work begins with the page list, content readiness, brand assets supplied by the owner, desired user actions and hosting constraints. We agree whether the scope is a static informational website, a multi-page portfolio, a product frontend or a web application connected to APIs. I do not invent reviews, client logos, performance figures, search rankings or commercial results. If copy or imagery is not available, that becomes an explicit content requirement. The engagement plan records the agreed deliverables, review points, source ownership, deployment target and acceptance checks. Pricing and timelines are not published here because they depend on page count, integrations, content and functional scope. A prototype remains labelled as a prototype until its actual status changes.",
"faqs":[
("Do you build static websites or web applications?","The public work shows static HTML/CSS/JavaScript pages as well as Next.js and TypeScript product interfaces connected to FastAPI services."),
("Can a website include offline functionality?","QuickStock Sync explores PWA and offline-first browser workflows, including local persistence and synchronization. Requirements and browser support need to be reviewed for each project."),
("Will you provide SEO metadata and structured data?","The portfolio demonstrates canonical URLs, descriptions, Open Graph and Twitter metadata, JSON-LD, internal linking and sitemap generation. The exact implementation depends on the site."),
("Can you take over an existing website?","Yes, after reviewing its repository, hosting setup, dependencies, content and deployment workflow. The first step is to establish the current state and risks."),
("How do I request a website discussion?","Email shalimoosavi@gmail.com with the current site or reference, page requirements, content status and any integrations you need.")
]
},
{
"slug":"ai-engineer-hyderabad.html","title":"AI Engineer in Hyderabad | Moosavi Lab",
"description":"AI engineering across local LLM runtimes, agent workflows and applied product concepts, based on public repositories.",
"name":"AI Engineering","type":"AI engineering and LLM software development",
"answer":"I build AI software across local language-model runtimes, agent workflows and product concepts that connect intelligence to practical tasks. Public repositories show C++17 with llama.cpp and GGUF, Python and Ollama agent workflows, document-oriented study tooling and TypeScript multi-agent experiments. Experimental capabilities remain labelled as development work, not promised production outcomes.",
"intro":"AI engineering involves much more than calling a model endpoint. A useful system needs a clear task boundary, model and data handling, tool permissions, error behaviour, evaluation and a way for people to inspect its output. My public projects explore several layers of that problem: native local inference, agent orchestration, document workflows, multi-agent debate and business-intelligence product architecture. They are separate projects at different stages, and their published status matters as much as their technical direction.",
"what":[
("Local model runtime engineering","SYJ-LLM is a C++17 local AI runtime built around llama.cpp and GGUF. Its case study describes a local model registry, memory-aware inference, CLI workflows, a localhost API foundation and a fine-tuning pipeline. The project is documented as an active build, with fine-tuning and broader runtime capabilities still in development. SYJ EdgeMind explores a related offline-first direction for low-memory ARM64 environments. These projects focus on the runtime boundary: how models are loaded, managed and used locally."),
("Agent workflows and controlled execution","SYJ AI is an open-source software-engineering workflow that routes work through planning, research, design, coding, review, verification, optimization and documentation using local models. Its public page describes local Ollama inference, sandboxed workspace operations and explicit shell controls. This is important because an agent that can call tools needs clear permission boundaries. Generated changes still require tests and human review; the project is not positioned as an unrestricted autonomous replacement for engineering judgment."),
("Applied AI product experiments","SYJ Scholar AI explores a terminal-first study workflow for PDF extraction, summaries, notes, flashcards and quizzes on constrained devices, using Python, Ollama and document-processing tools. SYJ AI Arena explores staged multi-agent debate with specialized personas and an independent judge using TypeScript, Node.js and Ollama. NexusIntel AI is a business-intelligence product concept connecting discovery, OSINT, competitive signals, executive intelligence and automation. These projects show different application patterns rather than one universal AI architecture.")
],
"process":[
("1. Define the task and risk","We identify the user, input sources, expected output and what happens when the model is wrong. Sensitive actions, external tools and data access are scoped separately."),
("2. Select the runtime","The choice may be local inference, an agent workflow or an application layer around AI services. Hardware, model format, latency expectations, privacy and connectivity all affect the decision."),
("3. Design controls and evaluation","Prompts are not a substitute for application controls. Tool permissions, schema validation, logging, retrieval boundaries and human approval are considered where relevant. Evaluation cases should represent real task examples and failure modes."),
("4. Integrate, test and explain","Implementation is checked at the appropriate layer: runtime tests, API tests, agent workflow tests, document parsing checks or user review. Limitations and unverified capabilities are documented plainly.")
],
"stack":"SYJ-LLM and SYJ EdgeMind document C++17, llama.cpp, GGUF, CMake and ARM64. SYJ AI and SYJ Scholar AI document Python and Ollama, with sandboxing in the agent workflow and PDF/OCR/CLI workflows in Scholar AI. SYJ AI Arena documents TypeScript, Node.js and Ollama. NexusIntel AI documents FastAPI, Next.js, TypeScript and SQLAlchemy. These stacks belong to different projects and are not presented as one deployed system.",
"projects":[("SYJ-LLM","projects/syj-llm.html","Local C++17 inference runtime with llama.cpp, GGUF and a model registry."),("SYJ AI","projects/syj-ai.html","Local-first software-engineering agent workflow with sandboxing."),("SYJ Scholar AI","projects/scholar-ai.html","Offline study workflow for documents, notes, flashcards and quizzes."),("SYJ AI Arena","projects/ai-arena.html","TypeScript/Node.js multi-agent debate experiment with an independent judge.")],
"engagement":"An AI engineering discussion begins with the task, data, operating environment and acceptable failure modes. We would decide whether the need is a local inference runtime, an agent workflow, a document-processing tool, an AI-enabled application or a technical investigation. The scope should identify model and data assumptions, tool permissions, evaluation examples, human review points and what is not being promised. I do not claim that a prototype is production-ready merely because a repository exists, and I do not publish fixed prices or delivery dates without a defined scope. Any proposal would distinguish implementation work from independent model evaluation, security review, regulatory assessment or ongoing operations unless those are explicitly included.",
"faqs":[
("Do you build local or cloud-based AI systems?","Public projects show a strong local-first direction using llama.cpp, GGUF and Ollama, alongside application architecture using FastAPI and Next.js. The choice depends on the use case."),
("Can you build AI agents that use tools?","SYJ AI explores staged agent workflows with sandboxed workspace operations and explicit shell controls. Tool permissions and human review remain important boundaries."),
("Do you fine-tune language models?","SYJ-LLM documents a fine-tuning pipeline as an active development area. This page does not claim a completed commercial fine-tuning service or universal model results."),
("Are the AI projects production deployments?","They are public engineering projects at different stages, including active builds, experiments and product concepts. Each project page describes its status and limitations."),
("What information should I include in an enquiry?","Email shalimoosavi@gmail.com with the task, data sources, preferred runtime, target hardware or hosting environment and examples of expected output.")
]
}
]

def page_shell(service: dict) -> str:
    slug = service["slug"]
    canonical = BASE + "services/" + slug
    title = service["title"]
    desc = service["description"]
    faqs = service["faqs"]
    faq_schema = [{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]
    service_schema = {
        "@context":"https://schema.org","@type":"Service","name":service["name"],
        "serviceType":service["type"],"description":desc,"url":canonical,
        "provider":[{"@id":PERSON},{"@id":ORG}],
        "areaServed":[{"@type":"City","name":"Hyderabad"},{"@type":"AdministrativeArea","name":"Telangana"},{"@type":"Country","name":"India"}]
    }
    breadcrumb = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":BASE},
        {"@type":"ListItem","position":2,"name":"Services","item":BASE+"services/"},
        {"@type":"ListItem","position":3,"name":service["name"],"item":canonical}
    ]}
    sections = "".join(f"<section class='service-block'><h2>{html.escape(h)}</h2><p>{html.escape(p)}</p></section>" for h,p in service["what"])
    process = "".join(f"<li><strong>{html.escape(h)}</strong><p>{html.escape(p)}</p></li>" for h,p in service["process"])
    projects = "".join(f"<article class='card'><h3><a href='../{url}'>{html.escape(name)}</a></h3><p>{html.escape(desc)}</p></article>" for name,url,desc in service["projects"])
    faq_html = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q,a in faqs)
    related = "".join(f"<li><a href='{html.escape(other['slug'])}'>{html.escape(other['name'])}</a></li>" for other in SERVICES if other["slug"] != slug)
    if slug == "full-stack-developer-hyderabad.html":
        body = f"""<article class="service-content" data-service-layout="full-stack-architecture">
<section class="service-block"><h2>From domain model to working interface</h2><p>{html.escape(service["intro"])}</p></section>
<section class="architecture-map"><h2>The application, viewed as connected layers</h2>
<div class="architecture-step"><strong>01 / Domain and data</strong><p>Define the entities, relationships, states and invariants before deciding which screens to build. In SYJ OpenTrade Logic, the published case study describes DAG-based GRI classification, SQLAlchemy models and catalog import. Those details make the domain model a first-class design concern.</p></div>
<div class="architecture-step"><strong>02 / API and permissions</strong><p>Give each operation a clear request shape, validation rule, response and authorization boundary. OpenTrade's public page documents FastAPI, PBKDF2 password hashing, JWT and role-based access control. The lesson is not that a token alone makes an application secure; it is that identity, permission and domain rules must agree.</p></div>
<div class="architecture-step"><strong>03 / Interface and state</strong><p>Make loading, empty, invalid, saved and failed states visible. QuickStock Sync explores inventory capture, scanning, local persistence and later synchronization, which introduces a different state problem from an always-connected dashboard.</p></div>
<div class="architecture-step"><strong>04 / Operations and maintenance</strong><p>Document environment assumptions, migrations, configuration, test commands and failure handling. A system is easier to maintain when these are part of the implementation rather than tribal knowledge.</p></div></section>
<section class="service-block"><h2>What I build</h2>{sections}<h2>Integration contracts I pay attention to</h2><p>Frontend and backend should agree on field names, validation errors, authentication state, pagination and data ownership. If a workflow can be performed twice, the design should consider duplicate submissions. If data can be edited concurrently, the system should define which update wins. If the network disappears, the product should say what is saved locally and what still needs synchronization. These are practical product decisions, not framework features.</p><p>NexusIntel AI and NexusRank AI add another integration pattern: a TypeScript and Next.js interface connected to FastAPI services. Their public pages establish the technology direction, not a claim of a customer deployment or measured business outcome.</p></section>
<section class="service-block"><h2>My delivery sequence</h2><ol>{process}</ol><p>I prefer a small vertical slice that crosses the interface, API and persistence boundary over a large amount of disconnected code. It gives both sides something concrete to inspect and makes changes to assumptions cheaper.</p></section>
<section class="service-block"><h2>Project-grounded technology choices</h2><p>{html.escape(service["stack"])}</p><p>I do not force every project into one framework. A static utility, a local-first browser workflow and a multi-user API product have different runtime and maintenance needs. The repository and its constraints should drive the choice.</p></section>
<section class="service-block"><h2>Selected public engineering work</h2><p>These project pages show the implementation areas described above. They are independent public projects, not customer references.</p><div class="work-grid">{projects}</div></section>
<section class="service-block"><h2>How engagements work</h2><p>{html.escape(service["engagement"])}</p><p>Before implementation, I want a written scope, a clear owner for product decisions, access to the relevant repository and a definition of what will count as accepted work. Existing code is reviewed before assumptions are made about its condition. A prototype or investigation is named as such.</p></section>
<section class="service-block faq"><h2>Full-stack questions</h2><div class="faq-list">{faq_html}</div></section>
<section class="service-block contact"><h2>Discuss an application</h2><p>Send the workflow, current technical context and repository or reference link to <a href="mailto:{EMAIL}">{EMAIL}</a>. Hyderabad, Telangana, India is my base; remote collaboration can be discussed in the same scope-first way.</p></section>
<section class="service-block"><h2>Related engineering services</h2><ul>{related}</ul><p><a href="../services/">All services</a> · <a href="../">Home</a></p></section></article>"""
    elif slug == "blockchain-developer-hyderabad.html":
        body = f"""<article class="service-content" data-service-layout="blockchain-protocol">
<section class="service-block"><h2>Protocol engineering, not token promotion</h2><p>{html.escape(service["intro"])}</p><p>The work described here is software and protocol research. It is not investment advice, a promise of token value, an audited network claim or a representation that a research node is suitable for handling customer funds.</p></section>
<section class="protocol-map"><h2>Protocol layers that must agree</h2>
<div class="protocol-layer"><h3>Transaction validity</h3><p>Define the fields being signed, canonical serialization, public-key handling, signature verification and rejection of malformed or replayed submissions. The SAYANJALI Blockchain project documents ECDSA wallets and signed transactions as part of its engineering scope.</p></div>
<div class="protocol-layer"><h3>Block and state rules</h3><p>Specify how transactions enter a block, how links between blocks are checked and how state changes are applied. A node must not accept a state transition merely because the incoming data is syntactically valid.</p></div>
<div class="protocol-layer"><h3>Consensus and network assumptions</h3><p>The project explores proof-of-work. Difficulty, fork choice, timing, peer behaviour and adversarial conditions need explicit treatment. A proof-of-work implementation is not, by itself, evidence of safe decentralised operation or economic security.</p></div>
<div class="protocol-layer"><h3>Persistence and operator surface</h3><p>Persistent storage, API endpoints and command-line tools make the system inspectable and operable. They also create boundaries where invalid state, interrupted writes and untrusted requests must be handled.</p></div></section>
<section class="service-block"><h2>Where the current public work points</h2>{sections}<p>SYJ Logistics Fabric is a separate Go-based interoperability research project. It can be relevant when discussing distributed-system boundaries, but it is not a blockchain and should not be described as one.</p></section>
<section class="service-block"><h2>Protocol investigation workflow</h2><ol>{process}</ol><p>For changes to consensus or cryptographic handling, review should include negative cases and adversarial inputs, not only the successful path. Test results should state exactly what was exercised. Independent security review and network-scale validation remain separate activities.</p></section>
<section class="service-block"><h2>Implementation technologies in the repositories</h2><p>{html.escape(service["stack"])}</p><p>The stack varies by project. I do not combine technologies from separate repositories into a fictional single production node. The relevant language, storage layer and API framework are confirmed from the target repository before work is scoped.</p></section>
<section class="service-block"><h2>Related public projects</h2><div class="work-grid">{projects}</div><p>These links are engineering references only. The Layer-1 project is described as research and development; adjacent backend and Go interoperability projects are identified by their own scope.</p></section>
<section class="service-block"><h2>Engagement boundaries</h2><p>{html.escape(service["engagement"])}</p><p>A sensible first step may be a protocol review, a test gap assessment or one isolated implementation task. I would not imply that such a task constitutes an audit, a regulatory opinion or production readiness.</p></section>
<section class="service-block faq"><h2>Blockchain engineering questions</h2><div class="faq-list">{faq_html}</div></section>
<section class="service-block contact"><h2>Start with the protocol question</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the repository, protocol specification or failing test case. I am based in Hyderabad, Telangana, India.</p><p><a href="../services/">Compare the other engineering services</a></p></section></article>"""
    elif slug == "website-development-hyderabad.html":
        body = f"""<article class="service-content" data-service-layout="website-content-system">
<section class="service-block"><h2>A website is an information system</h2><p>{html.escape(service["intro"])}</p></section>
<section class="website-brief"><h2>Four questions before a page is designed</h2>
<div><strong>Who is arriving?</strong><p>Understand the audience and what they already know. Navigation and page depth should reflect the questions visitors actually bring.</p></div>
<div><strong>What must they understand?</strong><p>Choose the central message, supporting proof and next action. Do not hide the important information behind decorative effects or vague claims.</p></div>
<div><strong>What evidence can be published?</strong><p>Use real project descriptions, working links and supplied facts. If a product is an open-source project in development or an early architecture study, say so directly.</p></div>
<div><strong>What happens after launch?</strong><p>Consider ownership of content, repository access, hosting, updates, forms and any integrations. A static site and a data-backed web application have different operating requirements.</p></div></section>
<section class="service-block"><h2>Content structure and front-end behaviour</h2>{sections}<p>QuickStock Sync is useful evidence of a web interface where the workflow itself matters: capture, scanning, local persistence and synchronization. The public project describes an offline-first direction, not a delivered customer inventory system. That distinction affects what can honestly be promised about browser support, data durability and synchronization.</p><p>For a content-led site, the priorities are different: a clear heading hierarchy, readable page structure, responsive layout, descriptive links, meaningful image alternatives and a predictable contact path. Both categories benefit from simple, inspectable markup.</p></section>
<section class="service-block"><h2>Publishing and discoverability</h2><p>The portfolio demonstrates semantic HTML, unique titles and descriptions, canonical URLs, Open Graph and Twitter metadata, JSON-LD, internal links and sitemap generation. These are implementation details that help pages describe themselves consistently. They do not guarantee search rankings, rich results or traffic.</p><p>For multi-page sites, internal links should connect related subjects without creating circular or misleading navigation. Canonical URLs should point to the intended public page. Sitemap entries should correspond to real, indexable pages. Images should use the supplied assets in their original intended role, with accurate dimensions and alternative text.</p></section>
<section class="service-block"><h2>Website build and release checklist</h2><ol>{process}</ol><ul><li>Page list and content ownership agreed.</li><li>Navigation and responsive behaviour reviewed.</li><li>Internal links and contact actions checked.</li><li>Metadata, canonical and structured data validated.</li><li>Deployment target and source ownership documented.</li></ul></section>
<section class="service-block"><h2>Tools evidenced by public work</h2><p>{html.escape(service["stack"])}</p><p>DevXchange is an early marketplace architecture study. Its public page identifies an empty repository and an early design stage. It is therefore useful as an example of technology planning, not as proof of a completed marketplace.</p></section>
<section class="service-block"><h2>Website-related project references</h2><div class="work-grid">{projects}</div></section>
<section class="service-block"><h2>How a website engagement is scoped</h2><p>{html.escape(service["engagement"])}</p><p>The initial conversation should identify the page count, content readiness, asset ownership, integrations, hosting and who approves copy. I do not invent customer reviews, client logos, analytics results or ranking claims to fill gaps in a brief.</p></section>
<section class="service-block faq"><h2>Website development questions</h2><div class="faq-list">{faq_html}</div></section>
<section class="service-block contact"><h2>Plan the site before the build</h2><p>Send the current website or reference, page requirements and content status to <a href="mailto:{EMAIL}">{EMAIL}</a>. I am based in Hyderabad, Telangana, India.</p><p><a href="../services/">Explore the other services</a></p></section></article>"""
    else:
        body = f"""<article class="service-content" data-service-layout="ai-engineering-systems">
<section class="service-block"><h2>AI engineering across runtime, workflow and product</h2><p>{html.escape(service["intro"])}</p></section>
<section class="ai-system-map"><h2>Three engineering surfaces</h2>
<div class="ai-surface"><span>01 / Runtime</span><h3>Run the model where the constraints are</h3><p>SYJ-LLM explores C++17, llama.cpp and GGUF for local inference, model registry and memory-aware loading. SYJ EdgeMind explores an offline-first direction for constrained ARM64 environments. Hardware, model size, memory, quantization and startup behaviour influence the architecture. The project status and unfinished components must be stated rather than assumed.</p></div>
<div class="ai-surface"><span>02 / Orchestration</span><h3>Give tools explicit boundaries</h3><p>SYJ AI explores a staged software-engineering workflow using local Ollama models, sandboxed workspace operations and explicit shell controls. An agent should have only the tools and permissions needed for its task. Generated changes need validation and human review; a tool-using loop is not a guarantee of correctness.</p></div>
<div class="ai-surface"><span>03 / Application</span><h3>Make model output useful to a person</h3><p>SYJ Scholar AI explores document extraction, summaries, notes, flashcards and quizzes. SYJ AI Arena explores multi-agent debate with specialised roles and an independent judge. NexusIntel AI represents a business-intelligence product direction. Each application has a different data flow and evaluation question.</p></div></section>
<section class="service-block"><h2>What I build and investigate</h2>{sections}<p>These repositories are not one unified deployed platform. They are distinct public engineering projects at different stages: runtime work, workflow experiments and product concepts. A useful engagement begins by selecting one of those problem classes rather than combining them into a broad promise of “AI automation”.</p></section>
<section class="service-block"><h2>How I approach an AI system</h2><ol>{process}</ol><p>Evaluation should be designed around representative inputs and failure cases. For retrieval or document workflows, test extraction quality and source traceability. For agents, test tool permissions, malformed tool output, loops and refusal paths. For local runtimes, measure behaviour on the actual target hardware. A demo on one machine does not establish performance on every device.</p></section>
<section class="service-block"><h2>Project-specific technology, not a fictional universal stack</h2><p>{html.escape(service["stack"])}</p><p>llama.cpp and GGUF belong to the local runtime projects; Ollama appears in the agent, study and debate experiments; FastAPI and Next.js appear in the application architecture. The stack is selected only after the model, data, hardware and operating constraints are understood.</p></section>
<section class="service-block"><h2>Public AI engineering references</h2><div class="work-grid">{projects}</div><p>Each linked page describes its own scope and current status. Open-source projects in development and experiments are not represented as customer deployments or measured commercial outcomes.</p></section>
<section class="service-block"><h2>Engagement scope and safeguards</h2><p>{html.escape(service["engagement"])}</p><p>Before work begins, agree which data may be processed, whether inference must remain local, what tools the system may call, which actions require approval and how outputs will be evaluated. Model choice alone does not answer those operational questions.</p></section>
<section class="service-block faq"><h2>AI engineering questions</h2><div class="faq-list">{faq_html}</div></section>
<section class="service-block contact"><h2>Describe the AI task</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with example inputs, expected outputs, data constraints and target hardware or hosting. I am based in Hyderabad, Telangana, India.</p><p><a href="../services/">See all engineering services</a></p></section></article>"""
    content = f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<meta name="author" content="Syed Ali Hasan Moosavi">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="theme-color" content="#060807">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/img/brand/favicon.ico" sizes="any">
<link rel="icon" href="../assets/img/brand/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../assets/img/brand/apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:image" content="{BASE}assets/img/og/home.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="Syed Ali Hasan Moosavi — Moosavi Lab">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title, quote=True)}">
<meta name="twitter:description" content="{html.escape(desc, quote=True)}">
<meta name="twitter:image" content="{BASE}assets/img/og/home.png">
<link rel="stylesheet" href="../assets/css/styles.css">
<link rel="stylesheet" href="../assets/css/case.css">
</head>
<body><a class="skip" href="#main">Skip to content</a><div class="cursor-glow" aria-hidden="true"></div>
<header class="nav" id="site-header"><a class="brand" href="../"><span class="brand-mark">SYJ</span><span>MOOSAVI<span class="muted">/LAB</span></span></a><button class="menu" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="site-navigation"><span></span><span></span></button><nav class="nav-links" id="site-navigation" aria-label="Primary navigation"><a href="../#work">Work</a><a href="../#system">System</a><a href="../#about">About</a><a href="../about.html">Story</a><a href="../services/">Services</a><a href="../#lab">Lab</a><a href="../#contact">Contact</a></nav><a class="nav-cta" href="https://github.com/SHalimoosavi" target="_blank" rel="noopener noreferrer">GitHub ↗</a></header>
<main id="main" class="wrap section case">
<div class="breadcrumbs"><a href="../">Home</a> / <a href="../services/">Services</a> / <span>{html.escape(service["name"])}</span></div>
<div class="case-hero reveal"><p class="kicker">SERVICES / HYDERABAD, TELANGANA, INDIA</p><h1>{html.escape(service["name"])} in Hyderabad</h1><p class="lede">{html.escape(service["answer"])}</p></div>
{body}
</main>
<footer><div><strong>SYJ / MOOSAVI LAB</strong><span>Technical founder portfolio · Hyderabad, Telangana, India</span></div><nav><a href="../">Home</a><a href="../services/">Services</a><a href="../about.html">Founder story</a><a href="https://github.com/SHalimoosavi" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://www.linkedin.com/in/syed-ali-hasan-moosavi/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="https://x.com/SHAliMoosavi" target="_blank" rel="noopener noreferrer">X</a></nav><small>© 2026 Syed Ali Hasan Moosavi · SAYANJALI NEXUS PRIVATE LIMITED</small></footer>
<script type="application/ld+json">{json.dumps(service_schema, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(breadcrumb, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":faq_schema},ensure_ascii=False)}</script>
<script src="../assets/js/app.js" defer></script></body></html>"""
    return content

def services_index() -> str:
    canonical = BASE + "services/index.html"
    cards = "".join(f"<article class='card'><p class='kicker'>SERVICE / 0{i}</p><h2><a href='{s['slug']}'>{html.escape(s['name'])}</a></h2><p>{html.escape(s['description'])}</p><a href='{s['slug']}'>Explore this service ↗</a></article>" for i,s in enumerate(SERVICES,1))
    return f"""<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Engineering Services in Hyderabad | Moosavi Lab</title>
<meta name="description" content="Explore full-stack, blockchain, website and AI engineering services grounded in Syed Ali Hasan Moosavi's public projects.">
<meta name="author" content="Syed Ali Hasan Moosavi"><meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#060807"><link rel="canonical" href="{canonical}">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml"><link rel="icon" href="../assets/img/brand/favicon.ico" sizes="any"><link rel="icon" href="../assets/img/brand/favicon-32.png" type="image/png" sizes="32x32"><link rel="apple-touch-icon" href="../assets/img/brand/apple-touch-icon.png"><link rel="manifest" href="../site.webmanifest">
<meta property="og:type" content="website"><meta property="og:locale" content="en_IN"><meta property="og:url" content="{canonical}"><meta property="og:title" content="Engineering Services in Hyderabad | Moosavi Lab"><meta property="og:description" content="Full-stack, blockchain, website and AI engineering grounded in public project evidence."><meta property="og:image" content="{BASE}assets/img/og/home.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Engineering Services in Hyderabad | Moosavi Lab"><meta name="twitter:description" content="Full-stack, blockchain, website and AI engineering grounded in public project evidence."><meta name="twitter:image" content="{BASE}assets/img/og/home.png"><link rel="stylesheet" href="../assets/css/styles.css"><link rel="stylesheet" href="../assets/css/case.css"></head>
<body><a class="skip" href="#main">Skip to content</a><header class="nav" id="site-header"><a class="brand" href="../"><span class="brand-mark">SYJ</span><span>MOOSAVI<span class="muted">/LAB</span></span></a><button class="menu" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="site-navigation"><span></span><span></span></button><nav class="nav-links" id="site-navigation" aria-label="Primary navigation"><a href="../#work">Work</a><a href="../#system">System</a><a href="../#about">About</a><a href="../about.html">Story</a><a href="./" aria-current="page">Services</a><a href="../#lab">Lab</a><a href="../#contact">Contact</a></nav><a class="nav-cta" href="https://github.com/SHalimoosavi" target="_blank" rel="noopener noreferrer">GitHub ↗</a></header>
<main id="main" class="wrap section case"><div class="breadcrumbs"><a href="../">Home</a> / <span>Services</span></div><section class="case-hero"><p class="kicker">SERVICES / HYDERABAD, TELANGANA, INDIA</p><h1>Engineering services</h1><p class="lede">I work across full-stack software, blockchain systems, websites and AI engineering. The services below are grounded in public repositories and project pages, with prototypes and research clearly distinguished from completed work. Every engagement begins with a defined problem, technical context and an agreed scope.</p></section><section class="section"><div class="work-grid">{cards}</div></section><section class="section contact"><h2>Start with the problem.</h2><p>Email the technical context and what you want to evaluate. No fixed price or delivery promise is implied before scope review.</p><a class="button primary" href="mailto:{EMAIL}">Email {EMAIL}</a></section></main>
<footer><div><strong>SYJ / MOOSAVI LAB</strong><span>Technical founder portfolio · Hyderabad, Telangana, India</span></div><nav><a href="../">Home</a><a href="./" aria-current="page">Services</a><a href="../about.html">Founder story</a><a href="https://github.com/SHalimoosavi" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://www.linkedin.com/in/syed-ali-hasan-moosavi/" target="_blank" rel="noopener noreferrer">LinkedIn</a></nav><small>© 2026 Syed Ali Hasan Moosavi · SAYANJALI NEXUS PRIVATE LIMITED</small></footer></body></html>"""

def add_services_navigation(path: Path, content: str) -> str:
    depth = len(path.parent.parts)
    prefix = "../" * depth
    nav = re.search(r'(<nav\b[^>]*id=["\']site-navigation["\'][^>]*>)(.*?)(</nav>)', content, re.I | re.S)
    if nav and not re.search(r'>\s*Services\s*</a>', nav.group(2), re.I):
        inner = nav.group(2) + f'<a href="{prefix}services/">Services</a>'
        content = content[:nav.start()] + nav.group(1) + inner + nav.group(3) + content[nav.end():]
    elif path.name == "404.html" and 'id="site-navigation"' not in content:
        header = f'<header class="nav" id="site-header"><a class="brand" href="{prefix}">MOOSAVI/LAB</a><nav class="nav-links" id="site-navigation" aria-label="Primary navigation"><a href="{prefix}">Home</a><a href="{prefix}services/">Services</a></nav></header>'
        content = content.replace("<main", header + "<main", 1)
    footer = re.search(r'<footer\b.*?</footer>', content, re.I | re.S)
    if footer:
        block = footer.group(0)
        navf = re.search(r'(<nav\b[^>]*>)(.*?)(</nav>)', block, re.I | re.S)
        if navf and not re.search(r'>\s*Services\s*</a>', navf.group(2), re.I):
            inner = navf.group(2) + f'<a href="{prefix}services/">Services</a>'
            block = block[:navf.start()] + navf.group(1) + inner + navf.group(3) + block[navf.end():]
            content = content[:footer.start()] + block + content[footer.end():]
        elif not navf and not re.search(r'>\s*Services\s*</a>', block, re.I):
            block = block.replace("</footer>", f'<nav><a href="{prefix}services/">Services</a></nav></footer>')
            content = content[:footer.start()] + block + content[footer.end():]
    elif path.name == "404.html":
        content = content.replace("</body>", f'<footer><nav><a href="{prefix}">Home</a><a href="{prefix}services/">Services</a></nav></footer></body>')
    return content

def main() -> None:
    service_dir = Path("services")
    service_dir.mkdir(exist_ok=True)
    for service in SERVICES:
        (service_dir / service["slug"]).write_text(page_shell(service), encoding="utf-8")
    (service_dir / "index.html").write_text(services_index(), encoding="utf-8")

    home = Path("index.html")
    content = home.read_text(encoding="utf-8")
    if 'id="services"' not in content:
        section = """<section id="services" class="wrap section"><div class="section-head reveal"><div><p class="kicker">01A / ENGINEERING SERVICES</p><h2>From architecture<br><em>to working software.</em></h2></div><p>Explore full-stack, blockchain, website and AI engineering areas, each linked to public project evidence and an honest scope boundary.</p></div><div class="work-grid"><article class="card"><h3><a href="services/full-stack-developer-hyderabad.html">Full-stack development</a></h3><p>Interfaces, APIs, data models and application workflows.</p></article><article class="card"><h3><a href="services/blockchain-developer-hyderabad.html">Blockchain development</a></h3><p>Protocol, transaction, persistence and node tooling research.</p></article><article class="card"><h3><a href="services/website-development-hyderabad.html">Website development</a></h3><p>Responsive websites and product interfaces.</p></article><article class="card"><h3><a href="services/ai-engineer-hyderabad.html">AI engineering</a></h3><p>Local LLM runtimes, agent workflows and AI product concepts.</p></article></div><p class="more"><a href="services/">View all engineering services ↗</a></p></section>"""
        content = content.replace('<section id="work"', section + '\n<section id="work"', 1)
    home.write_text(content, encoding="utf-8")

    for path in sorted(Path(".").rglob("*.html")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        text = add_services_navigation(path, text)
        path.write_text(text, encoding="utf-8")

    for service in SERVICES:
        page = (service_dir / service["slug"]).read_text(encoding="utf-8")
        visible = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", " ", page, flags=re.I | re.S)
        visible = html.unescape(re.sub(r"<[^>]+>", " ", visible))
        words = re.findall(r"\b[\w’'-]+\b", visible)
        if len(words) < 600:
            raise SystemExit(f"{service['slug']} has only {len(words)} visible words; minimum is 600")
        title = re.search(r"<title>(.*?)</title>", page, re.I | re.S)
        desc = re.search(r'<meta name="description" content="([^"]*)"', page, re.I)
        assert title and len(html.unescape(title.group(1))) < 60, f"{service['slug']}: title must be under 60 characters"
        assert desc and len(html.unescape(desc.group(1))) < 155, f"{service['slug']}: description must be under 155 characters"
        assert f'<link rel="canonical" href="{BASE}services/{service["slug"]}">' in page
        assert f'<meta property="og:image" content="{BASE}assets/img/og/home.png">' in page
        assert f'<meta name="twitter:image" content="{BASE}assets/img/og/home.png">' in page
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
        graphs = [json.loads(block) for block in blocks]
        service_nodes = [node for node in graphs if node.get("@type") == "Service"]
        assert len(service_nodes) == 1, f"{service['slug']}: Service schema missing"
        provider = service_nodes[0].get("provider", [])
        assert {x.get("@id") for x in provider} == {PERSON, ORG}, f"{service['slug']}: provider entities mismatch"
        assert len([node for node in graphs if node.get("@type") == "BreadcrumbList"]) == 1
        faq_nodes = [node for node in graphs if node.get("@type") == "FAQPage"]
        assert len(faq_nodes) == 1 and len(faq_nodes[0].get("mainEntity", [])) == 5
        visible_questions = re.findall(r"<summary>(.*?)</summary>", page, re.S)
        schema_questions = [node["name"] for node in faq_nodes[0]["mainEntity"]]
        assert [html.unescape(re.sub(r"<[^>]+>", "", q)) for q in visible_questions] == schema_questions
    print("Generated Services overview and four 600+ word service pages; metadata, schema and FAQ checks passed; added Services navigation/footer links.")
if __name__ == "__main__":
    main()
