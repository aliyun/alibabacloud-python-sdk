# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BatchGetMediaInfosShrinkRequest(DaraModel):
    def __init__(
        self,
        media_ids_shrink: str = None,
    ):
        # The array of media asset IDs to query. A maximum of 100 items are allowed, and duplicate items count towards the limit. If an empty array is passed, both result lists are empty.
        self.media_ids_shrink = media_ids_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media_ids_shrink is not None:
            result['MediaIds'] = self.media_ids_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MediaIds') is not None:
            self.media_ids_shrink = m.get('MediaIds')

        return self

