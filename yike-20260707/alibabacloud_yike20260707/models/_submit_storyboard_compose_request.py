# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitStoryboardComposeRequest(DaraModel):
    def __init__(
        self,
        compose_params: str = None,
        storyboard_id: str = None,
    ):
        # The composition parameters in JSON string format. This parameter is optional. Fields:
        # - subtitleParams (Object): The subtitle parameter object, which is passed through to the engine as-is.
        # - bgmUrl (String): The URL of the background music. The URL must start with http:// or https:// and be no more than 2,048 characters in length. Otherwise, the request is rejected.
        # - shotIds (Array): The array of shot IDs that participate in the composition and their sequence. By default, all completed shots are used. If this field is specified, each item must be a completed shot that has the status of completed and video artifacts generated. Otherwise, the request is rejected.
        self.compose_params = compose_params
        # The storyboard ID.
        self.storyboard_id = storyboard_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compose_params is not None:
            result['ComposeParams'] = self.compose_params

        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ComposeParams') is not None:
            self.compose_params = m.get('ComposeParams')

        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        return self

