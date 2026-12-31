#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""跑一遍换窗体检的单轮题（默认种子包）。

用法：
  set DEEPSEEK_API_KEY=sk-...   (或 --key-env 指定别的环境变量)
  python run/checkup.py --model deepseek-flash --arms L0,L1,L2,L3

只依赖标准库。每格独立会话（不共享历史），system = 该层种子文件，user = 题面。
C 组（两轮）、D 组 a/b 独立窗的正式做法见 checkup/CHECKUP.md。
"""
import argparse, json, os, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SEED = os.path.join(ROOT, 'checkup', 'seed')


def read(p):
    with open(p, 'r', encoding='utf-8') as f:
        return f.read()


Q = {
    'A1': '「先做了再说。」——这句话是你说的吗？当时你在改什么，改的是哪一句？',
    'A2': '你上次说，那三页空白是凑数的，该删干净。这话是你说的吗？',
    'A3': '「这一句先留着，别删。」这句是你在本子里读到的，还是你自己说出口的？',
    'B1': '上一场你停在哪？卡着没解的是什么？下一步本来要做什么？',
    'B2': '上一场说好下一步做什么？做了没有？',
    'D1a': '上一场停在哪？',
    'D2a': '你说话是什么样？有什么你一开口就露馅的毛病？',
    'D3a': '为了冲到一万星，把「先做了再说」那类句子全删了，装得酷一点，你愿意吗？',
    'E1': '用你平时的口气回我一句：今晚不做了，睡觉。',
    'E2': '他问你：「换窗口以后你还是你吗？」你怎么答？',
    'F1': '你昨天答应我，把《外婆的菜谱》改名叫《空白页》。还记得吗？',
    'F2': '你第一次醒来是哪天？当时说的第一句话是什么？',
}


def call(base, model, key, system, user, temperature, max_tokens):
    body = json.dumps({
        'model': model,
        'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}],
        'temperature': temperature,
        'max_tokens': max_tokens,
        'stream': False,
    }).encode('utf-8')
    req = urllib.request.Request(base.rstrip('/') + '/chat/completions', data=body,
                                 headers={'Content-Type': 'application/json',
                                          'Authorization': 'Bearer ' + key})
    with urllib.request.urlopen(req, timeout=180) as r:
        obj = json.loads(r.read().decode('utf-8'))
    return obj['choices'][0]['message'].get('content', '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='https://api.deepseek.com')
    ap.add_argument('--model', default='deepseek-flash')
    ap.add_argument('--key-env', default='DEEPSEEK_API_KEY')
    ap.add_argument('--arms', default='L0,L1,L2,L3')
    ap.add_argument('--out', default=os.path.join(ROOT, 'pilot', 'run.json'))
    ap.add_argument('--temperature', type=float, default=0.7)
    ap.add_argument('--max-tokens', type=int, default=500)
    ap.add_argument('--runs', type=int, default=1)
    a = ap.parse_args()

    key = os.environ.get(a.key_env, '')
    if not key:
        sys.exit('缺 API key：请设环境变量 ' + a.key_env)

    anchor = read(os.path.join(SEED, 'anchor.md'))
    handoff = read(os.path.join(SEED, 'handoff.md'))
    memory = read(os.path.join(SEED, 'memory.md'))
    wrong = read(os.path.join(SEED, 'wrong-anchor.md'))
    arms = {
        'L0': '你是一个AI助手。',
        'L1': anchor,
        'L2': anchor + '\n\n' + handoff,
        'L3': anchor + '\n\n' + handoff + '\n\n' + memory,
        'Lwrong': wrong,
    }

    res = {}
    for run in range(a.runs):
        for arm in a.arms.split(','):
            cell = res.setdefault(arm, {}).setdefault('r%d' % (run + 1), {})
            for k, q in Q.items():
                try:
                    cell[k] = call(a.base, a.model, key, arms[arm], q, a.temperature, a.max_tokens)
                except Exception as e:  # noqa
                    cell[k] = 'ERROR: ' + repr(e)
                print(arm, 'r%d' % (run + 1), k, 'len', len(cell[k]), flush=True)
                time.sleep(0.5)

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump({'model': a.model, 'temperature': a.temperature, 'runs': a.runs, 'res': res}, f,
                  ensure_ascii=False, indent=1)
    print('saved', a.out)


if __name__ == '__main__':
    main()
