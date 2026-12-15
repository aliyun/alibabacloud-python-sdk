# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from darabonba.model import DaraModel

class GetContextModelResponseBody(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
        sources: Dict[str, List[str]] = None,
        updated_at: str = None,
    ):
        # The time when the model was created. The time is in RFC 3339 UTC format, such as 2026-07-09T05:33:37Z.
        self.created_at = created_at
        # The description of the model. The maximum length is 1,024 characters. If no description is provided during creation or update, an empty string "" is returned.
        self.description = description
        # The display name. If not set, an empty string "" is returned and the name field is not used as a fallback. When displaying the name, use the displayName || name fallback logic.
        self.display_name = display_name
        # The identifier of the context model. It is the same as the name in the request path. It is unique under the same Alibaba Cloud account and cannot be modified after creation.
        self.name = name
        # The referenced sources. The keys are project names, and the values are lists of selected Logstores under each project, which is consistent with the structure submitted during creation. ["*"] indicates all Logstores under the project. Otherwise, it is a list of exact Logstore names. If no sources are referenced, an empty object {} is returned.
        self.sources = sources
        # The time when the model was last updated. The time is in RFC 3339 UTC format, such as 2026-07-09T05:33:37Z. It is updated after the display name, description, or sources are modified.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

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
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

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

