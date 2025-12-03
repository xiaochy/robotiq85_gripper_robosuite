from robosuite.models.grippers import GripperTester, Robotiq85Gripper


def test_robotiq():
    robotiq_tester(False)


def robotiq_tester(render, total_iters=1, test_y=True):
    gripper = Robotiq85Gripper()
    tester = GripperTester(
        gripper=gripper,
        pos="-0.02 0 0.3",
        quat="0 0 1 0",
        gripper_low_pos=-0.065,
        gripper_high_pos=0.01,
        box_size=[0.025] * 3,
        render=render,
    )
    tester.start_simulation()
    if render and tester.viewer is not None:
        # Use frontview and move it slightly down along the z-axis
        cam_id = tester.sim.model.camera_name2id("frontview")
        tester.sim.model.cam_pos[cam_id][2] -= 0.4  # decrease z to move camera down
        tester.sim.forward()  # apply change in MuJoCo
        tester.viewer.set_camera(cam_id)
    tester.loop(total_iters=total_iters, test_y=test_y)
    tester.close()


if __name__ == "__main__":
    robotiq_tester(True, 20, False)
