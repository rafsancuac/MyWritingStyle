#!/usr/bin/env python3
"""measure_style.py — reproducible style measurements for Md. Rafsan's corpus.

Usage:  python3 tools/measure_style.py ESSAYS.md POEMS.docx ENGLISH.md [BOOK_OCR.txt]
        (paths default to the author's upload locations)

All text AND all regex patterns are NFC-normalised first, because Bengali has
two encodings for letters such as ড় ঢ় য় (precomposed vs. base+nukta). Without
this, searches silently miss words (e.g. 'ছেড়ে', 'হয়তো').
"""
import re, json, statistics, unicodedata, collections, sys
from docx import Document

N = lambda s: unicodedata.normalize('NFC', s)
BN = r'[\u0980-\u09FF]+'
EN = r"[A-Za-z]+(?:'[A-Za-z]+)?"
BNB = r'(?<![\u0980-\u09FF])'      # not preceded by Bengali letter
BNA = r'(?![\u0980-\u09FF])'       # not followed by Bengali letter

def P(p):  # normalised compiled pattern
    return re.compile(N(p))

def clean_md(t):
    t = re.sub(r'\*+', '', t)
    t = re.sub(r'^\s*[-•]\s+', '', t, flags=re.M)
    t = re.sub(r'[ \t]+', ' ', t)
    return N(t)

def bn_words(t): return re.findall(BN, t)
def en_words(t): return re.findall(EN, t)

def sentences(t):
    return [s.strip() for s in re.split(r'[।?!]+|\n{2,}', t) if bn_words(s)]

def sents_keep(b):
    return [s.strip() for s in re.split(r'(?<=[।?!])', b) if bn_words(s)]

# ---------- loaders ----------
def load_essays(path='/home/claude/samples/narrative_draft1.md'):
    raw = open(path, encoding='utf-8').read()
    lines = raw.split('\n')
    idx = [i for i, l in enumerate(lines) if l.strip().startswith('**') and len(l) < 200]
    out = []
    for a, b in zip(idx, idx[1:] + [len(lines)]):
        title = clean_md(lines[a]).strip()
        body = clean_md('\n'.join(lines[a + 1:b])).strip()
        if len(body.split()) > 40:
            out.append((title, body))
    return out

def load_poems(path='/mnt/user-data/uploads/Book_Draft_2_Poem_.docx'):
    d = Document(path); poems = []; cur = None
    for p in d.paragraphs:
        if p.style.name == 'Heading 2':
            cur = {'title': N(p.text.strip()), 'stanzas': [], 'g': []}; poems.append(cur)
        elif cur is not None:
            if p.text.strip(): cur['g'].append(N(p.text.strip()))
            elif cur['g']: cur['stanzas'].append(cur['g']); cur['g'] = []
    for po in poems:
        if po['g']: po['stanzas'].append(po['g'])
    return poems

def load_english(path='/home/claude/samples/draft3.md'):
    return clean_md(open(path, encoding='utf-8').read())

# ---------- patterns ----------
PAT = {
 'আপনি-ফর্ম': r'আপনি|আপনার|আপনাকে|আপনারা|আপনাদের|আপনাদেরকে|আপনে',
 'তুমি-ফর্ম': r'তুমি|তোমার|তোমাকে|তোমরা|তোমাদের|তোমারে|তোমায়|তুই|তোর',
 'কইরা': r'কইরা',
 'হইলো/হইব/হইছে-family': r'হইলো|হইব|হইছে|হইল|হইয়া|হইতে|হইসে',
 'রাইখ-': r'রাইখ',
 '-রে (আমারে/তোমারে/মানুষেরে/নিজেরে)': r'আমারে|তোমারে|মানুষেরে|তারে|নিজেরে',
 'আল্লাহ/খোদা/স্রষ্টা/মাবুদ': r'আল্লাহ|খোদা|স্রষ্টা|সৃষ্টিকর্তা|সৃষ্টা|মাবুদ|রব্ব',
 'ভীষণ': r'ভীষণ',
 'দিনশেষে': r'দিনশেষে|দিন শেষে',
 'একটু একটু করে': r'একটু একটু করে',
 'তথাকথিত': r'তথাকথিত',
 'ভুলে গেলে চলবে না': r'ভুলে গেলে চলবে না',
 'কারণে-অকারণে': r'কারণে[- ]অকারণে',
 'আজ হোক বা কাল': r'আজ হোক বা কাল',
 'পাত্রভেদে': r'পাত্রভেদে',
 'আহা': r'আহা',
 'অবাক কাণ্ড': r'অবাক কাণ্ড|অবাক কান্ড',
 'ম্যাটার করে': r'ম্যাটার করে',
 'সত্যি বলতে': r'সত্যি বলতে',
 'আদতে': r'আদতে',
 'আসলে': r'আসলে',
 'এখন দেখেন': r'এখন দেখেন',
 'দিনের পর দিন': r'দিনের পর দিন',
 'অথচ': BNB + r'অথচ' + BNA,
 'হয়তো': r'হয়তো|হয়ত' + BNA,
 'বোধহয়/বোধ হয়': r'বোধহয়|বোধ হয়',
 'সম্ভবত': r'সম্ভবত',
 'মনে হয়/হচ্ছে/হইছে': r'মনে হয়|মনে হচ্ছে|মনে হইছে|মনে হলো',
 'আমি মনে করি': r'আমি মনে করি',
 'ভাই': BNB + r'ভাই' + BNA,
 'বন্ধু': r'বন্ধু',
}
PATC = {k: P(v) for k, v in PAT.items()}

LOAN = P(r'রেস্পন্সিবিলিটি|রেসপন্সিবিলিটি|স্ক্যাম|ব্যাকাপ|জাস্টিফাই|এক্সিকিউট|স্টেটমেন্ট|কন্সিস্টেন্স|কনসিস্টেন্সি|ইম্পর্ট্যান্ট|এডজাস্টমেন্ট|কমপ্লেক্স|ইনেভিটেবল|প্রেজেন্টেশন|স্যাটেল|ক্যালকোলেশন|ইনফেরিওরিটি|রিনিওয়েবল|টেক্স্টবুক|কম্ফোর্টনেস|ম্যাটার|ফ্লেক্সিবিলিটি|এক্সপেরিমেন্ট|সিচুয়েশন|চয়েস|টেনশন|ফাইনালি')

def sent_stats(t):
    lens = [len(bn_words(s)) for s in sentences(t)]
    lens = [l for l in lens if l > 0]; n = len(lens)
    return dict(n_sent=n, mean=round(statistics.mean(lens), 1), median=statistics.median(lens),
                sd=round(statistics.pstdev(lens), 1),
                le6=round(100 * sum(l <= 6 for l in lens) / n, 1),
                ge25=round(100 * sum(l >= 25 for l in lens) / n, 1))

def profile(pieces_text, name):
    t = '\n\n'.join(pieces_text)
    bw = bn_words(t); ew = en_words(t); nb = len(bw)
    d = dict(name=name, bn_words=nb, en_tokens=len(ew), bn_words_per_en_token=round(nb / max(1, len(ew)), 1),
             ttr=round(len(set(bw)) / max(1, nb), 3), avg_word_len=round(statistics.mean(map(len, bw)), 2))
    d.update(sent_stats(t))
    d['excl'] = t.count('!'); d['q'] = t.count('?')
    d['q_per_100_sent'] = round(100 * d['q'] / d['n_sent'], 1)
    d['sent_per_excl'] = round(d['n_sent'] / max(1, d['excl']), 1)
    paras = [p for p in re.split(r'\n\s*\n', t) if len(bn_words(p)) > 3]
    d['para_mean_words'] = round(statistics.mean(len(bn_words(p)) for p in paras), 1)
    d['n_para'] = len(paras)
    d['pat_total'] = {k: len(p.findall(t)) for k, p in PATC.items()}
    d['pat_pieces'] = {k: sum(1 for x in pieces_text if p.search(x)) for k, p in PATC.items()}
    d['n_pieces'] = len(pieces_text)
    d['loanwords_bn_script'] = len(LOAN.findall(t))
    d['bengali_digits'] = len(re.findall(r'[০-৯]', t)); d['ascii_digits'] = len(re.findall(r'[0-9]', t))
    return d


def dedupe_overlap(book_words, essay_words, n=5):
    sh = lambda w: {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}
    sb, se = sh(book_words), sh(essay_words)
    return len(sb & se) / max(1, len(sb)), len(sb & se) / max(1, len(se))

DIALECT = P(r'কইরা|হইলো|হইব|হইছে|হইল|হইয়া|হইতে|রাইখ|আমারে|তোমারে|মানুষেরে|নিজেরে|আইসা|দিবা|খাইবা|পাবা|ফালাই|জাইনা|বাঁইচা|বাইয়া|আছিল|তাইলে|আপনে')
FP = P(BNB + r'(আমি|আমার|আমাকে|আমারে|আমায়)' + BNA)
WE = P(BNB + r'(আমরা|আমাদের|আমাদেরকে)' + BNA)
HEDGE = P(r'হয়তো|হয়ত' + BNA + r'|বোধহয়|বোধ হয়|সম্ভবত|মনে হয়|মনে হচ্ছে|মনে হইছে|মনে হলো')
ANEC = P(r'নাজিরহাট|হাটহাজারি|রাউজান|কাটিরহাট|২০১[০-৯]|২০২[০-৬]|একদিন|সেদিন|একবার|বছর আগে|স্মৃতি')
IMP = P(r'(ুন|িন|োন)[।!,]?\s*$')

def report(essays, poems, eng_text, book_text=None):
    R = {}
    E = [b for _, b in essays]; Et = '\n\n'.join(E)
    R['corpus'] = dict(essay_words=len(bn_words(Et)), essay_pieces=len(E),
                       poem_words=sum(len(bn_words(l)) for po in poems for s in po['stanzas'] for l in s),
                       poems=len(poems), english_words=len(en_words(eng_text)))
    # register per piece
    a = [bool(PATC['আপনি-ফর্ম'].search(b)) for b in E]; t = [bool(PATC['তুমি-ফর্ম'].search(b)) for b in E]
    R['register_pieces'] = dict(apni_only=sum(x and not y for x, y in zip(a, t)), tumi_only=sum(y and not x for x, y in zip(a, t)),
                                both=sum(x and y for x, y in zip(a, t)), neither=sum(not x and not y for x, y in zip(a, t)))
    R['pronouns'] = dict(ami=len(FP.findall(Et)), amra=len(WE.findall(Et)),
                         you_apni=len(PATC['আপনি-ফর্ম'].findall(Et)), you_tumi=len(PATC['তুমি-ফর্ম'].findall(Et)))
    nd = [len(DIALECT.findall(b)) for b in E]
    R['dialect'] = dict(total=sum(nd), pieces_with_any=sum(1 for x in nd if x), per_paragraph=round(sum(nd) / R['essays_paras'] if 'essays_paras' in R else sum(nd) / sum(len([p for p in re.split(r'\n\s*\n', b) if len(bn_words(p)) > 3]) for b in E), 2),
                        top3_share=round(sum(sorted(nd, reverse=True)[:3]) / max(1, sum(nd)), 2))
    # English passages
    runs = [re.findall(r"(?:[A-Za-z']+[ ,.!?\"“”’]*){3,}", b) for b in E]
    R['english_in_essays'] = dict(latin_tokens=sum(len(en_words(b)) for b in E), passages=sum(len(r) for r in runs),
                                  pieces_with_passage=sum(1 for r in runs if r), bn_per_latin_token=round(len(bn_words(Et)) / max(1, sum(len(en_words(b)) for b in E)), 1),
                                  per_500_bn_words=round(500 * sum(len(en_words(b)) for b in E) / len(bn_words(Et)), 1),
                                  bn_script_loanwords=len(LOAN.findall(Et)))
    hedge = len(HEDGE.findall(Et))
    R['hedges'] = dict(total=hedge, per_1000_words=round(1000 * hedge / len(bn_words(Et)), 2), pieces=sum(1 for b in E if HEDGE.search(b)))
    # rhythm
    pairs = hits = base = tot = 0
    for b in E:
        ls = [len(bn_words(s)) for s in sentences(b)]
        for i in range(len(ls) - 1):
            tot += 1; base += ls[i + 1] <= 6
            if ls[i] >= 20: pairs += 1; hits += ls[i + 1] <= 6
    R['rhythm'] = dict(p_short_overall=round(base / tot, 3), p_short_after_long=round(hits / max(1, pairs), 3), n_long=pairs)
    # openings & closings
    cl = collections.Counter(); op = collections.Counter(); sig = 0; imp = 0; eng_close = 0; handback = 0
    for b in E:
        ss = sents_keep(b); l, f = ss[-1], ss[0]
        cl['?' if l.endswith('?') else '!' if l.endswith('!') else '।'] += 1
        op['?' if f.endswith('?') else '!' if f.endswith('!') else '।'] += 1
        sig += bool(re.search(N('দিনশেষে|ভুলে গেলে চলবে না|আজ হোক বা কাল|একান্তই আপনার|এখন দেখেন'), b[-500:]))
        imp += sum(bool(IMP.search(s)) for s in ss[-6:]) >= 2
        eng_close += len(en_words(l)) >= 3 or bool(re.search(N('ফাইনালি|লেট্স|আই এম|ইউ হোপ'), l))
        handback += bool(re.search(N('এখন দেখেন|একান্তই আপনার'), b[-300:]))
    R['closings'] = dict(final_punct=dict(cl), opening_punct=dict(op), signature_phrase_in_last_500_chars=sig,
                         imperative_stack_last6=imp, english_line_closers=eng_close, handback_closers=handback)
    # anecdotes
    R['anecdote_markers_pieces'] = sum(1 for b in E if ANEC.search(b))
    # titles
    R['titles'] = dict(n=len(E), question=sum('?' in t for t, _ in essays), two_clause_semicolon=sum(';' in t for t, _ in essays),
                       colon=sum(':' in t for t, _ in essays))
    # conjunction/connector preferences
    cnt = lambda p: len(re.findall(N(p), Et))
    R['connectors'] = dict(aar=cnt(BNB + 'আর' + BNA), ebong=cnt('এবং'), kintu=cnt(BNB + 'কিন্তু' + BNA), tobe=cnt(BNB + 'তবে' + BNA),
                           athocho=cnt(BNB + 'অথচ' + BNA), karon=cnt('কারণ'), asole=cnt('আসলে'))
    # orthography
    R['orthography'] = dict(bengali_digits=len(re.findall('[০-৯]', Et)), ascii_digits=len(re.findall('[0-9]', Et)),
                            kivabe=cnt('কিভাবে'), kibhabe_std=cnt('কীভাবে'), ghonta=cnt('ঘন্টা'), ghonta_std=cnt('ঘণ্টা'),
                            prothijogita_slip=cnt('প্রতিযোগীতা'), prothijogita_std=cnt('প্রতিযোগিতা'))
    # poems
    sizes = [len(s) for po in poems for s in po['stanzas']]; lines = [l for po in poems for s in po['stanzas'] for l in s]
    ptxt = '\n'.join(lines)
    q = [s for po in poems for s in po['stanzas'] if len(s) == 4]
    end = lambda l: (bn_words(re.sub(r'[!?,।;:"“”]+$', '', l.strip())) or [''])[-1][-2:]
    R['poems'] = dict(n_poems=len(poems), n_stanzas=len(sizes), lines=len(lines), stanza_4_7_pct=round(100 * sum(4 <= x <= 7 for x in sizes) / len(sizes)),
                      stanza_exactly4_pct=round(100 * sizes.count(4) / len(sizes)), stanzas_per_poem=(min(len(p['stanzas']) for p in poems), max(len(p['stanzas']) for p in poems)),
                      ami_family=len(FP.findall(ptxt)), tumi=len(PATC['তুমি-ফর্ম'].findall(ptxt)), apni=len(PATC['আপনি-ফর্ম'].findall(ptxt)),
                      final_line_exclaim=sum(p['stanzas'][-1][-1].rstrip().endswith('!') for p in poems),
                      hyphen_pairs=len(re.findall(r'[\u0980-\u09FF]+-[\u0980-\u09FF]+', ptxt)),
                      rhyme_AABB_ABAB=sum((end(s[0]) == end(s[1]) and end(s[2]) == end(s[3])) or (end(s[0]) == end(s[2]) and end(s[1]) == end(s[3])) for s in q), quatrains=len(q),
                      chhere_geche=len(re.findall(N('ছেড়ে গেছে'), ptxt)), dialect_poems=sum(1 for po in poems if DIALECT.search(' '.join(l for s in po['stanzas'] for l in s))),
                      latin_tokens=len(en_words(ptxt)))
    # english prose
    ss = [s for s in re.split(r'(?<=[.?!])\s+', re.sub(r'\n+', ' ', eng_text)) if en_words(s)]
    L = [len(en_words(s)) for s in ss]
    R['english'] = dict(words=len(en_words(eng_text)), sentences=len(L), mean_len=round(statistics.mean(L), 1), q_per_100=round(100 * eng_text.count('?') / len(L), 1),
                        you_pct=round(100 * len(re.findall(r'\byou(r|rself)?\b', eng_text, flags=re.I)) / len(en_words(eng_text)), 1),
                        numbered_points=len(re.findall(r'(?:^|\s)(\d{1,2})\.\s+[A-Z]', eng_text)),
                        paren_numbers=len(re.findall(r'\(\d+\)', eng_text)))
    if book_text:
        bw = bn_words(book_text)
        R['book_overlap'] = dict(book_words=len(bw), book_in_essays=round(dedupe_overlap(bw, bn_words(Et))[0], 3), essays_in_book=round(dedupe_overlap(bw, bn_words(Et))[1], 3))
    return R

if __name__ == '__main__':
    A = sys.argv[1:]
    ess = load_essays(*(A[:1])); poems = load_poems(*(A[1:2])); eng = load_english(*(A[2:3]))
    book = N(open(A[3], encoding='utf-8').read()) if len(A) > 3 else None
    out = {'essays': profile([b for _, b in ess], 'essays'),
           'poems': profile(['\n'.join(l for s in po['stanzas'] for l in s) for po in poems], 'poems'),
           'report': report(ess, poems, eng, book)}
    print(json.dumps(out, ensure_ascii=False, indent=1))
