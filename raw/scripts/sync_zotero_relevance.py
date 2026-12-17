#!/usr/bin/env python3
"""Sync Zotero Style Extra-field ratings into linked Obsidian reading notes."""

import argparse
import os
from pathlib import Path
import re
import shutil
import sqlite3
import stat
import tempfile
import time

ROOT = Path(__file__).resolve().parent.parent
ITEM_LINK = re.compile(r'\]\(zotero://select/library/items/([A-Z0-9]{8})\)')
RATING = re.compile(r'^rate[ \t]*:[ \t]*([1-5])[ \t]*\r?$', re.I | re.M)
FRONTMATTER = re.compile(r'\A---\r?\n(.*?)^---(?:\r?\n|$)', re.S | re.M)
PROPERTY = re.compile(r'''^(?:相关性|"相关性"|'相关性'):[^\r\n]*''', re.M)


def signature(path):
    try:
        info = path.stat()
        return info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns
    except FileNotFoundError:
        return None


def read_ratings(database):
    # Zotero can hold an exclusive lock. Copy the database and its WAL to a
    # private directory and discard the copy if either source changed.
    sources = [database, database.with_name(database.name + '-wal')]
    for _ in range(5):
        before = [signature(path) for path in sources]
        if before[0] is None:
            raise FileNotFoundError(database)
        with tempfile.TemporaryDirectory() as directory:
            try:
                for source, fingerprint in zip(sources, before):
                    if fingerprint is not None:
                        shutil.copyfile(source, Path(directory) / source.name)
            except FileNotFoundError:
                continue
            if before != [signature(path) for path in sources]:
                time.sleep(0.1)
                continue
            with sqlite3.connect(Path(directory) / database.name) as connection:
                rows = connection.execute("""
                    SELECT i.key, extra.value
                    FROM items AS i
                    JOIN libraries AS l ON l.libraryID = i.libraryID
                    LEFT JOIN deletedItems AS deleted ON deleted.itemID = i.itemID
                    LEFT JOIN (
                        SELECT d.itemID, v.value
                        FROM itemData AS d
                        JOIN fields AS f ON f.fieldID = d.fieldID
                        JOIN itemDataValues AS v ON v.valueID = d.valueID
                        WHERE f.fieldName = 'extra'
                    ) AS extra ON extra.itemID = i.itemID
                    WHERE l.type = 'user' AND deleted.itemID IS NULL
                """).fetchall()
            return dict(rows)
    raise RuntimeError('Zotero 数据库正在变化，请稍后重试。')


def update_property(original, rating):
    newline = '\r\n' if '\r\n' in original else '\n'
    line = '相关性:' + (f' {rating}' if rating else '')
    frontmatter = FRONTMATTER.match(original)
    if frontmatter is None:
        if original.startswith(('---\n', '---\r\n')):
            raise ValueError('属性区缺少结束分隔符')
        return newline.join(('---', line, '---', '', original))
    body = frontmatter[1]
    properties = list(PROPERTY.finditer(body))
    if len(properties) > 1:
        raise ValueError('有多个相关性属性')
    if properties:
        body = PROPERTY.sub(line, body, count=1)
    else:
        body += line + newline
    return original[:frontmatter.start(1)] + body + original[frontmatter.end(1):]


def write_note(path, original, updated):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix='.sync-relevance-', delete=False) as file:
        temporary = Path(file.name)
        try:
            os.fchmod(file.fileno(), stat.S_IMODE(path.stat().st_mode))
            file.write(updated.encode('utf-8'))
            file.close()
            if path.read_bytes() != original:
                raise ValueError('同步时笔记发生改动')
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--database', type=Path, default=Path.home() / 'Zotero/zotero.sqlite')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    try:
        ratings = read_ratings(args.database.expanduser())
    except (OSError, sqlite3.Error, RuntimeError) as error:
        parser.exit(1, f'读取 Zotero 失败：{error}\n')

    changed = unchanged = unlinked = skipped = 0
    for note in sorted((ROOT / 'arXiv论文').rglob('*-粗读.md')):
        original = note.read_bytes()
        content = original.decode('utf-8')
        keys = set(ITEM_LINK.findall(content))
        if not keys:
            unlinked += 1
            continue
        if len(keys) != 1 or not keys.issubset(ratings):
            print(f'跳过 {note.name}（文献条目无法唯一匹配）')
            skipped += 1
            continue
        extra = ratings[next(iter(keys))] or ''
        matches = RATING.findall(extra)
        if len(matches) > 1 or (not matches and re.search(r'^rate\s*:', extra, re.I | re.M)):
            print(f'跳过 {note.name}（无法识别 Style 评分）')
            skipped += 1
            continue
        rating = matches[0] if matches else None
        try:
            updated = update_property(content, rating)
            if updated == content:
                unchanged += 1
                continue
            if not args.dry_run:
                write_note(note, original, updated)
        except (OSError, ValueError) as error:
            print(f'跳过 {note.name}（{error}）')
            skipped += 1
            continue
        print(f'{note.name} → {rating or "留空"}')
        changed += 1
    action = '将更新' if args.dry_run else '更新'
    print(f'{action} {changed} 篇，已一致 {unchanged} 篇，未链接 {unlinked} 篇，异常跳过 {skipped} 篇。')
    return int(skipped > 0)


if __name__ == '__main__':
    raise SystemExit(main())
