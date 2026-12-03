

\<div dir="ltr" align="left">

\<h1>SuperPower (\<code>/superpower\</code>)\</h1>

\<p>
A prompt engineering skill and plugin for creating, upgrading, compressing, and chaining prompts across ChatGPT, APIs, coding tools, image and video generation, research, and AI agents.
\</p>

\<p>
For the Persian documentation, see \<a href="README.md">README.md\</a>. For release history, see \<a href="CHANGELOG.md">CHANGELOG.md\</a>.
\</p>

\<p>
\<strong>Goal:\</strong> Transform raw requests and lengthy prompts into precise, executable, tool-aware prompts with \<strong>minimal input and output token consumption\</strong> — simply by starting your request with \<code>/superpower\</code>.
\</p>

\<h2>Installation \&amp; Usage\</h2>

\<ul>
\<li>
\<strong>ChatGPT Skill:\</strong>
Load the \<code>skills/superpower\</code> directory as a Skill and invoke it in chat using \<code>/superpower\</code>.
\</li>
\<li>
\<strong>Custom Instructions (fastest ChatGPT setup):\</strong>
Paste the ready-to-use instructions from \<code>presets/custom-instructions.md\</code> into \<em>Personalization → Custom Instructions\</em>. Then activate it by starting your request with \<code>/superpower\</code>.
\</li>
\<li>
\<strong>Custom GPT or ChatGPT Projects:\</strong>
Use the prepared instructions in \<code>presets/custom-gpt.md\</code> or \<code>presets/chatgpt-projects.md\</code>.
\</li>
\<li>
\<strong>Local Plugin / Marketplace:\</strong>
Place the repository alongside your marketplace configuration under the name \<code>SuperPower\</code>, then configure \<code>marketplace.example.json\</code>.
\</li>
\</ul>

\<h2>Project Structure\</h2>

\<ul> \<li>\<code>skills/superpower/SKILL.md\</code>: Core instructions, \<code>/superpower\</code> command, quality principles, and compression workflow.\</li> \<li>\<code>skills/superpower/references/token-optimization.md\</code>: Input/output token reduction, bilingual efficiency, and prompt caching strategies.\</li> \<li>\<code>skills/superpower/references/tool-routing.md\</code>: Lightweight tool selection and execution-level routing.\</li> \<li>\<code>skills/superpower/references/templates.md\</code>: Quick-selection guide and 9 modular templates, including ultra-compact prompts and Prompt Chaining.\</li> \<li>\<code>skills/superpower/references/patterns.md\</code>: Common mistakes, token-waste patterns, and optimization techniques.\</li> \<li>\<code>skills/superpower/references/examples.md\</code>: Practical before-and-after examples.\</li> \<li>\<code>presets/\</code>: Ready-to-use configurations for Custom Instructions, Custom GPTs, and Projects.\</li> \<li>\<code>evals/prompt-evals.json\</code>: Behavioral test scenarios for quality and safety evaluation.\</li> \<li>\<code>docs/\</code>: Dark, interactive RTL preview with prompt comparison and analysis tools.\</li> \<li>\<code>scripts/validate.py\</code>: Validates files, skill size budgets, preset character limits, and web assets.\</li> \</ul>

\<h2>Core Principles\</h2>

\<ul>
\<li>\<strong>Maximum quality, minimum tokens:\</strong> Remove filler and redundant constraints while controlling output verbosity through techniques such as \<code>no preamble\</code>, \<code>delta-only\</code>, and \<code>length cap\</code>.\</li>
\<li>\<strong>Minimal questioning:\</strong> Ask only when missing information would materially change the result.\</li>
\<li>\<strong>No guessing:\</strong> Never fabricate model names, capabilities, parameters, or API identifiers.\</li>
\<li>\<strong>Smart task decomposition:\</strong> Use Prompt Chaining for complex, multi-stage tasks instead of overloading a single prompt.\</li>
\<li>\<strong>Security and precision:\</strong> Separate data from instructions, protect credentials, and define clear success criteria.\</li>
\</ul>

\<h2>License\</h2>

\<p>
Released under the \<strong>MIT License\</strong>, subject to the attribution and conditions in \<a href="LICENSE">LICENSE\</a>.
\</p>

\<p>
Base project: \<a href="[https://github.com/nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master)">Nidhin Joseph Nelson / prompt-master\</a>.
\</p>

\</div>

