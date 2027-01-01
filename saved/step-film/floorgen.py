"""python floorgen.py FILM set dummycam X0,X1,Y0,Y1 zclip out.png : straight-down picture of a piece of floor"""
import sys,os,runpy,json,time
F,setn,cam,box,zc,out=sys.argv[1:7]; F=os.path.abspath(F); out=os.path.abspath(out); os.chdir(F); SD=f'{F}/sets'; sys.path.insert(0,SD); X0,X1,Y0,Y1=map(float,box.split(',')); zc=float(zc)
import bpy, mathutils
def shoot():
    S=bpy.context.scene; cd=bpy.data.cameras.new('dn'); co=bpy.data.objects.new('dn',cd); S.collection.objects.link(co); cd.type='ORTHO'; w,h=X1-X0,Y1-Y0; cd.ortho_scale=max(w,h); cd.clip_start=.001; cd.clip_end=8; co.matrix_world=mathutils.Matrix.Translation(((X0+X1)/2,(Y0+Y1)/2,zc)); S.camera=co
    r=S.render; r.engine='CYCLES'; r.resolution_x=int(w*PX); r.resolution_y=int(h*PX); r.resolution_percentage=100; r.film_transparent=False; S.cycles.samples=int(os.environ.get('SPP',24)); S.cycles.use_denoising=True; r.threads_mode='FIXED'; r.threads=int(os.environ.get('THR',2)); im=r.image_settings; im.file_format='PNG'; im.color_mode='RGB'; im.color_depth='8'; r.filepath=out
    bpy.ops.render.render(write_still=True); json.dump([X0,X1,Y0,Y1],open(out[:-4]+'.json','w')); print('floor',out,flush=True)
PX=float(os.environ.get('PX',640))
src=open(f'{SD}/{setn}.py').read()
if 'lib_b' in src or not 'lib_a' in src:
    import lib_b as L
    def go(sn):
        (L.setup() if hasattr(L,'setup') else None); C=L.CAMS[cam]; L.CAMNOW[0]=cam
        if C['pre']: C['pre']()
        shoot()
    L.go=go; sys.argv=[setn,'final',cam,'16']
else:
    import lib_a as L
    def main(sn,*a,**k):
        for o in bpy.data.objects:
            tg=o.get('tag'); o.hide_render=tg in L.OPT
        shoot()
    L.main=main; sys.argv=[setn,'--cams',cam]
runpy.run_path(f'{SD}/{setn}.py',run_name='__main__')
