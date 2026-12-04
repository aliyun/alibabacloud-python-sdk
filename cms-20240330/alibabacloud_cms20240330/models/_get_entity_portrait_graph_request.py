# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetEntityPortraitGraphRequest(DaraModel):
    def __init__(
        self,
        dimension: str = None,
        fact_type: str = None,
        limit: int = None,
        q: str = None,
    ):
        # Filters facts by a specific cognitive dimension. Valid values: user_input, infrastructure, compute, workload, delivery, dependency, security, resilience, and observability.
        self.dimension = dimension
        # The fact type. Valid values: world, experience, and observation.
        self.fact_type = fact_type
        # The maximum number of fact nodes to return. Default value: 1000. Maximum value: 1000. Edges exist only between the returned nodes. You cannot use offset for pagination.
        self.limit = limit
        # The text used to filter facts.
        self.q = q

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.fact_type is not None:
            result['factType'] = self.fact_type

        if self.limit is not None:
            result['limit'] = self.limit

        if self.q is not None:
            result['q'] = self.q

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('factType') is not None:
            self.fact_type = m.get('factType')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('q') is not None:
            self.q = m.get('q')

        return self

