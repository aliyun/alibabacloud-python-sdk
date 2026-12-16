# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitStoryboardShotGenerateRequest(DaraModel):
    def __init__(
        self,
        mode: str = None,
        params: str = None,
        shot_ids: str = None,
        storyboard_id: str = None,
    ):
        # For short drama generation, an empty string or an omitted value indicates parallel generation. The value serial indicates one-click continuous shot generation for all shots in the storyboard. This field can be omitted during fix operations. If explicitly specified, the value must match the mode of the source quality inspection task.
        self.mode = mode
        # The composite task parameters for short drama generation, formatted as a JSON object string. Set action=review to enable quality inspection, or action=fix to perform fix operations. For fix operations, the issues field is required. Each item in issues must contain a shotId and a non-empty array of problemId strings. You can use sourceJobId to specify the job ID of the source quality inspection. The requestToken parameter can be used to deduplicate composite tasks.
        self.params = params
        # Required for parallel generation. The IDs of the shots to generate. All specified IDs must exist in the shots[] array of the storyboard. If any ID does not exist, the entire batch is rejected. Shots that are already being generated are included in the batch without duplicate submissions. Omit this field for serial generation and fix operations.
        self.shot_ids = shot_ids
        # The storyboard ID.
        self.storyboard_id = storyboard_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['Mode'] = self.mode

        if self.params is not None:
            result['Params'] = self.params

        if self.shot_ids is not None:
            result['ShotIds'] = self.shot_ids

        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('ShotIds') is not None:
            self.shot_ids = m.get('ShotIds')

        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        return self

