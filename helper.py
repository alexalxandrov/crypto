import json
import pathlib
import argparse

TASKS_PATH = pathlib.Path('tasks.json')


def load_tasks():
    if not TASKS_PATH.exists():
        raise FileNotFoundError('tasks.json not found in current directory')
    return json.loads(TASKS_PATH.read_text(encoding='utf-8'))


def print_summary(tasks):
    print('=== Task Summary ===')
    for title, content in tasks.items():
        preview = content[:200] + ('...' if len(content) > 200 else '')
        print(f"\n## {title}\n{preview}")


def main():
    parser = argparse.ArgumentParser(description='Crypto Agent helper')
    parser.add_argument('--list', action='store_true', help='List all sections')
    args = parser.parse_args()
    tasks = load_tasks()
    if args.list:
        print_summary(tasks)
    else:
        print('No action specified. Use --list to show tasks.')

if __name__ == '__main__':
    main()
