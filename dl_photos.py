import urllib.request
from pathlib import Path
out = Path('/workspace/danielgueli.com/photos')
out.mkdir(parents=True, exist_ok=True)
ua = {'User-Agent': 'Mozilla/5.0'}
base = 'https://images.zoogletools.com/s:bzglfiles/u/750891/'
files = [
('5be10cfda365711345a6d96ffd471f6ea31c5738/original/f3603d50-8cec-47f3-b72a-906f7413a6dc.jpg', 'hero.jpg'),
('12778660d7da4e39085149b504200a07ec8bdd57/original/img-2273.jpeg', 'trio.jpg'),
('aef6be35d440b7de608e199e0225456e2859841a/original/img-3478.jpeg', 'kaap.jpg'),
('488c6c48346ccd6e420843cc353676c559282121/original/img-3309.jpeg', 'tent.jpg'),
('562fa04b40fa7fb6a5fbeacf375d70f0f1e708b2/original/img-3431.jpeg', 'live1.jpg'),
('d3b5d4e729c0d02551a700c898ff76c34c28bed5/original/img-3292.jpeg', 'live2.jpg'),
('c3d43efecb0e2e86334310db1c91d22b0592f46e/original/img-2660.jpeg', 'live3.jpg'),
('900a08947088c678bbb59a3f6a7ffa9f8cffd98b/original/img-4408.jpeg', 'live4.jpg'),
('a9f81eec02b67e16a9d7801237a00bdeaebb702e/original/img-5557.jpeg', 'live5.jpg'),
('1c808b16d7fb211f6d7a2258c27eb3b3e8f6c975/original/logo-main.png', 'galli.png'),
]
for path, name in files:
    dest = out / name
    url = base + path
    print('GET', name)
    req = urllib.request.Request(url, headers=ua)
    data = urllib.request.urlopen(req, timeout=60).read()
    dest.write_bytes(data)
    print(' ', len(data), 'bytes')
print('done')
