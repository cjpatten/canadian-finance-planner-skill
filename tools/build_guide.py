#!/usr/bin/env python3
"""Build Getting-Started-Guide.docx from the content below, using only the Python standard library.

Usage:  python3 tools/build_guide.py
The document is plain WordprocessingML: headings, paragraphs, bullet and numbered lists, code
lines in a monospace font and simple tables. Edit GUIDE, then rebuild. check_release.py reads
the result back to confirm the version and install path.
"""

from __future__ import annotations

import os
import zipfile
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Getting-Started-Guide.docx")
VERSION = "3.1.0"
DATE = "December 3, 2026"
REPO = "https://github.com/cjpatten/canadian-finance-planner-skill"
FIXED = (2026, 12, 3, 0, 0, 0)

# Each item: (kind, payload). Kinds: title, subtitle, h1, h2, p, b (bullet), n (numbered step),
# code, table (list of rows, first row is the header), note (shaded paragraph).
GUIDE = [
    ("title", "Canadian Personal Finance Planner"),
    ("subtitle", "Getting Started Guide"),
    ("subtitle", f"Skill version {VERSION}  |  Canadian figures last checked {DATE}"),

    ("h1", "What this skill is"),
    ("p", "The Canadian Personal Finance Planner is a skill for Claude, Anthropic's AI assistant. "
          "A skill is a set of instructions and reference files that Claude reads when a task "
          "calls for it. This one turns Claude into a planning coach that knows Canadian tax "
          "rules, government benefits and registered accounts."),
    ("p", "Claude interviews you a few questions at a time, then builds a budget, a phased plan "
          "and a dashboard you can open in a browser. You can come back for monthly check-ins, "
          "purchase questions and life changes."),
    ("note", "This is financial education, not licensed financial, tax or legal advice, and "
             "Claude can make mistakes. Confirm any figure you will act on with the official "
             "source or your own records. For complex decisions, talk to a qualified professional."),

    ("h1", "What you need"),
    ("b", "A Claude account. Anthropic says skills are available on the Free, Pro, Max, Ultra, "
          "Team and Enterprise plans and need code execution turned on. On Team and Enterprise "
          "plans, an Owner may need to enable skills first."),
    ("b", "The file financial-planner.skill from the project page: " + REPO),
    ("b", "30 to 60 minutes for the first interview. You can stop and continue later."),
    ("b", "Optional paperwork: a recent pay stub, your latest Notice of Assessment, account and "
          "loan statements, your CPP Statement of Contributions and any benefit notices."),

    ("h1", "Install in the Claude desktop or web app"),
    ("n", "Download financial-planner.skill. It is a ZIP file that contains the skill folder."),
    ("n", "In Claude, open Customize > Skills."),
    ("n", "Click +, then Create skill, then Upload a skill, and choose the file."),
    ("n", "Start a new conversation and say: Help me with my finances."),
    ("p", "If the upload screen does not accept the .skill extension, rename a copy to "
          "financial-planner.zip and upload that. The contents are the same."),
    ("p", "If you use the desktop app with a local folder selected (for example in Cowork), "
          "choose a folder you can find again, such as Documents/MyFinances. Your plan files are "
          "saved there. Select the same folder each time so Claude can find your plan."),

    ("h1", "Install in Claude Code (terminal)"),
    ("p", "Claude Code is Anthropic's command-line version of Claude. Install it by following "
          "Anthropic's setup guide: https://code.claude.com/docs/en/setup. Then use one of the "
          "two methods below."),
    ("h2", "Method A: plugin"),
    ("p", "Inside Claude Code, run these two commands:"),
    ("code", "/plugin marketplace add cjpatten/canadian-finance-planner-skill"),
    ("code", "/plugin install financial-planner@canadian-finance-planner"),
    ("p", "Run /plugin to confirm that financial-planner is installed and enabled, then start a new "
          "session. This release confirmed the install itself, not that a session loads the skill."),
    ("h2", "Method B: unzip the skill file"),
    ("p", "In a terminal, go to the folder that holds the downloaded file and run:"),
    ("code", "mkdir -p ~/.claude/skills"),
    ("code", "unzip financial-planner.skill -d ~/.claude/skills/"),
    ("p", "This creates ~/.claude/skills/financial-planner/SKILL.md with references and scripts folders "
          "beside it. On Windows with WSL, your Downloads folder is usually "
          "/mnt/c/Users/<your Windows user name>/Downloads/."),
    ("h2", "Start a plan"),
    ("p", "Make a folder for your plan, start Claude Code there and say: Help me with my finances."),
    ("code", "mkdir -p ~/Documents/MyFinances && cd ~/Documents/MyFinances"),
    ("code", "claude"),

    ("h1", "What was tested for this release"),
    ("table", [
        ["Method", "Status for " + VERSION],
        ["Unzipping the skill file into a skills folder", "Tested: produces financial-planner/SKILL.md"],
        ["Plugin and marketplace manifests", "Tested: claude plugin validate passes (Claude Code 2.1.334, Linux)"],
        ["Installing the plugin from a local copy", "Tested by the release reviewer: installed and listed as " + VERSION + ", enabled"],
        ["A Claude Code session loading the skill after a plugin install", "Not tested for this release"],
        ["Installing the plugin from GitHub", "Not tested; repeat after publication"],
        ["Uploading to the Claude desktop or web app", "Not tested for this release"],
        ["A full interview, and macOS or Windows", "Not tested for this release"],
    ]),
    ("p", "If a step fails, open an issue on the project page with the method, your operating "
          "system and the exact error. Do not include personal financial details."),

    ("h1", "Your privacy"),
    ("p", "Before the interview, Claude explains what is shared and asks for your consent."),
    ("b", "Everything you type or upload is sent to the service that runs Claude for you, to "
          "generate replies. With a Claude account that is Anthropic. If your organization set up "
          "Claude Code through another cloud provider, such as Amazon Bedrock or Google Cloud "
          "Vertex AI, it is that provider."),
    ("b", "In Claude Code and the desktop app, the contents of any file Claude reads are sent the "
          "same way, including your own plan files when Claude reads them to update your plan."),
    ("b", "For Free, Pro and Max accounts, Anthropic says conversations are encrypted in transit "
          "and at rest. By default its employees cannot access them unless you share them as "
          "feedback, or a review is needed to enforce its Usage Policy, in which case only "
          "designated Trust and Safety staff may access them. Whether chats are used to train "
          "models depends on your privacy settings. Details: "
          "https://privacy.claude.com/en/articles/10458704-how-does-anthropic-protect-the-personal-data-of-claude-users"),
    ("b", "Team, Enterprise and API accounts follow your organization's agreement with Anthropic."),
    ("b", "The skill never asks for your SIN, full account or card numbers, passwords or "
          "government login details. Cover them on any document before you upload it. Typing "
          "totals is usually enough."),
    ("table", [
        ["Where you use the skill", "Where your plan files go"],
        ["Claude Code", "The folder you started claude in, on your computer"],
        ["Desktop app with a local folder selected", "That folder"],
        ["Web or app conversation without a local folder",
         "Claude's workspace for that conversation, on Anthropic's systems. Download each file "
         "to keep it. Next time, upload 1-my-profile.md, 2-my-budget.md, 3-my-plan.md and your "
         "latest check-in to continue"],
    ]),

    ("h1", "The interview"),
    ("p", "Claude first confirms that you live in Canada and explains privacy. It then asks two "
          "or three questions at a time and confirms what it heard."),
    ("table", [
        ["Round", "Topic", "Examples"],
        ["1", "Life context", "Age, province, family, housing, work"],
        ["2", "Income", "Pay, side income, government benefits"],
        ["3", "Spending", "Fixed, variable and once-a-year costs"],
        ["4", "Debts", "Credit cards, loans, mortgage"],
        ["5", "Savings and assets", "RRSP, TFSA, FHSA, RESP, home"],
        ["6", "Protection", "Life and disability insurance, will, power of attorney"],
        ["7", "Goals", "Short, medium and long term"],
    ]),

    ("h1", "What Claude creates"),
    ("table", [
        ["File", "What it holds"],
        ["1-my-profile.md", "Your snapshot: income, assets, debts and net worth"],
        ["2-my-budget.md", "Your monthly budget, with each dollar assigned once"],
        ["3-my-plan.md", "A phased plan with dated milestones and sources"],
        ["4-my-dashboard.html", "Charts and tables; opens in any browser with no internet connection"],
        ["shareable/", "PDF copies and an editable Excel budget"],
        ["check-ins/", "One file per monthly check-in"],
    ]),
    ("p", "The .md files are plain text. Claude reads them to pick up where you left off. To see "
          "a finished example, open demo-sample-plan/4-my-dashboard.html from the project page. "
          "The demo family is fictional and its dates are examples, not current rates."),

    ("h1", "Using it over time"),
    ("b", "Monthly check-in: say \"Let's do a monthly check-in.\" Claude compares your actual "
          "spending and balances with the plan."),
    ("b", "Purchase decision: say \"Should we buy a $900 TV?\" Claude checks it against your "
          "budget and goals."),
    ("b", "Life change: say \"I got a raise\" or \"We're having a baby.\" Claude updates the plan."),
    ("b", "Questions: retirement timing, CPP and OAS, RESP grants, mortgage renewal, insurance "
          "needs, tax filing, self-employment, estate planning, moving provinces and "
          "cross-border situations."),
    ("p", "Tax and benefit figures change. The skill keeps dated figures in one file with their "
          "official sources and tells Claude to check the official page when a figure's period "
          "has ended."),

    ("h1", "Updating the skill"),
    ("p", "The skill does not update itself. Check the releases page: " + REPO + "/releases"),
    ("b", "Desktop or web app: download the new financial-planner.skill and upload it again in "
          "Customize > Skills."),
    ("b", "Claude Code plugin: run /plugin marketplace update canadian-finance-planner."),
    ("b", "Claude Code manual install: unzip the new file into ~/.claude/skills/ again and allow "
          "it to replace the old files."),
    ("p", "Your plan files are separate from the skill and are not changed by an update. The "
          "version number is near the top of SKILL.md."),

    ("h1", "Troubleshooting"),
    ("b", "Claude does not use the skill: say \"Use the financial planner skill\" and check that "
          "the skill is turned on in Customize > Skills and that code execution is enabled."),
    ("b", "Claude Code does not find the skill: confirm the file "
          "~/.claude/skills/financial-planner/SKILL.md exists, then start a new session."),
    ("b", "Claude starts over: in the desktop app, select the same folder as last time. In a web "
          "conversation, upload 1-my-profile.md, 2-my-budget.md, 3-my-plan.md and your latest check-in."),
    ("b", "The dashboard does not open: right-click 4-my-dashboard.html and open it with your "
          "web browser."),
    ("p", "Report problems at " + REPO + "/issues. Use made-up numbers, never your own details."),
]

NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')


def run(text, bold=False, mono=False, size=None, color=None):
    props = ""
    if mono:
        props += '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>'
    if bold:
        props += "<w:b/>"
    if color:
        props += f'<w:color w:val="{color}"/>'
    if size:
        props += f'<w:sz w:val="{size}"/>'
    rpr = f"<w:rPr>{props}</w:rPr>" if props else ""
    return f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def para(text, style=None, num=None, shade=None, mono=False, bold=False, size=None, color=None, center=False):
    ppr = ""
    if style:
        ppr += f'<w:pStyle w:val="{style}"/>'
    if num is not None:
        ppr += f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="{num}"/></w:numPr>'
    if shade:
        ppr += f'<w:shd w:val="clear" w:color="auto" w:fill="{shade}"/>'
    if center:
        ppr += '<w:jc w:val="center"/>'
    return f"<w:p><w:pPr>{ppr}</w:pPr>{run(text, bold, mono, size, color)}</w:p>"


def table(rows):
    ncol = len(rows[0])
    width = 9360 // ncol
    border = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/>'
    borders = "".join(border.format(b) for b in ("top", "left", "bottom", "right", "insideH", "insideV"))
    out = [f'<w:tbl><w:tblPr><w:tblW w:w="9360" w:type="dxa"/><w:tblBorders>{borders}</w:tblBorders>'
           '<w:tblCellMar><w:left w:w="100" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar>'
           '</w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{width}"/>' for _ in range(ncol)) + "</w:tblGrid>"]
    for i, row in enumerate(rows):
        cells = []
        for c in row:
            shd = '<w:shd w:val="clear" w:color="auto" w:fill="DCE6F2"/>' if i == 0 else ""
            cells.append(f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shd}</w:tcPr>'
                         f'<w:p><w:pPr><w:spacing w:before="40" w:after="40"/></w:pPr>{run(c, bold=(i == 0))}</w:p></w:tc>')
        hdr = "<w:trPr><w:tblHeader/></w:trPr>" if i == 0 else ""
        out.append(f"<w:tr>{hdr}{''.join(cells)}</w:tr>")
    out.append("</w:tbl>")
    out.append("<w:p/>")
    return "".join(out)


def document_xml():
    body = []
    numbered_list = 2  # numId; restart numbering at each new numbered block
    prev = None
    for kind, val in GUIDE:
        if kind == "title":
            body.append(para(val, "Title"))
        elif kind == "subtitle":
            body.append(para(val, "Subtitle"))
        elif kind == "h1":
            body.append(para(val, "Heading1"))
        elif kind == "h2":
            body.append(para(val, "Heading2"))
        elif kind == "p":
            body.append(para(val))
        elif kind == "note":
            body.append(para(val, shade="FFF2CC"))
        elif kind == "b":
            body.append(para(val, "ListParagraph", num=1))
        elif kind == "n":
            if prev != "n":
                numbered_list += 1
            body.append(para(val, "ListParagraph", num=numbered_list))
        elif kind == "code":
            body.append(para(val, "Code"))
        elif kind == "table":
            body.append(table(val))
        prev = kind
    sect = ('<w:sectPr><w:footerReference w:type="default" r:id="rIdFooter"/>'
            '<w:pgSz w:w="12240" w:h="15840"/>'
            '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/>'
            "</w:sectPr>")
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document {NS}><w:body>'
            + "".join(body) + sect + "</w:body></w:document>"), numbered_list


STYLES = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles {NS}>
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri" w:eastAsia="Calibri"/><w:sz w:val="22"/><w:lang w:val="en-CA"/></w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:spacing w:before="240" w:after="120"/></w:pPr><w:rPr><w:b/><w:color w:val="1F3864"/><w:sz w:val="48"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/><w:qFormat/><w:rPr><w:color w:val="595959"/><w:sz w:val="26"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="360" w:after="120"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:color w:val="1F3864"/><w:sz w:val="32"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="240" w:after="80"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:color w:val="2E74B5"/><w:sz w:val="26"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:spacing w:after="80"/><w:ind w:left="720"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Code"><w:name w:val="Code"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/><w:spacing w:after="0"/><w:ind w:left="360"/></w:pPr><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/><w:sz w:val="20"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Footer"><w:name w:val="footer"/><w:basedOn w:val="Normal"/><w:rPr><w:color w:val="7F7F7F"/><w:sz w:val="18"/></w:rPr></w:style>
<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>
</w:styles>'''


def numbering_xml(last_num):
    bullet = ('<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="singleLevel"/>'
              '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/>'
              '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl></w:abstractNum>')
    decimal = ('<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="singleLevel"/>'
               '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/>'
               '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl></w:abstractNum>')
    nums = '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
    for n in range(3, last_num + 1):
        nums += (f'<w:num w:numId="{n}"><w:abstractNumId w:val="1"/>'
                 '<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>')
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:numbering {NS}>{bullet}{decimal}{nums}</w:numbering>'


FOOTER = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:ftr {NS}>'
          f'<w:p><w:pPr><w:pStyle w:val="Footer"/><w:jc w:val="center"/></w:pPr>'
          f'{run(f"Canadian Personal Finance Planner {VERSION}  |  Financial education, not advice  |  Page ")}'
          '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
          '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>'
          '</w:p></w:ftr>')

CONTENT_TYPES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>'''

RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>'''

DOC_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
<Relationship Id="rIdNumbering" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
<Relationship Id="rIdFooter" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>
</Relationships>'''

CORE = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<dc:title>Canadian Personal Finance Planner: Getting Started Guide</dc:title>
<dc:description>Skill version {VERSION}</dc:description>
<dc:language>en-CA</dc:language>
<dcterms:created xsi:type="dcterms:W3CDTF">2026-12-03T00:00:00Z</dcterms:created>
<dcterms:modified xsi:type="dcterms:W3CDTF">2026-12-03T00:00:00Z</dcterms:modified>
</cp:coreProperties>'''

APP = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>build_guide.py</Application></Properties>'''


def build(out=OUT):
    doc, last_num = document_xml()
    parts = [
        ("[Content_Types].xml", CONTENT_TYPES), ("_rels/.rels", RELS),
        ("docProps/core.xml", CORE), ("docProps/app.xml", APP),
        ("word/document.xml", doc), ("word/styles.xml", STYLES),
        ("word/numbering.xml", numbering_xml(last_num)), ("word/footer1.xml", FOOTER),
        ("word/_rels/document.xml.rels", DOC_RELS),
    ]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in parts:
            zi = zipfile.ZipInfo(name, FIXED)
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, data.encode("utf-8"))
    return out


if __name__ == "__main__":
    print("Built", build())
