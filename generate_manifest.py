"""Tạo danh sách đề từ thư mục decks/; không cần thư viện ngoài."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DECKS = ROOT / 'decks'
ID = re.compile(r'[A-Za-z0-9_-]{1,100}\Z')
RESERVED = {'__proto__', 'constructor', 'prototype'}


def manifest():
    files, seen = [], set()
    for path in sorted(DECKS.glob('*.json')):
        if path.name == 'manifest.json':
            continue
        if not ID.fullmatch(path.stem):
            raise ValueError(f'{path.name}: tên file chỉ dùng chữ ASCII, số, - và _ (tối đa 100 ký tự)')
        try:
            d = json.loads(path.read_text(encoding='utf-8-sig'))
            assert isinstance(d, dict), 'Mỗi file phải chứa đúng một chuyên đề'
            id_ = d.get('id', path.stem)
            assert isinstance(id_, str) and ID.fullmatch(id_) and id_ not in RESERVED, 'ID không hợp lệ'
            assert id_ not in seen, f'ID chuyên đề trùng: {id_}'
            assert isinstance(d.get('title'), str) and d['title'].strip(), 'Thiếu title'
            qs = d.get('questions')
            assert isinstance(qs, list) and 1 <= len(qs) <= 5000, 'Cần 1–5000 câu hỏi'
            for i, q in enumerate(qs, 1):
                assert isinstance(q, dict) and isinstance(q.get('question'), str) and q['question'].strip(), f'Câu {i}: thiếu question'
                opts = q.get('options')
                assert isinstance(opts, list) and 2 <= len(opts) <= 10 and all(isinstance(o, str) and o.strip() for o in opts), f'Câu {i}: options không hợp lệ'
                ans = q.get('answer')
                if isinstance(ans, str):
                    ans = ans.strip().upper()
                    if re.fullmatch('[A-J]', ans):
                        ans = ord(ans) - 65
                    elif re.fullmatch('[0-9]+', ans):
                        ans = int(ans)
                assert type(ans) in (int, float) and ans == int(ans) and 0 <= ans < len(opts), f'Câu {i}: answer không hợp lệ'
            seen.add(id_)
            files.append(path.name)
        except (ValueError, AssertionError, TypeError, OverflowError) as exc:
            raise ValueError(f'{path.name}: {exc}') from exc
    return {'version': 1, 'files': files}


def generate():
    data = manifest()
    dest = DECKS / 'manifest.json'
    temp = dest.with_suffix('.tmp')
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temp.replace(dest)
    return data


if __name__ == '__main__':
    print(f"Đã cập nhật manifest.json: {len(generate()['files'])} chuyên đề.")
