import json, sys

def build(src, pairs, lang, out):
    s = open(src, encoding='utf-8').read()
    # longest first so that short keys never break longer ones
    for fr, tr in sorted(pairs, key=lambda x: -len(x[0])):
        n = s.count(fr)
        if n == 0:
            sys.exit('MISSING [%s]: %s' % (lang, fr[:90]))
        s = s.replace(fr, tr)
    # asset paths for the sub folder
    s = s.replace('src="img/', 'src="../img/')
    open(out, 'w', encoding='utf-8').write(s)
    print(lang, 'ok', len(s))
