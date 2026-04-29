def before_init():
    pass  # Replace this to run code during the Sync state that needs to finish before Init starts anywhere in the sim.
    # Sync state is where Sim Editing is done, so code in here shouldn't change parameters that would
    # make saving and reloading the sim problematic.


def before_runtime():
    pass  # Replace this to run code during the Init state that needs to finish before Runtime starts anywhere in the sim.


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

this = st.GetThisSystem()

Leader: st.Entity = this.GetParam(st.VarType.entityRef, "Leader")
Follower: st.Entity = this.GetParam(st.VarType.entityRef, "Follower")
LoopFreqHz = this.GetParam(st.VarType.double, "LoopFreqHz")

# Tune these three numbers as needed
FORWARD_OFFSET = 10.0
RIGHT_OFFSET = 0.0
UP_OFFSET = -2.0


def quat_to_matrix(qx, qy, qz, qw):
    xx = qx * qx
    yy = qy * qy
    zz = qz * qz
    xy = qx * qy
    xz = qx * qz
    yz = qy * qz
    wx = qw * qx
    wy = qw * qy
    wz = qw * qz

    return np.array([
        [1.0 - 2.0 * (yy + zz), 2.0 * (xy - wz),       2.0 * (xz + wy)],
        [2.0 * (xy + wz),       1.0 - 2.0 * (xx + zz), 2.0 * (yz - wx)],
        [2.0 * (xz - wy),       2.0 * (yz + wx),       1.0 - 2.0 * (xx + yy)]
    ])


dt = 1.0 / max(LoopFreqHz, 1.0)

st.OnScreenLogMessage("UFOFollow", "UFO follow script running", st.Severity.Info)

while True:
    leader_loc = np.array(Leader.Location, dtype=float)
    leader_rot = np.array(Leader.Rotation, dtype=float)

    qx, qy, qz, qw = leader_rot
    rot_mat = quat_to_matrix(qx, qy, qz, qw)

    local_offset = np.array([FORWARD_OFFSET, RIGHT_OFFSET, UP_OFFSET], dtype=float)
    world_offset = rot_mat @ local_offset

    follower_loc = leader_loc + world_offset

    Follower.Location = follower_loc.tolist()
    Follower.Rotation = leader_rot.tolist()

    Follower.Velocity = [0.0, 0.0, 0.0]
    Follower.Acceleration = [0.0, 0.0, 0.0]
    Follower.AngVelocity = [0.0, 0.0, 0.0]
    Follower.AngAcceleration = [0.0, 0.0, 0.0]

    time.sleep(dt)


st.leave_sim()