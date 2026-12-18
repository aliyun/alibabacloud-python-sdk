# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class HttpRouteSystemParameterMapping(DaraModel):
    def __init__(
        self,
        name: str = None,
        source: str = None,
    ):
        # If omitted or empty, APIID, APIName, RouteId, RouteName, ConsumerID, ConsumerName, and ConsumerExtInfo use x-apig-api-id, x-apig-api-name, x-apig-route-id, x-apig-route-name, x-apig-consumer-id, x-apig-consumer-name, and x-apig-consumer-ext-info, respectively. Header and query parameters share the default names. The header cannot be Host, a pseudo-header, X-Mse-Consumer, or X-Mse-Consumer-Id.
        self.name = name
        # APIID and APIName use the published ID and name of the HTTP API to which the matched route belongs. RouteId and RouteName use the resource ID and published logical name of the route. ConsumerID, ConsumerName, and ConsumerExtInfo use the ID, name, and extended information of the successfully authenticated consumer. If the source value is empty, the original request value is retained.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

