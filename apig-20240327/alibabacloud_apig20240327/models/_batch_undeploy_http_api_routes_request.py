# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class BatchUndeployHttpApiRoutesRequest(DaraModel):
    def __init__(
        self,
        async_: bool = None,
        route_ids: List[str] = None,
        undeploy_all: bool = None,
    ):
        # Specifies whether to undeploy the routes asynchronously. Default value: true. If this parameter is set to true, the acceptance result of the current request is returned. If this parameter is set to false, the system waits until the batch processing is complete.
        self.async_ = async_
        # The list of route IDs to be undeployed. You can query the IDs by calling ListHttpApiRoutes. If undeployAll is false or not specified, you must specify at least one route ID that belongs to the HTTP API. Duplicate IDs are processed only once.
        self.route_ids = route_ids
        # Specifies whether to undeploy all routes under the HTTP API. Default value: false. If this parameter is set to false, routes are selected based on routeIds. If this parameter is set to true, all routes are processed even if routeIds is specified.
        self.undeploy_all = undeploy_all

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.async_ is not None:
            result['async'] = self.async_

        if self.route_ids is not None:
            result['routeIds'] = self.route_ids

        if self.undeploy_all is not None:
            result['undeployAll'] = self.undeploy_all

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('async') is not None:
            self.async_ = m.get('async')

        if m.get('routeIds') is not None:
            self.route_ids = m.get('routeIds')

        if m.get('undeployAll') is not None:
            self.undeploy_all = m.get('undeployAll')

        return self

