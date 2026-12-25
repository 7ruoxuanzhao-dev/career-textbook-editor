'''统计 UTF-8 纯文本。示例 python count_words.py 正文.txt --target 800 --limit 810'''
import sys, re, argparse
from pathlib import Path
def count(text, mode='chars'):
    if mode == 'mixed':
        return len(re.findall(r'[a-zA-Z]+|[0-9]+|[^\W_a-zA-Z0-9]', text))
    return sum(not c.isspace() for c in text)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', help='UTF-8 纯文本路径或 - 读取标准输入')
    p.add_argument('--mode',choices=['chars','mixed'],default='chars')
    p.add_argument('--target',type=int,help='约定目标，上下5%')
    p.add_argument('--limit',type=int,help='硬性上限')
    a=p.parse_args()
    if min(x for x in [1,a.target,a.limit] if x is not None)<=0:
        p.error('字数须为正整数')
    raw=sys.stdin.buffer.read() if a.file=='-' else Path(a.file).read_bytes()
    text=raw.decode('utf-8-sig')
    n=count(text,a.mode)
    lo=(95*a.target+99)//100 if a.target else 0
    hi=105*a.target//100 if a.target else a.limit
    if a.limit: hi=min(hi,a.limit)
    if hi is not None and hi<lo: p.error('上限与目标范围冲突')
    ok=n>=lo and (hi is None or n<=hi)
    print(a.mode,n,'范围',lo,hi if hi is not None else '无上限','符合' if ok else '需调整')
    return int(not ok)
if __name__=='__main__':
    sys.exit(main())
