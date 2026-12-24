import sys; NAME = sys.argv[1]; sys.argv = [NAME]
exec(open(NAME+'.py').read().split("if __name__")[0].replace('os.path.abspath(__file__)', "'./x'"))
import lib_a; n = len(lib_a.CAMS); print(NAME, n); lib_a.ready_set(NAME)
