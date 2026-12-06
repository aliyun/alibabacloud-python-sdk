# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class BrandKnowledgeCompetitor(DaraModel):
    def __init__(
        self,
        identifier_list: List[str] = None,
        name: str = None,
        url: str = None,
    ):
        # The competitor aliases.
        self.identifier_list = identifier_list
        # The competitor name.
        self.name = name
        # The competitor official website.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identifier_list is not None:
            result['IdentifierList'] = self.identifier_list

        if self.name is not None:
            result['Name'] = self.name

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentifierList') is not None:
            self.identifier_list = m.get('IdentifierList')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

