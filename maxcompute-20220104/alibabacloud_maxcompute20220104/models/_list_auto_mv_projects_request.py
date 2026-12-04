# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAutoMvProjectsRequest(DaraModel):
    def __init__(
        self,
        marker: str = None,
        max_item: int = None,
        prefix: str = None,
    ):
        # The pagination cursor. Use the marker returned from the previous page. You can omit this parameter for the first query.
        self.marker = marker
        # The maximum number of projects to return on a single page. The value must be a positive integer. Default value: 10.
        self.max_item = max_item
        # The project name prefix.
        self.prefix = prefix

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        if self.prefix is not None:
            result['prefix'] = self.prefix

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')

        return self

