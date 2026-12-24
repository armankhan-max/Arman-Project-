import os
S=os.environ['VIDEO_WORK']
P=dict(snowpine='nps_snowpine',snowbranch='nps_snowbranch',snowblow='nps_snowblow',peak='nps_peak',plow='nps_plow',plowblow='nps_plowblow',micro='3957',micro2='3963',lab='4733',static='4307',
blizzard='nps_bisonstorm',blizzard2='nps_snowblow',forest_aerial='lcc_snowvalley',forest_fog='28342',forest_dark='nps_nightfigure',forest_dark2='50861',forest_pov='nps_snowtrail',forest_run='nps_sledpov',walker='nps_backpacker',
hikers='nps_backpacker',hikers2='nps_backpacker',river='18312',river2='3404',riverice='2565',fire='nps_fire3',fire_dying='nps_fire4',forestfire='nps_fire1',smoke='nps_fire2',campfire='nps_lantern',candle='nps_lantern',
stars='nps_meteor',sunrise='nps_sunclouds',clouds_dark='nps_sunclouds',storm='nps_fogsteppe',archive='nps_headlamp',book='nps_headlamp',tent='nps_tentwoods',eye='nps_wolfeyes',road_snow='3317',truck_snow='nps_plow',
snow_night='ia_snowtrees',snowfall='3352',ice='2565',cabin_hut='nps_auroracabin',village='nps_auroracabin',mountain_snow='4396',fogmountain='4396',rain='2846',drip='18312')
V={k:v for k,v in P.items() if os.path.exists(f'{S}/assets/mk/{v}.mp4')}
