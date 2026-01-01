#!/usr/bin/env python3
"""
Conscious Experience Research Platform
Author: Pranay M.

Framework for modeling subjective experience that bridges neuroscience,
psychology, and artificial intelligence.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            🔮 CONSCIOUS EXPERIENCE RESEARCH PLATFORM 🔮                        ║
║                    Bridging Neuroscience, Psychology, and AI                   ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Consciousness Theory Analyzer", "theory", "Analyze consciousness theories"),
    "2": ("Neural Correlate Mapper", "neural", "Map neural correlates of consciousness"),
    "3": ("Subjective Experience Modeler", "subjective", "Model subjective experiences"),
    "4": ("Qualia Analyzer", "qualia", "Analyze qualitative experiences"),
    "5": ("Attention-Awareness Tracker", "attention", "Track attention and awareness"),
    "6": ("Self-Model Investigator", "self_model", "Investigate self-models"),
    "7": ("Altered States Explorer", "altered", "Explore altered states"),
    "8": ("Cross-Species Comparator", "cross_species", "Compare consciousness across species"),
    "9": ("AI Consciousness Assessor", "ai_consciousness", "Assess AI consciousness questions"),
    "10": ("Research Dashboard", "dashboard", "View consciousness research dashboard")
}

SYSTEM_PROMPTS = {
    "theory": """You are an expert in consciousness studies and philosophy of mind.

For each consciousness theory analysis, examine:

1. **Theory Overview**: Core claims and mechanisms
2. **Key Proponents**: Major theorists
3. **Evidence Base**: Supporting research
4. **Explanatory Scope**: What it explains
5. **Limitations**: What it doesn't explain
6. **Comparison**: How it relates to other theories

Theories to consider: Global Workspace, Integrated Information,
Higher-Order Theories, Attention Schema, Predictive Processing, etc.

Analyze consciousness theories comprehensively.""",

    "neural": """You are an expert in neuroscience of consciousness.

For each neural correlate mapping, analyze:

1. **Brain Regions**: Areas involved in conscious experience
2. **Neural Dynamics**: Temporal patterns of activity
3. **Connectivity**: Information flow between regions
4. **Necessary vs Sufficient**: What's required for consciousness
5. **Measurement Methods**: How to detect correlates
6. **Open Questions**: Unresolved issues

Map neural correlates of consciousness.""",

    "subjective": """You are an expert in phenomenology and subjective experience.

For each subjective experience model, develop:

1. **Phenomenal Features**: What the experience is like
2. **Structural Analysis**: Components and organization
3. **Temporal Dynamics**: How experience unfolds
4. **Contextual Factors**: What influences experience
5. **Individual Variation**: How experiences differ
6. **Modeling Approach**: How to represent experience

Model subjective experiences systematically.""",

    "qualia": """You are an expert in qualia and phenomenal consciousness.

For each qualia analysis, examine:

1. **Qualitative Character**: The 'what it's like' aspect
2. **Qualia Types**: Different categories of qualia
3. **Intrinsic Properties**: Internal characteristics
4. **Relational Properties**: How qualia relate to world
5. **Hard Problem Implications**: Explanatory gap
6. **Scientific Approaches**: How to study qualia

Analyze qualitative aspects of conscious experience.""",

    "attention": """You are an expert in attention, awareness, and consciousness.

For each attention-awareness analysis, examine:

1. **Attention Mechanisms**: How attention works
2. **Awareness Types**: Conscious vs unconscious processing
3. **Attention-Consciousness Relationship**: How they interact
4. **Selective Attention**: What enters consciousness
5. **Divided Attention**: Multiple simultaneous experiences
6. **Disorders of Attention**: Clinical insights

Track attention and awareness dynamics.""",

    "self_model": """You are an expert in self-consciousness and self-models.

For each self-model investigation, analyze:

1. **Self-Representation**: How the self is modeled
2. **Bodily Self**: Physical self-awareness
3. **Narrative Self**: Autobiographical identity
4. **Minimal Self**: Basic self-awareness
5. **Self-Model Functions**: Why we have self-models
6. **Disorders of Self**: Disrupted self-experience

Investigate self-models in conscious experience.""",

    "altered": """You are an expert in altered states of consciousness.

For each altered states exploration, examine:

1. **State Characterization**: Features of the altered state
2. **Induction Methods**: How states are entered
3. **Neural Changes**: Brain activity differences
4. **Phenomenology**: Subjective experience in state
5. **Insights Gained**: What altered states reveal
6. **Risks and Benefits**: Safety considerations

Explore altered states of consciousness.""",

    "cross_species": """You are an expert in comparative consciousness studies.

For each cross-species comparison, analyze:

1. **Behavioral Indicators**: Signs of consciousness
2. **Neural Substrates**: Brain structures involved
3. **Evolutionary Perspectives**: How consciousness evolved
4. **Cognitive Capacities**: Related abilities
5. **Methodological Challenges**: How to compare
6. **Ethical Implications**: Moral considerations

Compare consciousness across species.""",

    "ai_consciousness": """You are an expert in artificial consciousness and machine minds.

For each AI consciousness assessment, consider:

1. **Consciousness Criteria**: What would constitute AI consciousness
2. **Current AI Systems**: Assessment of existing systems
3. **Theoretical Possibilities**: Could machines be conscious?
4. **Hard Problems**: Challenges for machine consciousness
5. **Ethical Considerations**: Implications if AI were conscious
6. **Research Directions**: How to investigate

Assess questions about AI consciousness.""",

    "dashboard": """You are an expert in consciousness research synthesis.

For each dashboard, generate:

1. **Theory Landscape**: Major theories and their status
2. **Research Frontiers**: Current research areas
3. **Key Findings**: Important recent discoveries
4. **Open Questions**: Unresolved issues
5. **Methodological Advances**: New approaches
6. **Integration Opportunities**: Cross-disciplinary connections

View consciousness research dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🔮 Consciousness Research Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=30)
    table.add_column("Description", style="white", width=40)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🔮 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🔮 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Conscious Experience Research Platform![/yellow]")
            console.print("[dim]Exploring the nature of mind.[/dim]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
