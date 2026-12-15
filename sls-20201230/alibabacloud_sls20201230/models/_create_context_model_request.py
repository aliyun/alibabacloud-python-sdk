# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from darabonba.model import DaraModel

class CreateContextModelRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        display_name: str = None,
        name: str = None,
        sources: Dict[str, List[str]] = None,
    ):
        # The model description, which is used for explanatory text. For short titles displayed in the UI, use `displayName`.
        self.description = description
        # The display name, which serves as a short title for UI display. It can contain Chinese characters, spaces, and punctuation marks, with a maximum length of 256 characters (counted by characters, not bytes). If this parameter is not specified or is left empty, it indicates that the display name is not set. In this case, the API returns an empty string `""` (it is not backfilled as `name`). For display purposes, it can fall back to `displayName || name`.
        self.display_name = display_name
        # The identifier of the context model. It supports only uppercase and lowercase letters, digits, underscores (_), and hyphens (-), and cannot exceed 64 characters in length. It must be unique within the same Alibaba Cloud account and cannot be modified after creation. All other context model API operations use this name to locate the resource.
        # 
        # This parameter is required.
        self.name = name
        # The referenced sources. The key is the project name (so the same project does not appear repeatedly), and the value is an array of selected Logstore names under the project. `["*"]` indicates all Logstores under the project. Otherwise, it is an exact list of Logstore names. Note: An empty array `[]` is rejected (400). To select all, you must explicitly specify `["*"]` to prevent an accidentally passed empty set from being expanded to all Logstores. `["*"]` cannot be mixed with specific Logstore names (400). Wildcard or prefix matching is not supported. Names containing `*` are rejected (400). If this field is not specified, no sources are referenced.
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

        if self.name is not None:
            result['name'] = self.name

        if self.sources is not None:
            result['sources'] = self.sources

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('sources') is not None:
            self.sources = m.get('sources')

        return self

