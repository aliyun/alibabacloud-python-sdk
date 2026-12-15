# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from darabonba.model import DaraModel

class UpdateContextModelResponseBody(DaraModel):
    def __init__(
        self,
        description: str = None,
        display_name: str = None,
        name: str = None,
        sources: Dict[str, List[str]] = None,
        updated_at: str = None,
    ):
        # The updated model description. The maximum length is 1,024 characters. If the description field is not passed in this request, the original value is returned. If the field is cleared, an empty string "" is returned.
        self.description = description
        # The updated display name. If the displayName field is not passed in this request, the original value is returned. If the field is not set, an empty string "" is returned.
        self.display_name = display_name
        # The identifier of the context model, which is the same as the name in the request path. The identifier is unique under the same Alibaba Cloud account and cannot be modified after creation.
        self.name = name
        # The updated sources referenced by the model. The structure is the same as that in the request. If the sources field is not passed in this request, the original value is returned. If no sources are referenced, an empty object `{}` is returned.
        self.sources = sources
        # The time when the model was last updated. The time is in RFC 3339 UTC format, such as 2026-07-09T05:33:37Z. This field is updated after the display name, description, or sources are modified.
        self.updated_at = updated_at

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

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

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

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

