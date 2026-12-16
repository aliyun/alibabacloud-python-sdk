# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class BatchDeleteHttpApiRoutesRequest(DaraModel):
    def __init__(
        self,
        delete_all: bool = None,
        route_ids: List[str] = None,
    ):
        # Specifies whether to delete all routes under the HTTP API. Default value: false. If this parameter is set to false, routes are selected based on routeIds. If this parameter is set to true, all routes are processed even if routeIds is specified.
        self.delete_all = delete_all
        # The list of IDs of the routes to be deleted. You can query the IDs by calling ListHttpApiRoutes. If deleteAll is set to false or not specified, you must specify at least one route ID that belongs to the HTTP API. Duplicate IDs are processed only once.
        self.route_ids = route_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.delete_all is not None:
            result['deleteAll'] = self.delete_all

        if self.route_ids is not None:
            result['routeIds'] = self.route_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deleteAll') is not None:
            self.delete_all = m.get('deleteAll')

        if m.get('routeIds') is not None:
            self.route_ids = m.get('routeIds')

        return self

