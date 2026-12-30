# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class HeadPose(DaraModel):
    def __init__(
        self,
        pitch: float = None,
        roll: float = None,
        yaw: float = None,
    ):
        # The pitch angle of the face. Valid values range from -180 to 180 degrees. The recommended reliable range is -30 to 30 degrees.
        self.pitch = pitch
        # The roll angle. Valid values range from -180 to 180 degrees. The recommended reliable range is -45 to 45 degrees.
        self.roll = roll
        # The yaw angle of the face. Valid values range from -180 to 180 degrees. The recommended reliable range is -80 to 80 degrees.
        self.yaw = yaw

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pitch is not None:
            result['Pitch'] = self.pitch

        if self.roll is not None:
            result['Roll'] = self.roll

        if self.yaw is not None:
            result['Yaw'] = self.yaw

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Pitch') is not None:
            self.pitch = m.get('Pitch')

        if m.get('Roll') is not None:
            self.roll = m.get('Roll')

        if m.get('Yaw') is not None:
            self.yaw = m.get('Yaw')

        return self

