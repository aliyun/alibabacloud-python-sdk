# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateStoryboardResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        storyboard_id: str = None,
    ):
        # Id of the request
        self.request_id = request_id
        # The storyboard ID.
        self.storyboard_id = storyboard_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        return self

