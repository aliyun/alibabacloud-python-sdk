# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from darabonba.model import DaraModel

class UpdateContextModelRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        display_name: str = None,
        sources: Dict[str, List[str]] = None,
    ):
        # The model description. If this field is not passed, the original value is retained.
        self.description = description
        # The display name. The maximum length is 256 characters, and Chinese characters are supported. **If this field is not passed, the original value is retained**. If an empty string is explicitly passed, the field is cleared.
        self.display_name = display_name
        # The referenced sources. The keys are project names, so the same project does not appear repeatedly. The values are arrays of selected Logstore names under the project. The structure is exactly the same as that used during creation: `["*"]` indicates all Logstores under the project. Otherwise, it is a list of exact Logstore names. Empty arrays `[]`, mixing `["*"]` with specific names, and names containing `*` are all rejected with a 400 error. **If this field is not passed, the original value is retained** because this operation is a partial update and only modifies the passed fields. **Unlike creation, passing an empty object `{}` is rejected with a 400 error**. To unbind all sources, delete the model and recreate it. Effective time: After a project or Logstore is **added**, the content is usually updated within a few seconds. After a project or Logstore is **removed**, the previously synchronized elements are retained for a period of time and cleaned up by automatic periodic synchronization. During this period, they can still be queried.
        self.sources = sources

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.sources is not None:
            result['sources'] = self.sources

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('sources') is not None:
            self.sources = m.get('sources')

        return self

