"""python depthgen.py FILM set cam,cam  -> plates/<set>_<cam>.dz.npz : camera-space z (m), 768x432, for the plate and every fg layer"""
import sys,os,runpy,json,time
F,setn,cams=os.path.abspath(sys.argv[1]),sys.argv[2],sys.argv[3]; os.chdir(F); SD=f'{F}/sets'; sys.path.insert(0,SD)
import numpy as np, bpy
OUT=os.environ.get('DZ',f'{F}/plates'); os.makedirs(f'{F}/build/b',exist_ok=True); W_,H_=768,432
def zmat():
    m=bpy.data.materials.new('zz'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); d=t.nodes.new('ShaderNodeCameraData'); e=t.nodes.new('ShaderNodeEmission'); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(d.outputs['View Z Depth'],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m
def rend(mat):
    S=bpy.context.scene; r=S.render; r.engine='CYCLES'; r.resolution_x=W_; r.resolution_y=H_; r.resolution_percentage=100; r.film_transparent=True; S.cycles.samples=1; S.cycles.use_denoising=False; S.cycles.use_adaptive_sampling=False; S.cycles.max_bounces=0; S.cycles.pixel_filter_type='BOX'
    p=f'{F}/build/b/_dz{setn}{os.getpid()}.exr'; im=r.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='32'; r.filepath=p; S.view_settings.view_transform='Standard'; S.view_settings.exposure=0; S.view_settings.gamma=1
    vl=bpy.context.view_layer; vl.material_override=mat; bpy.ops.render.render(write_still=True); vl.material_override=None
    i=bpy.data.images.load(p,check_existing=False); i.colorspace_settings.name='Non-Color'; a=np.empty(W_*H_*4,np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); os.remove(p); a=a.reshape(H_,W_,4)[::-1]
    return np.where(a[...,3]>.5,a[...,0]/np.maximum(a[...,3],1e-3),0.).astype(np.float32)
def save(name,D): np.savez_compressed(f'{OUT}/{setn}_{name}.dz.npz',**D); print('dz',setn,name,{k:(round(float(np.percentile(v[v>0],5)),2),round(float(np.median(v[v>0])),2)) if (v>0).any() else 0 for k,v in D.items()},flush=True)
src=open(f'{SD}/{setn}.py').read()
if 'lib_b' in src or not 'lib_a' in src:
    import lib_b as L
    def go(sn):
        M=zmat(); S=bpy.context.scene
        for name in [c for c in cams.split(',') if c in L.CAMS]:
            L.CAMNOW[0]=name; C=L.CAMS[name]; S.camera=C['o']; C['o'].data.dof.use_dof=False
            if C['pre']: C['pre']()
            col={o.name:[c.name for c in o.users_collection] for o in bpy.data.objects}; allfg=set(sum(C['fg'].values(),[])); L.vis(lambda o: not(set(col[o.name])&allfg)); D={'z':rend(M)}
            for sfx,cols in C['fg'].items():
                if sfx.startswith('fg'): L.vis(lambda o: bool(set(col[o.name])&set(cols))); D[sfx]=rend(M)
            save(name,D)
        miss=[c for c in cams.split(',') if c not in L.CAMS]; miss and print('MISSING',setn,miss)
    L.go=go; sys.argv=[setn,'final',cams,'1']
else:
    import lib_a as L
    def main(sn,*a,**k):
        M=zmat(); S=bpy.context.scene; cd=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cd); S.collection.objects.link(co); S.camera=co; objs=[o for o in bpy.data.objects if o.type!='CAMERA']
        for nm in [c for c in cams.split(',') if c in L.CAMS]:
            c=L.CAMS[nm]; MM,P=L._P(c); co.matrix_world=MM; cd.lens=c['lens']; cd.sensor_width=36; cd.clip_start=.02; cd.dof.use_dof=False
            if c['setup']: c['setup']()
            D={}
            for suf,tags in [('z',None)]+([('fg',c['fg'])] if c['fg'] else [])+([('fg2',c['fg2'])] if c['fg2'] else []):
                for o in objs:
                    tg=o['tag']; o.hide_render=(tg in c['hide'] and tg not in(tags or())) or (tg in L.OPT and tg not in c['only'])
                    if o.type=='LIGHT': continue
                    o.visible_camera=(tg not in c['fg'] and tg not in c['fg2'] and tg not in c['nocam']) if tags is None else tg in tags
                D[suf]=rend(M)
            save(nm,D)
        miss=[c for c in cams.split(',') if c not in L.CAMS]; miss and print('MISSING',setn,miss)
    L.main=main; sys.argv=[setn,'--cams',cams]
runpy.run_path(f'{SD}/{setn}.py',run_name='__main__')
