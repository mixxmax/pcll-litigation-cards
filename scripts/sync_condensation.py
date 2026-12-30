#!/usr/bin/env python3
import re
from pathlib import Path

COURSE_ROOT = Path('/Users/xiezhijie/Desktop/pcll课程/Civil Litigation (PCLL8010)')
SOURCE_ROOT = COURSE_ROOT / '03 Condensation'
TARGET_ROOT = Path('/Users/xiezhijie/pcll-starlight/src/content/docs')

MAP = {
    '00 Master/00 Master Overview & Flowcharts.md': ('master/co00-overview-flowcharts.md', 'CO00 · 全科总览与程序图', '香港大学 PCLL8010 Civil Litigation 宏观总控层：十三张主卡坐标系、全流程诉讼推进主线与四组横向参数深度对比。'),
    '00 Master/01 Master Deadlines & Case Matrix.md': ('master/co00-deadlines-case-matrix.md', 'CO00 · 期限与判例矩阵', '香港大学 PCLL8010 Civil Litigation 全局时钟体系：六列全流程时限精算法规速查与全科核心判例深度拆解矩阵。'),
    '00 Master/02 Exam & SG Decision Router.md': ('master/co00-exam-sg-router.md', 'CO00 · 考试与 SG 决策路由', '香港大学 PCLL8010 Civil Litigation 题眼实战层：按考题案情信号反向倒推诉讼程序、SG01–SG10 进阶映射与历年真题复合路线。'),
    '01 Institutions/[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md': ('institutions/co01-taking-instructions.md', 'CO01 · 接案指示、诉前行为与诉前催告函', '香港民事诉讼接案面谈、诉前尽职调查、管辖与时效核验及 LBA 起草体系'),
    '01 Institutions/[CO03] Service and AOS.md': ('institutions/co03-service-and-aos.md', 'CO03 · 送达、诉讼认收与管辖权异议', '香港民事诉讼令状送达、特殊主体送达、AOS 认收与管辖权异议全景实务'),
    '01 Institutions/[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md': ('institutions/co04-05-10-pleadings.md', 'CO04-05-10 · 诉答文书、抗辩、反申索与第三方程序', '香港民事诉讼诉答文书起草、真实陈述书、抗辩与反申索、修改与剔除及第三方程序'),
    '01 Institutions/[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md': ('institutions/co06-09-pre-trial-judgments.md', 'CO06-09 · 审前判决、自认与中期付款', '香港民事诉讼缺席判决、自认与分期偿付、简易判决、判决撤销与中期付款体系'),
    '01 Institutions/[CO07] Drafting Summonses, Interlocutory Applications, Orders & Security for Costs.md': ('institutions/co07-summonses-and-orders.md', 'CO07 · 传票起草、非正审申请、命令与诉讼费用担保', '香港民事诉讼内庭传票程序、命令起草与同意命令、诉讼费用担保 (Security for Costs) 体系'),
    '01 Institutions/[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md': ('institutions/co08-evidence-preparation.md', 'CO08 · 证据准备体系：文件披露、证人与专家', '香港民事诉讼文件披露 (Discovery)、特权与默示承诺、证人陈述书与专家报告实务体系'),
    '01 Institutions/[CO11] Case Management and Trial Organisation System.md': ('institutions/co11-case-management.md', 'CO11 · 案件管理与审讯组织体系', '香港大学 PCLL8010 Civil Litigation 案件管理与审讯组织体系：从 pleadings 结案、排期问卷 (TQ)、CMC/PTR 到开审组织与制裁救济。'),
    '01 Institutions/[CO13] Interim Relief and Risk Protection System.md': ('institutions/co13-interim-relief.md', 'CO13 · 临时救济与风险保障体系', '香港民事诉讼正审前救济：Interlocutory Injunction, Mareva, Anton Piller 与 Security for Costs'),
    '01 Institutions/[CO14] Settlement, Sanctioned Offers and Discontinuance.md': ('institutions/co14-settlement.md', 'CO14 · 和解、附制裁要约与终止诉讼', '香港民事诉讼和解机制、O.22 sanctioned offers/payments、费用后果与终止诉讼程序'),
    '01 Institutions/[CO16] Affidavits, Affirmations and Exhibits.md': ('institutions/co16-affidavits.md', 'CO16 · 誓章、非宗教式确认与证物', '香港民事诉讼 O.41 誓章/affirmation 的形式要件、监誓、证物与存档使用规则'),
    '01 Institutions/[CO17] Costs, Assessment and Taxation.md': ('institutions/co17-costs-taxation.md', 'CO17 · 讼费、评定与核费', '香港民事诉讼讼费命令、O.62 评税程序、NOCT 时限链与费用制裁'),
    '01 Institutions/[CO18] Judgment Enforcement and Asset Recovery.md': ('institutions/co18-judgment-enforcement.md', 'CO18 · 判决执行与资产追回', '香港民事判决执行方法、资产调查与追回程序体系'),
    '01 Institutions/[CO19] Civil Appeals, Leave and Stay.md': ('institutions/co19-civil-appeals.md', 'CO19 · 民事上诉、许可与暂缓执行', '香港民事上诉路径、上诉许可、暂缓执行与上诉通知程序'),
    '02 Documents/01 Document - Statement of Claim.md': ('documents/01-statement-of-claim.md', 'D01 · Statement of Claim 申索陈述书（合约）', '合约申索陈述书起草标准：material facts 结构、particulars、真实陈述书与教授批改口径。'),
    '02 Documents/02 Document - Affidavit and Affirmation (Common Standard).md': ('documents/02-affidavit-common-standard.md', 'D02 · Affidavit/Affirmation 通用标准', '誓章与非宗教式确认的通用起草标准：O.41 形式要件、层次结构与签署核验。'),
    '02 Documents/03 Document - Affirmation of Service.md': ('documents/03-affirmation-of-service.md', 'D03 · Affirmation of Service 送达誓章', '送达确认誓章起草标准：送达事实陈述、文件识别与时间链。'),
    '02 Documents/04 Document - Affidavit for Substituted Service.md': ('documents/04-affidavit-substituted-service.md', 'D04 · 替代送达申请誓章', 'O.65 替代送达申请誓章：合理努力举证、失败尝试记录与替代方式论证。'),
    '02 Documents/05 Document - Affidavit for Leave to Serve out of Jurisdiction (O.11).md': ('documents/05-affidavit-service-out-jurisdiction.md', 'D05 · 域外送达许可誓章（O.11）', 'O.11 域外送达许可申请誓章：管辖网格、good arguable case 与适当法院论证。'),
    '02 Documents/06 Document - Affidavit in Support of Mareva Injunction.md': ('documents/06-affidavit-mareva-injunction.md', 'D06 · Mareva 禁制令支持誓章', 'Mareva 资产冻结令申请誓章：散失风险举证、充分坦白披露与交叉承诺。'),
    '02 Documents/07 Document - Affidavit to Set Aside Default Judgment.md': ('documents/07-affidavit-set-aside-default.md', 'D07 · 撤销缺席判决誓章', '撤销缺席判决申请誓章：ex debito justitiae 与裁量路径、merits 论证。'),
    '02 Documents/08 Document - Affirmation for Garnishee Order.md': ('documents/08-affirmation-garnishee-order.md', 'D08 · 第三债务人命令誓章', 'Garnishee 第三债务人程序誓章：到期债务识别与 show cause 结构。'),
    '02 Documents/09 Document - Affirmation for Charging Order.md': ('documents/09-affirmation-charging-order.md', 'D09 · 押记令誓章', '不动产押记令申请誓章：判决债务与财产权益识别。'),
    '02 Documents/10 Document - Statement of Claim in Negligence.md': ('documents/10-statement-of-claim-negligence.md', 'D10 · 疏忽案申索陈述书', '疏忽侵权申索陈述书起草：duty/breach/causation/damage 逐元 pleaded 结构。'),
    '02 Documents/11 Document - Knowledge Paper Answers.md': ('documents/11-knowledge-paper-answers.md', 'D11 · Knowledge 卷作答标准', 'Knowledge Paper 评分要求与书面作答标准：结构、引注与时间分配。'),
    '03 Exam/README.md': ('exam/index.md', 'EX · 考试答题引擎层总览', 'Civil Litigation 考试工具入口：知识卷与起草卷的规则、模板与往届实作的组织与分工。'),
    '03 Exam/EX01-D Drafting - Rules.md': ('exam/ex01-d-drafting-rules.md', 'EX01-D · Drafting 规则', '起草卷答题规则：文书类型识别、格式强制项与评分结构。'),
    '03 Exam/EX01-K Knowledge - Rules.md': ('exam/ex01-k-knowledge-rules.md', 'EX01-K · Knowledge 规则', '知识卷答题规则：题型识别、作答结构与时间分配。'),
    '03 Exam/EX02-D Drafting - Templates.md': ('exam/ex02-d-drafting-templates.md', 'EX02-D · Drafting 模板', '起草卷文书模板库：按题型组织的成稿骨架。'),
    '03 Exam/EX02-K Knowledge - Templates.md': ('exam/ex02-k-knowledge-templates.md', 'EX02-K · Knowledge 模板（按题型）', '知识卷作答模板：按题型组织的答题骨架。'),
    '03 Exam/Drafting - Worked Papers.md': ('exam/drafting-worked-papers.md', 'EX-D · Drafting 往届实作', 'Drafting 往届实作：从客户资料到英文成稿的完整过程演示。'),
    '03 Exam/Knowledge - Worked Papers.md': ('exam/knowledge-worked-papers.md', 'EX-K · Knowledge 往届实作', 'Knowledge 往届实作：两套复习题与 SG10 逐问成稿。'),
}


def clean_obsidian_uri(text: str) -> str:
    text = re.sub(r'\[([^\]]*)\]\((?:obsidian|file)://[^)]*\)', lambda m: m.group(1), text)
    text = re.sub(r'\[([^\]]*)\]\((?!https?://|mailto:|/)(<[^>]+>|[^)#\s]+)(#[^)\s]+)?\)', lambda m: m.group(1), text)
    text = re.sub(r'obsidian://[^\s)\]]+', '', text)
    text = re.sub(r'[ \t]+', ' ', text)
    return text


def github_slug(text: str) -> str:
    """Replicates github-slugger (used by Starlight) closely enough:
    lowercase; strip everything except letters/marks/numbers/connector
    punctuation, hyphen and ASCII space (full-width spaces are dropped);
    ASCII spaces become hyphens."""
    import unicodedata
    out = []
    for ch in text.strip().lower():
        if ch in ('-', ' '):
            out.append(ch)
            continue
        cat = unicodedata.category(ch)
        if cat[0] in ('L', 'M', 'N') or cat == 'Pc':
            out.append(ch)
    return ''.join(out).replace(' ', '-')


def strip_md_inline(text: str) -> str:
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'[*_`]+', '', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    return text.strip()


def heading_id_map(body: str):
    """Return (normalized-text map, sub-question code map) -> slug ids,
    mirroring Starlight's per-document dedup (-1, -2 ...).
    The code map indexes headings whose text starts with a question code
    like "G1" so stale anchors from renamed headings can still resolve."""
    import unicodedata
    def norm(s: str) -> str:
        return re.sub(r'[^\w一-鿿]', '', s).lower()
    mapping = {}
    code_map = {}
    counts = {}
    for m in re.finditer(r'^(#{1,6})\s+(.+?)\s*#*\s*$', body, re.M):
        text = strip_md_inline(m.group(2))
        sid = github_slug(text)
        n = counts.get(sid, 0)
        counts[sid] = n + 1
        if n:
            sid = f'{sid}-{n}'
        mapping.setdefault(norm(text), sid)
        cm = re.match(r'^([A-Z]{1,2}\d{1,2})\s', text)
        if cm and cm.group(1) not in code_map:
            code_map[cm.group(1)] = sid
    return mapping, code_map


def rewrite_heading_anchors(body: str) -> str:
    """Rewrite Obsidian-style in-page anchors (#A5 诉前信与调解, possibly
    percent-encoded) to the slug ids Starlight actually generates, so
    in-content index links jump correctly. When the anchor text matches
    no current heading (e.g. the heading was renamed), fall back to the
    sub-question code prefix (B3, D2, ...) which is the stable identity."""
    from urllib.parse import unquote
    mapping, code_map = heading_id_map(body)
    if not mapping:
        return body
    def norm(s: str) -> str:
        return re.sub(r'[^\w一-鿿]', '', s).lower()
    def repl(m: 're.Match') -> str:
        label, target = m.group(1), m.group(2)
        if not target.startswith('#'):
            return m.group(0)
        anchor = unquote(target[1:])
        sid = mapping.get(norm(anchor))
        if not sid:
            cm = re.match(r'^([A-Z]{1,2}\d{1,2})\b', anchor.strip())
            if cm and cm.group(1) in code_map:
                sid = code_map[cm.group(1)]
        if not sid:
            return m.group(0)
        return f'[{label}](#{sid})'
    return re.sub(r'\[([^\]]+)\]\((#[^)\s]+)\)', repl, body)




def clean_frontmatter(frontmatter: str) -> str:
    lines = frontmatter.splitlines()
    out = []
    skip_indent = False
    for line in lines:
        key_match = re.match(r'^([A-Za-z_\u4e00-\u9fff][\w\u4e00-\u9fff-]*)\s*:', line)
        if key_match:
            key = key_match.group(1)
            skip_indent = key in {'title', 'description', 'description_en', 'url'}
            if skip_indent:
                continue
        elif line.strip() == '' or line.startswith((' ', '\t', '- ')):
            if skip_indent:
                continue
        else:
            skip_indent = False
        out.append(clean_obsidian_uri(line))
    return '\n'.join(out).strip()


def main() -> None:
    missing = []
    for source_rel, (target_rel, title, description) in MAP.items():
        source = SOURCE_ROOT / source_rel
        target = TARGET_ROOT / target_rel
        if not source.exists():
            missing.append(str(source))
            continue
        raw = source.read_text(encoding='utf-8')
        if raw.startswith('---\n'):
            parts = raw.split('---\n', 2)
            if len(parts) == 3:
                frontmatter, body = parts[1], parts[2]
            else:
                frontmatter, body = '', raw
        else:
            frontmatter, body = '', raw
        frontmatter = clean_frontmatter(frontmatter)
        body = rewrite_heading_anchors(body)
        body = clean_obsidian_uri(body)
        fm = f'title: "{title}"\ndescription: "{description}"'
        if frontmatter:
            fm += '\n' + frontmatter
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(f'---\n{fm}\n---\n\n{body.lstrip()}', encoding='utf-8')
        print(f'synced {source_rel} -> {target_rel}')
    if missing:
        raise SystemExit('Missing source files:\n' + '\n'.join(missing))

if __name__ == '__main__':
    main()
