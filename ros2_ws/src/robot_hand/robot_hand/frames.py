from robot_hand.hardware.hand_driver import FingerID

SENSOR_FRAME_MAP: dict[FingerID, str] = {
    FingerID.THUMB: "thumb_sensor",
    FingerID.INDEX: "index_sensor",
    FingerID.MIDDLE: "middle_sensor",
}

CONTACT_FRAME_MAP: dict[FingerID, str] = {
    FingerID.THUMB: "thumb_contact",
    FingerID.INDEX: "index_contact",
    FingerID.MIDDLE: "middle_contact",
}
