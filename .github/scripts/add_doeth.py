"""Make sure every page loads Doeth, Adjona's AI assistant.

Scheduled releases copy whole pages into the site, and those copies may not
include the script tag. This adds it before </body> on any page that lacks it.
Safe to run any number of times.
"""
import glob

TAG = '<script src="https://adjona.com/doeth.js" defer></script>\n'

added = []
for path in sorted(glob.glob('**/*.html', recursive=True)):
    if path.startswith(('.github/', 'node_modules/')):
        continue
    with open(path, encoding='utf-8') as f:
        html = f.read()
    if 'doeth.js' in html or html.count('</body>') != 1:
        continue
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(html.replace('</body>', TAG + '</body>'))
    added.append(path)

print('Doeth tag added to: ' + (', '.join(added) if added else 'no pages (all had it)'))
