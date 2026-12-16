# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetStoryboardRequest(DaraModel):
    def __init__(
        self,
        storyboard_id: str = None,
    ):
        # The ID of the storyboard. This ID is returned by the CreateStoryboard operation and serves as the unique identifier for the storyboard.
        self.storyboard_id = storyboard_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        return self

