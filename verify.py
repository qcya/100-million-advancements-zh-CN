# 制作：ChatGPT（Codex）｜一亿进度中文条件版公开校验脚本
import argparse,hashlib,zipfile,json
from pathlib import Path

RELEASES={
    "f8d66ded2d50da8b504dd3bc54c33b69ea055e13de8c3d5717f0e692e0184484":"1.0.0",
    "43667efe47272274c793c4c51b1e603675bb4a1a0b12af1584d78c0a43be3499":"1.0.1",
}
def check(value,message):
    if not value: raise SystemExit(message)
def digest(handle):
    sha=hashlib.sha256()
    for block in iter(lambda: handle.read(1024*1024),b''): sha.update(block)
    return sha.hexdigest()

if __name__=='__main__':
    args=argparse.ArgumentParser(description='一亿进度简中条件版发行文件离线校验')
    args.add_argument('jar',type=Path)
    path=args.parse_args().jar
    with path.open('rb') as file: version=RELEASES.get(digest(file))
    check(version is not None,'文件与已知中文发行版不一致')
    with zipfile.ZipFile(path) as z:
        check(z.testzip() is None,'压缩包损坏')
        check(json.loads(z.read('fabric.mod.json'))['id']=='fieldnotes','模组 ID 异常')
        with z.open('fieldnotes.rules') as f:
            check(digest(f)==z.read('fieldnotes.sha256').decode().strip(),'内置规则校验失败')
        with z.open('notes.tsv') as f:
            for i in range(1180):next(f)
            check(sum(1 for row in f if len(row.rstrip(b'\r\n').split(b'\t'))==8)==320000,'基础索引异常')
    print(f'简中版 {version}：SHA-256、JAR、模组 ID、内置规则摘要及 320000 项基础索引校验通过。')
