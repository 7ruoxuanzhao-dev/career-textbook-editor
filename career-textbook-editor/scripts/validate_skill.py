'''核查当前技能的入口、模块、内链、标题锚点及知识库首页。只读，无网络请求。'''
import re,sys
from pathlib import Path
from urllib.parse import unquote
root=Path(__file__).resolve().parents[1]
def check():
    errors=[]
    entry=(root/'SKILL.md').read_text('utf-8-sig')
    if not re.match(r'^---\s+name: career-textbook-editor\s+description: .+\n---',entry):
        errors.append('入口元数据异常')
    for i,key in enumerate('workflow content language teaching evidence quality'.split(),1):
        path=f'references/{i:02}-{key}.md'
        if f']({path})' not in entry or not (root/path).is_file(): errors.append(path)
    for name in ('教材编写知识库/00 首页.md','scripts/count_words.py','LICENSE.md'):
        if not (root/name).is_file(): errors.append(name)
    for f in root.rglob('*.md'):
        t=f.read_text('utf-8-sig')
        for link in re.findall(r'\]\(([^)\n]+)\)',t):
            link=link.strip("<>")
            if link.startswith(('https:','http:','mailto:')): continue
            path,_,anchor=unquote(link).partition('#')
            dst=(f.parent/path).resolve() if path else f
            if root not in dst.parents or not dst.is_file():
                errors.append(f'{f.name} -> {link}')
            elif anchor and dst.suffix=='.md':
                titles=re.findall(r'^#+\s+(.+)$',dst.read_text('utf-8-sig'),re.M)
                if anchor not in [k.lower().replace(' ','-') for k in titles]:
                    errors.append(f'{f.name} -> {link}')
    return errors
if __name__=='__main__':
    issues=check()
    print('\n'.join(issues) if issues else '六项规范与本地链接完整')
    sys.exit(int(bool(issues)))
