#!/usr/bin/env python3
"""Heuristic design review, not an originality or accessibility detector."""
import argparse, re, sys
from pathlib import Path
RULES = {
    'glass': r'backdrop-filter\s*:\s*blur\s*\(|backdrop-blur-(?:lg|xl|2xl|3xl)',
    'large-rounding': r'border-radius\s*:\s*(?:2[4-9]|[3-9]\d|\d{3,})px|rounded-(?:2xl|3xl|full)',
    'gradient-text': r'background-clip\s*:\s*text|bg-clip-text',
    'perpetual-motion': r'animation[^;\n]*\binfinite\b|animate-(?:bounce|pulse|ping)',
    'marketing-filler': r'\b(?:unlock your potential|revolutionize your experience|take your productivity to the next level)\b',
}
SKIP={'.git','node_modules','dist','build','.next','vendor','coverage','skills','rules','templates','scripts','.github','.cursor'}
EXT={'.css','.scss','.sass','.less','.html','.jsx','.tsx','.vue','.svelte','.js','.ts'}
def scan(root):
    findings=[]; count=0
    for p in sorted(root.rglob('*')):
        if not p.is_file() or p.is_symlink() or p.suffix.lower() not in EXT or any(x in SKIP for x in p.relative_to(root).parts): continue
        if p.stat().st_size>2_000_000 or p.name.endswith(('.min.js','.min.css')): continue
        count+=1
        for i,line in enumerate(p.read_text(encoding='utf-8',errors='replace').splitlines(),1):
            for name,pattern in RULES.items():
                if re.search(pattern,line,re.I): findings.append((p.relative_to(root),i,name))
    return count,findings
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('path',type=Path); ap.add_argument('--strict',action='store_true'); a=ap.parse_args()
    if not a.path.is_dir(): ap.error('path must be a directory')
    count,findings=scan(a.path)
    for p,i,n in findings: print(f'{p}:{i}: REVIEW {n}')
    print(f'{count} source files scanned; {len(findings)} heuristic findings. Manual review required.')
    if not count: print('No supported source files found; design quality not verified.')
    return 1 if a.strict and findings else 0
if __name__=='__main__': sys.exit(main())
