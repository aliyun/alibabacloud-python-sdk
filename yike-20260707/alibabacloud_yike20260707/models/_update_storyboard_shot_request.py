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
        # The new planned duration of the shot in integer seconds. Valid values: 3 to 30. This parameter is optional. If you do not specify this parameter, the original duration is retained, because updating the description usually does not require changing the duration. **If the duration changes, you must specify this parameter.** Non-numeric or out-of-range values are rejected.
        self.duration_seconds = duration_seconds
        # The new natural language description of the shot. The description must be 2,048 characters or fewer and cannot be empty. This parameter is required.
        self.shot_desc = shot_desc
        # The ID of the shot to update. The shot must already exist in the shots[] array of the storyboard. Otherwise, the request is rejected. You can obtain this ID from the shotId field in the shots[] array returned by GetStoryboard.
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

