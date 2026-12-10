# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMaterializedViewsUtilityByProjectRequest(DaraModel):
    def __init__(
        self,
        since_created: bool = None,
    ):
        # Specifies whether to accumulate statistics. A value of true indicates that the statistics are accumulated since creation. A value of false indicates that the statistics are calculated for a single day. Default value: true.
        self.since_created = since_created

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.since_created is not None:
            result['sinceCreated'] = self.since_created

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('sinceCreated') is not None:
            self.since_created = m.get('sinceCreated')

        return self

