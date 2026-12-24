"""prep.py for props with a texture set called "glass": the shared ../prep.py with the panes hidden from the other sets' bakes.
All options of the shared script work here (pack, split, cull, drop, moving, UVONLY)."""
import os,runpy
f=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'prep.py')
if 'AO_HIDE' not in open(f).read(): raise SystemExit(f'Error: {f} is too old for this glass folder, copy the whole kit again')
os.environ['AO_HIDE']=(os.environ.get('AO_HIDE','')+' glass').strip(); runpy.run_path(f,run_name='__main__')
