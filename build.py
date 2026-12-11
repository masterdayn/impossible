from pathlib import Path
import re
root=Path(__file__).parent
s=(root/'index.source.html').read_text()
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>\n'+(root/m[1]).read_text()+'\n</style>',s)
s=re.sub(r'<script src="([^"]+)" defer></script>',lambda m:'<script>\n'+(root/m[1]).read_text()+'\n</script>',s)
(root/'index.html').write_text(s)
