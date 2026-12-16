# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateStoryboardShotRequest(DaraModel):
    def __init__(
        self,
        duration_seconds: str = None,
        shot_desc: str = None,
        shot_id: str = None,
        storyboard_id: str = None,
    ):
        # The new planned duration of the shot in seconds. The value must be an integer ranging from 3 to 30. This parameter is optional. If you do not specify this parameter, the original duration is retained. Modifying the script usually does not require changing the duration. **You must specify this parameter if the duration changes.** Non-numeric or out-of-range values are rejected.
        self.duration_seconds = duration_seconds
        # The new natural language description of the shot. This parameter is required and must be 1 to 2,048 characters in length.
        self.shot_desc = shot_desc
        # The ID of the shot to be updated. The shot must already exist in the shots[] array of the storyboard. Otherwise, the request is rejected. You can obtain this ID from the shots[].shotId field returned by the GetStoryboard operation.
        self.shot_id = shot_id
        # The storyboard ID.
        self.storyboard_id = storyboard_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration_seconds is not None:
            result['DurationSeconds'] = self.duration_seconds

        if self.shot_desc is not None:
            result['ShotDesc'] = self.shot_desc

        if self.shot_id is not None:
            result['ShotId'] = self.shot_id

        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DurationSeconds') is not None:
            self.duration_seconds = m.get('DurationSeconds')

        if m.get('ShotDesc') is not None:
            self.shot_desc = m.get('ShotDesc')

        if m.get('ShotId') is not None:
            self.shot_id = m.get('ShotId')

        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        return self

