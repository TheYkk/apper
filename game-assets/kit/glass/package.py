"""package.py for props with see-through sets: the shared ../package.py, which writes the opacity map into the base colour alpha of the GLB."""
import os,runpy
f=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'package.py')
if "'IMG'" not in open(f).read(): raise SystemExit(f'Error: {f} is too old for this glass folder, copy the whole kit again')
os.environ.setdefault('IMG','AUTO'); runpy.run_path(f,run_name='__main__')
