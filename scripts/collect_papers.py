#!/usr/bin/env python3
"""Collect recent arXiv papers for Daily RUA."""

import argparse
import re
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import escape, unescape
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "papers"
README = ROOT / "README.md"
LATEST_LIMIT = 10
LATEST_START = "<!-- daily-rua:latest:start -->"
LATEST_END = "<!-- daily-rua:latest:end -->"
TRACK_LABELS = {
    "training": ("training", "Robot LLM Training"),
    "benchmarks-and-data": ("benchmarks", "Benchmarks"),
    "efficiency": ("efficiency", "Efficiency & Latency"),
    "code-world-model": ("code-world-model", "Memory & Code World Models"),
}
PAPER_ROW = re.compile(r"^\| \d{4}-\d{2}-\d{2} \|")
ARXIV_API = "https://export.arxiv.org/api/query"
ARXIV_RSS = "https://rss.arxiv.org/rss/cs.RO+cs.AI+cs.CV+cs.CL+cs.SE"
ATOM = "{http://www.w3.org/2005/Atom}"
OPENSEARCH = "{http://a9.com/-/spec/opensearch/1.1/}"
ANNOUNCE_TYPE = "{http://arxiv.org/schemas/atom}announce_type"
PAGE_SIZE = 100
START = "<!-- daily-rua:auto:start -->"
END = "<!-- daily-rua:auto:end -->"
TABLE_HEAD = "| Date | Paper | Tags | Matched signals |\n| --- | --- | --- | --- |"
ARXIV_ID = re.compile(r"https?://arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v\d+)?\b")
QUERY = (
    '((cat:cs.RO OR cat:cs.AI OR cat:cs.CV) AND '
    '(abs:"robot-use agent" OR abs:"robot use agent" OR ti:"robot use" OR '
    'ti:"robot agent" OR ti:"robot control" OR ti:"embodied agent" OR '
    'ti:"agentic robotics" OR ti:"robotic harness" OR ti:"robotic harnesses" OR '
    '((ti:benchmark OR ti:benchmarking OR ti:testbed OR ti:exam) AND '
    '(abs:"robot agents" OR abs:"robotic agents" OR abs:"coding agents" OR '
    'abs:"VLM agents" OR abs:"agentic robot control" OR abs:"robot-use interface")))) OR '
    '((cat:cs.RO OR cat:cs.AI OR cat:cs.CV OR cat:cs.LG OR cat:cs.GR) AND '
    '(ti:"code world model" OR abs:"code world model" OR ti:"code world models" OR '
    'abs:"code world models" OR abs:"world model as code" OR abs:"code-based world model" OR '
    'abs:"programmatic world model" OR abs:"executable world model" OR '
    'abs:"executable scene program" OR abs:"executable 3D code" OR '
    '(abs:"world model" AND (abs:"scene code" OR abs:"executable code")))) OR '
    '((cat:cs.CL OR cat:cs.AI OR cat:cs.CV OR cat:cs.SE OR cat:cs.LG OR cat:cs.IR OR cat:cs.RO) AND '
    '(abs:"spatial memory" OR ti:"spatial memory" OR abs:"persistent scene graph" OR '
    'abs:"spatial memories" OR abs:"scene graph memory" OR abs:"persistent spatial state" OR '
    'abs:"persistent map" OR '
    '((ti:memory OR ti:memories OR abs:memory) AND (abs:"object locations" OR abs:"spatial relations" OR '
    'abs:"scene graph" OR abs:"topological map" OR abs:"scene program" OR abs:"spatial database" OR '
    'abs:MLLM OR abs:MLLMs OR abs:VLM OR abs:VLMs OR abs:multimodal OR abs:"vision-language"))))'
)
MEMORY_LABELS = {"LLM Agent", "Native MLLM", "Code Memory", "World Memory"}
AGENT_MEMORY = re.compile(
    r"\b(?:agentic memor(?:y|ies)|agent memor(?:y|ies)|(?:llms?\)?|language(?: model)?|coding|"
    r"vlms?\)?|mllms?\)?)(?:[- ]based|[- ]powered)?[- ]agents?|agents? (?:based on|using|with) llms?)\b"
)
SPATIAL_STATE = re.compile(
    r"\b(?:(?:spatial|scene|place|map|3d|object[- ]location|scene[- ]graph) memor(?:y|ies)|"
    r"spatial (?:state|relation(?:ship)?s?|layouts?|maps?|databases?|knowledge)|scene (?:graphs?|layouts?|programs?|state)|"
    r"(?:semantic|topological|occupancy|metric|3d) maps?|object (?:locations?|positions?|poses?|permanence)|"
    r"room layouts?|route connectivity|landmark locations?|where objects (?:are|were)|persistent maps?)\b"
)
CODE_MEMORY = re.compile(
    r"\b(?:memory as code|code as (?:spatial )?memory|scene programs?|(?:scene|map|spatial state) as code|"
    r"(?:spatial memory|scene graphs?|object locations?) (?:represented |encoded |stored )?(?:as|in) (?:python|code)|"
    r"(?:code[- ]based|programmatic|executable|programmable|queryable|python|sql) "
    r"(?:spatial |3d )?(?:memor(?:y|ies)|maps?|scene graphs?|scene representations?|scene models?)|"
    r"(?:map|scene graph|spatial memory) apis?|spatial databases?|(?:python|sql) queries)\b"
)
MULTIMODAL = re.compile(r"\b(?:mllms?|vlms?|(?:multimodal|vision[- ]language|video)(?: large)?(?: language)? models?)\b")
INTERNAL_MEMORY = re.compile(
    r"\b(?:(?:native|latent|recurrent|internal|intrinsic|built[- ]in|in[- ]model) (?:\w+ ){0,2}memor(?:y|ies)|"
    r"memory (?:tokens?|slots?|embeddings?|cells?)|recurrent (?:hidden )?states?|visual kv caches?)\b"
)
RESOURCE_MEMORY = re.compile(
    r"\b(?:(?:gpu|device|peak|shared|on[- ]chip) memory|memory[- ](?:efficient\w*|"
    r"bound|consumption|footprint|bandwidth|usage|overhead|costs?|savings?|requirements?))\b"
)
MEMORY_TOPIC = re.compile(
    r"\b(?:(?:agentic|agent|episodic|semantic|procedural|visual|latent|persistent|external|"
    r"long[- ]term|native|recurrent|spatial|3d|scene|place|scene[- ]graph|object[- ]location) memor(?:y|ies)|"
    r"memory (?:as code|systems?|management|consolidation|organization|tokens?|slots?|banks?)|"
    r"code as memory|persistent (?:spatial state|scene graphs?|maps?))\b"
)
CODE_WORLD = re.compile(
    r"\b(?:(?:code(?:[- ](?:based|conditioned))?|executable|programmatic)[- ]world models?"
    r"|world models? as code|code as (?:a )?world model|executable (?:3d )?scene (?:programs?|code))\b"
)
WORLD_REPRESENTATION = re.compile(
    r"\b(?:executable (?:3d )?code|scene (?:code|programs?))\b"
)
WORLD_FOCUS = {
    "Memory": r"\b(?:memor(?:y|ies)|revisit\w*|persistent (?:world |scene |object )?(?:state|memory|identity|consequences)|object permanence|spatial consistency)\b",
    "Navigation": r"\b(?:navigat\w*|vln|path planning|route planning)\b",
    "Loco-Manipulation": r"\b(?:loco[- ]?manipulat\w*|mobile manipulation|mobile manipulators?)\b",
}
TOPICS = {
    "training": {
        "Post-training": r"\b(?:post[- ]train\w*|fine[- ]tun\w*|sft)\b",
        "Robot-use RL": r"\b(?:robot[- ]use rl|robot[- ]use reinforcement learning|online rl|reinforcement learning)\b",
    },
    "benchmarks-and-data": {
        "Benchmark": r"\b(?:benchmark(?:s|ing)?|testbed|evaluation protocol)\b",
        "Data curation": r"\b(?:data (?:curation|generation|pipeline|collection)|demonstration(?:s)? (?:generation|collection)|generat\w* (?:robot )?data|synthetic demonstrations|expert traces|rollout data|dataset generation)\b",
    },
    "efficiency": {
        "Latency or throughput": r"\b(?:latenc\w*|sub[- ]second|tokens per second|wall[- ]clock|task (?:completion )?time|time cost|speculat\w*|action queues?)\b",
        "Efficient execution": r"\b(?:asynchronous|real[- ]time|accelerator|inference (?:speed|cost)|efficient robot control)\b",
    },
}
RUA = r"\b(?:robot(?:ic)?[- ]use agents?|robot[- ]use benchmark|agentic robotics|robot[- ]use reinforcement learning)\b"
COMPARISON = r"\b(?:outperform\w*|surpass\w*|compar(?:e[ds]?|ing) (?:to|with)|against|than|relative to|baselines?)\b"
PHYSICAL = r"\b(?:robot\w*|manipulat\w*|end[- ]effector|bimanual|real[- ]world execution|embodied (?:agents?|tasks?))\b"
BENCHMARK_TITLE = r"\b(?:benchmark(?:s|ing)?|testbed|exam)\b"
BENCHMARK_EXECUTION = r"\b(?:physical (?:execution|interaction)|manipulation tasks?|robot actions?)\b"
MODEL_EXECUTION = r"\b(?:acting as policies|execution feedback|metric[- ]grounded execution|closed[- ]loop)\b"
MODEL = r"\b(?:llms?|vlms?|mllms?|(?:large |vision[- ]|multimodal )+language models?|reasoning models?|coding agents?)\b"
AGENT = r"\b(?:robot(?:ic)? agents?|embodied agents?|agentic (?:harness\w*|manipulation|robots?)|coding agents?|vlm agents?)\b"
EXECUTION = r"\b(?:robot(?:ic)? (?:control|motion|execution|manipulation)|robot actions?|closed[- ]loop (?:control|execution)|skill execution|physical task execution|control robots?)\b"
FIXED_WEIGHTS = r"\b(?:model weights remain fixed|frozen (?:model|vlm|llm)|with fixed model weights|without retraining)\b"
MODEL_TRAINING = r"\b(?:post[- ]train\w*|fine[- ]tun\w*|sft|robot[- ]use reinforcement learning)\b"
NO_TRAINING = re.compile(
    r"\b(?:without|no|zero|requires? no) (?:additional |any |task[- ]specific |target[- ]task |per[- ]task |policy |robot[- ]specific )*(?:post[- ]training|training|fine[- ]tuning|rl)\b"
)
DIRECT = r"\b(?:generat\w*|predict\w*|decod\w*|output\w*|emit\w*)\b.{0,95}\b(?:end[- ]effector (?:poses?|actions?)|eef poses?|joint actions?|trajectory chunks?|continuous trajector\w*|action tokens?)\b"
HARNESS = r"\b(?:tool[- ]augmented|tool calls?|tool[- ]use(?: traces?)?|skill calls?|semantic action units|predefined (?:tools?|skills?|primitives?)|(?:tool|control|robotic) harness)\b"


@dataclass(frozen=True)
class Paper:
    identifier: str
    date: str
    title: str
    abstract: str
    from_rss: bool = False


def compact(value):
    return " ".join(unescape(value).split())


def normalized(value):
    return value.lower().translate(str.maketrans({"‑": "-", "–": "-", "—": "-", "−": "-"}))


def fetch_xml(url):
    request = Request(url, headers={"User-Agent": "Daily-RUA/1.0 (+https://github.com/wangskyone/Daily-RUA)"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=20) as response:
                return ET.fromstring(response.read())
        except HTTPError as error:
            if error.code not in {429, 500, 502, 503, 504} or attempt == 2:
                raise
        except (OSError, ET.ParseError):
            if attempt == 2:
                raise
        time.sleep(5 * (attempt + 1))


def paper_from_metadata(url, date, title, abstract, from_rss=False):
    match = ARXIV_ID.fullmatch(url.strip())
    if match and title and abstract:
        return Paper(match[1], date, compact(title), compact(abstract), from_rss)
    return None


def rss_papers():
    feed = fetch_xml(ARXIV_RSS)
    channel = feed.find("channel")
    if channel is None:
        raise ValueError("arXiv RSS response is missing its channel")
    papers = {}
    for item in channel.findall("item"):
        if item.findtext(ANNOUNCE_TYPE) not in {"new", "cross"}:
            continue
        date = parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()
        abstract = item.findtext("description", "").partition("Abstract:")[2]
        paper = paper_from_metadata(item.findtext("link", ""), date, item.findtext("title", ""), abstract, from_rss=True)
        if paper:
            papers[paper.identifier] = paper
    return papers


def atom_papers():
    today = datetime.now(timezone.utc).date()
    start = (today - timedelta(days=7)).strftime("%Y%m%d")
    stop = today.strftime("%Y%m%d")
    papers = {}
    offset = 0
    while True:
        url = ARXIV_API + "?" + urlencode({
            "search_query": f"({QUERY}) AND submittedDate:[{start}0000 TO {stop}2359]",
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "start": offset,
            "max_results": PAGE_SIZE,
        })
        feed = fetch_xml(url)
        total = int(feed.findtext(OPENSEARCH + "totalResults", "-1"))
        entries = feed.findall(ATOM + "entry")
        if total < 0 or (offset < total and not entries):
            raise ValueError("Unexpected arXiv Atom results")
        for entry in entries:
            date = entry.findtext(ATOM + "published", "")[:10]
            paper = paper_from_metadata(
                entry.findtext(ATOM + "id", ""), date, entry.findtext(ATOM + "title", ""),
                entry.findtext(ATOM + "summary", ""),
            )
            if paper and date:
                papers[paper.identifier] = paper
        offset += len(entries)
        if offset >= total:
            return papers
        time.sleep(3)


def collect_metadata():
    papers = {}
    successful_sources = 0
    for name, fetch in (("arXiv RSS", rss_papers), ("arXiv Atom", atom_papers)):
        try:
            fetched = fetch()
        except (OSError, ET.ParseError, ValueError) as error:
            print(f"{name} unavailable: {error}")
        else:
            papers.update(fetched)
            successful_sources += 1
            print(f"{name}: {len(fetched)} records")
    if not successful_sources:
        raise SystemExit("Both arXiv sources failed. Try again later.")
    return papers


def training_interface(text):
    direct = bool(re.search(DIRECT, text))
    tools = bool(re.search(HARNESS, text))
    if direct and tools:
        explicit_both = re.search(
            r"(?:combin\w*|unif\w*|interleav\w*|jointly) [^.]{0,120}(?:tool use|tool calls?)[^.]{0,100}trajectory"
            r"|(?:interleav\w*|unif\w*|combin\w*) [^.]{0,120}trajectory[^.]{0,100}(?:tool use|tool calls?)",
            text,
        )
        return "Hybrid" if explicit_both else "Training unclear"
    if direct:
        return "Native EEF/action"
    if tools:
        return "Harness-based"
    return "Training unclear"


def memory_focus(title, text):
    """Agent and code memory require spatial state. Native MLLM memory is independent."""
    # A resource constraint alone does not establish a memory mechanism.
    title = RESOURCE_MEMORY.sub("", title)
    text = RESOURCE_MEMORY.sub("", text)
    if not (re.search(r"\bmemor(?:y|ies)\b", title) or MEMORY_TOPIC.search(text)):
        return []

    labels = []
    spatial = SPATIAL_STATE.search(text)
    if spatial and (AGENT_MEMORY.search(text) or re.search(r"\b(?:llms?|large language models?)\b", text)):
        labels.append("LLM Agent")
    if MULTIMODAL.search(text) and INTERNAL_MEMORY.search(text):
        labels.append("Native MLLM")
    if spatial and CODE_MEMORY.search(text):
        labels.append("Code Memory")
    return ["Memory", *labels] if labels else []


def world_model_focus(text):
    """Require evidence of both executable state and a supported use case."""
    explicit = any(
        not re.search(COMPARISON, sentence[:match.start()])
        for sentence in re.split(r"[.!?]\s+", text)
        if (match := CODE_WORLD.search(sentence))
    )
    if not explicit and not (re.search(r"\bworld models?\b", text) and WORLD_REPRESENTATION.search(text)):
        return []
    labels = ["Memory", "World Memory"] if re.search(WORLD_FOCUS["Memory"], text) else []
    tasks = [key for key in ("Navigation", "Loco-Manipulation") if re.search(WORLD_FOCUS[key], text)]
    if tasks:
        labels.extend(["RUA", *tasks])
    return labels


def classify(paper):
    title = normalized(paper.title)
    text = f"{title}. {normalized(paper.abstract)}"
    if re.search(r"\b(?:survey|systematic review|literature review|position paper)\b", title):
        return None
    focus = list(dict.fromkeys(memory_focus(title, text) + world_model_focus(text)))
    if focus:
        return "code-world-model", ["Auto", *focus], focus
    # Mentions used only to introduce a comparison do not establish the proposed agent.
    rua_focus = any(
        not re.search(COMPARISON, sentence[:match.start()])
        for sentence in re.split(r"[.!?]\s+", text)
        if (match := re.search(RUA, sentence))
    )
    if not rua_focus:
        if not re.search(PHYSICAL, title) and not re.search(EXECUTION, title):
            return None
        robot_agent = all(re.search(pattern, text) for pattern in (MODEL, AGENT, EXECUTION))
        robot_benchmark = re.search(BENCHMARK_TITLE, title) and all(
            re.search(pattern, text) for pattern in (MODEL, BENCHMARK_EXECUTION, MODEL_EXECUTION)
        )
        if not robot_agent and not robot_benchmark:
            return None
        if re.search(r"\b(?:video annotation|reconstruction)\b", title):
            return None
    training_text = NO_TRAINING.sub("", text)
    signals = {}
    scores = {}
    for topic, patterns in TOPICS.items():
        if topic == "training":
            if not re.search(MODEL_TRAINING, training_text) or re.search(FIXED_WEIGHTS, text):
                continue
        candidate = training_text if topic == "training" else text
        matched = [tag for tag, pattern in patterns.items() if re.search(pattern, candidate)]
        title_hits = sum(bool(re.search(pattern, title)) for pattern in patterns.values())
        if matched == ["Benchmark"] and not title_hits:
            # A downstream evaluation alone does not make a paper a benchmark contribution.
            continue
        if matched:
            signals[topic] = matched
            scores[topic] = len(matched) + 3 * title_hits
    if not scores:
        return None

    topic = max(scores, key=scores.get)
    tags = ["Auto"]
    if "training" in scores:
        tags.append(training_interface(training_text))
    if topic == "benchmarks-and-data":
        if re.search(r"\b(?:simulation|simulated|sim[- ]to[- ]real)\b", text):
            tags.append("Sim mentioned")
        if re.search(r"\b(?:real[- ]world|real[- ]robot|physical robot)\b", text):
            tags.append("Real mentioned")
    for other_topic in scores:
        if other_topic != topic:
            tags.append({
                "training": "Training", "benchmarks-and-data": "Benchmark/Data",
                "efficiency": "Efficiency",
            }[other_topic])
    return topic, tags, signals[topic]


MARKDOWN_ENTITIES = str.maketrans({"|": "&#124;", "[": "&#91;", "]": "&#93;", "`": "&#96;", "\\": "&#92;"})


def table_row(paper, tags, signals):
    if paper.from_rss:
        tags = [*tags, "Announced"]
    title = escape(paper.title, quote=False).translate(MARKDOWN_ENTITIES)
    return (
        f"| {paper.date} | [{title}](https://arxiv.org/abs/{paper.identifier}) "
        f"| {' · '.join(tags)} | {', '.join(signals)} |"
    )


def latest_row(topic, date, paper, tags, notes):
    """Keep the title and resource links on the homepage, leaving prose in the archive."""
    match = re.fullmatch(r"\[(.+)\]\((https?://.+)\)", paper)
    links = []
    if match:
        title, url = match.groups()
        name, separator, subtitle = title.partition(": ")
        paper = f"**{name}**{separator}{subtitle}"
        source = "arXiv" if ARXIV_ID.search(url) else "Report"
        links.append(f"[{source}]({url})")
    links.extend(re.findall(r"\[(?:Project|Code|Demo|Dataset|Interface)\]\(https?://[^)]+\)", notes, re.I))

    labels = tags.split(" · ")
    if "Auto" in labels:
        paper += " `Auto`"
    cells = [date, paper]
    if topic == "training":
        interface = next((tag for tag in labels if tag not in {"Auto", "Announced"}), "Training unclear")
        cells.append(interface)
    elif topic == "code-world-model":
        cells.append(" · ".join(tag for tag in labels if tag in WORLD_FOCUS or tag in MEMORY_LABELS or tag == "RUA") or "—")
    cells.append(" · ".join(links) or "—")
    return "| " + " | ".join(cells) + " |"


def render_latest(readme, archives):
    if readme.count(LATEST_START) != 1 or readme.count(LATEST_END) != 1 or readme.index(LATEST_START) > readme.index(LATEST_END):
        raise ValueError("Missing or invalid latest-paper markers in README.md")

    sections = []
    for number, (topic, (anchor, label)) in enumerate(TRACK_LABELS.items(), 1):
        entries = []
        primary, _, _ = archives[topic].partition("\n## Related references\n")
        for row in primary.splitlines():
            if PAPER_ROW.match(row):
                date, paper, tags, notes = row[2:-2].split(" | ", 3)
                match = ARXIV_ID.search(paper)
                identifier = tuple(map(int, match[1].split("."))) if match else ()
                entries.append((date, identifier, paper, tags, notes))

        rows = []
        seen = set()
        for date, identifier, paper, tags, notes in sorted(entries, reverse=True):
            key = identifier or paper
            if key in seen:
                continue
            seen.add(key)
            rows.append(latest_row(topic, date, paper, tags, notes))
            if len(rows) == LATEST_LIMIT:
                break
        columns = ["Date", "Paper"]
        if topic == "training":
            columns.append("Interface")
        elif topic == "code-world-model":
            columns.append("Focus")
        columns.append("Links")
        header = "| " + " | ".join(columns) + " |"
        divider = "| " + " | ".join([":---"] * len(columns)) + " |"
        table = "\n".join([header, divider, *rows]) if rows else "No papers yet."
        if topic == "code-world-model" and not rows:
            table = (
                "[**Memory**](papers/code-world-model.md#memory) · Spatial agent memory · Code for spatial memory · Native MLLM · World Memory\n\n"
                "[**RUA**](papers/code-world-model.md#rua) · Code world models for navigation and loco-manipulation"
            )
        sections.append(
            f'<a id="{anchor}"></a>\n\n'
            f"### {number:02} · {label}\n\n"
            f"{table}\n\n"
            f"[Full archive →](papers/{topic}.md) &nbsp; · &nbsp; [Back to top ↑](#top)"
        )

    before, generated = readme.split(LATEST_START, 1)
    after = generated.split(LATEST_END, 1)[1]
    tables = "\n\n".join(sections)
    return f"{before}{LATEST_START}\n\n{tables}\n\n{LATEST_END}{after}"


def update_archives(papers, dry_run):
    files = {topic: ARCHIVE / f"{topic}.md" for topic in TRACK_LABELS}
    originals = {topic: path.read_text(encoding="utf-8") for topic, path in files.items()}
    known = set(ARXIV_ID.findall("\n".join(originals.values())))
    # Keep retired papers in the duplicate check without updating their files.
    for archived in (ROOT / "archive").glob("*.md"):
        known.update(ARXIV_ID.findall(archived.read_text(encoding="utf-8")))
    additions = {topic: [] for topic in files}
    for paper in papers.values():
        if paper.identifier in known:
            continue
        result = classify(paper)
        if result:
            topic, tags, signals = result
            additions[topic].append(table_row(paper, tags, signals))
            print(f"{paper.identifier} → {topic} ({', '.join(tags)}): {paper.title}")

    updates = {}
    for topic, original in originals.items():
        if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
            raise ValueError(f"Missing or invalid generated-table markers in {files[topic]}")
        if additions[topic]:
            before, generated = original.split(START, 1)
            existing, after = generated.split(END, 1)
            existing_rows = [line for line in existing.splitlines() if PAPER_ROW.match(line)]
            rows = "\n".join(sorted([*existing_rows, *additions[topic]], reverse=True))
            updates[topic] = f"{before}{START}\n\n{TABLE_HEAD}\n{rows}\n\n{END}{after}"

    readme = README.read_text(encoding="utf-8")
    latest = render_latest(readme, originals | updates)
    if not dry_run:
        for topic, content in updates.items():
            files[topic].write_text(content, encoding="utf-8")
        if latest != readme:
            README.write_text(latest, encoding="utf-8")
    print(f"{sum(map(len, additions.values()))} new papers" + (" (dry run)" if dry_run else ""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="print new matches without updating the archives")
    parser.add_argument("--refresh-readme", action="store_true", help="regenerate the latest table from local archives")
    args = parser.parse_args()
    papers = {} if args.refresh_readme else collect_metadata()
    update_archives(papers, args.dry_run)


if __name__ == "__main__":
    main()
