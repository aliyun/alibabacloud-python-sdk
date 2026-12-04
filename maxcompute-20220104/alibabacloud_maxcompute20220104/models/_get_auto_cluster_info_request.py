# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAutoClusterInfoRequest(DaraModel):
    def __init__(
        self,
        schema: str = None,
        since_created: bool = None,
    ):
        # The name of the schema to which the table belongs.
        self.schema = schema
        # The scope of benefit statistics. A value of false indicates that the daily benefits from the latest batch of data are retrieved. A value of true indicates that the cumulative benefits after clustering is applied are calculated. Default value: false.
        self.since_created = since_created

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.schema is not None:
            result['schema'] = self.schema

        if self.since_created is not None:
            result['sinceCreated'] = self.since_created

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('sinceCreated') is not None:
            self.since_created = m.get('sinceCreated')

        return self

