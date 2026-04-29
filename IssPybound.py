def before_init():
    pass # Replace this to run code during the Sync state that needs to finish before Init starts anywhere in the sim.
    # Sync state is where Sim Editing is done, so code in here shouldn't change parameters that would
    # make saving and reloading the sim problematic.




def before_runtime():
    pass # Replace this to run code during the Init state that needs to finish before Runtime starts anywhere in the sim.




#################################################################
# DON'T CHANGE ANY OF THE BELOW; NECESSARY FOR JOINING SIMULATION
import os, sys, time, datetime, traceback
import spaceteams as st
def custom_exception_handler(exctype, value, tb):
    error_message = "".join(traceback.format_exception(exctype, value, tb))
    st.logger_fatal(error_message)
    exit(1)
sys.excepthook = custom_exception_handler
st.BeforeInit(before_init)
st.BeforeRuntime(before_runtime)
st.connect_to_sim(sys.argv)
import numpy as np
# DON'T CHANGE ANY OF THE ABOVE; NECESSARY FOR JOINING SIMULATION
#################################################################

vis = st.vis
curv = vis.curves

this = st.GetThisSystem()

MARS: st.Entity = this.GetParam(st.VarType.entityRef, "MARS")

R = 3394.35
angles = np.linspace(0.0, 0.002, 30)

pts = [
    np.array([
        R*np.cos(a),
        R*np.sin(a),
        0.02*np.sin(6*np.pi*i/(len(angles)-1))
    ])
    for i, a in enumerate(angles)
]

st.OnScreenLogMessage("HelloWorld", "something", st.Severity.Info)


curve = curv.DrawCurve(
    MARS,
    color=[1.0, 0.0, 1.0, 1.0],
    closed=False,
    points=pts
)

st.leave_sim()