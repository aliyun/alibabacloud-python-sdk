# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class ListSatellitesResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        satellites: List[main_models.ListSatellitesResponseBodySatellites] = None,
        total: int = None,
    ):
        # The maximum number of entries per page used for this query.
        self.max_results = max_results
        # The pagination token for the next page. An empty string indicates that no more results are available.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The list of environment agents. Bound tokens are not included.
        self.satellites = satellites
        # The total number of environment agents.
        self.total = total

    def validate(self):
        if self.satellites:
            for v1 in self.satellites:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['satellites'] = []
        if self.satellites is not None:
            for k1 in self.satellites:
                result['satellites'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.satellites = []
        if m.get('satellites') is not None:
            for k1 in m.get('satellites'):
                temp_model = main_models.ListSatellitesResponseBodySatellites()
                self.satellites.append(temp_model.from_map(k1))

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListSatellitesResponseBodySatellites(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        satellite_id: str = None,
        satellite_name: str = None,
        update_time: str = None,
    ):
        # The creation time in ISO 8601 format (UTC), accurate to seconds.
        self.create_time = create_time
        # The description of the environment agent. If not set, the value is an empty string.
        self.description = description
        # The ID of the environment agent.
        self.satellite_id = satellite_id
        # The name of the environment agent.
        self.satellite_name = satellite_name
        # The last update time in ISO 8601 format (UTC), accurate to seconds.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.description is not None:
            result['description'] = self.description

        if self.satellite_id is not None:
            result['satelliteId'] = self.satellite_id

        if self.satellite_name is not None:
            result['satelliteName'] = self.satellite_name

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('satelliteId') is not None:
            self.satellite_id = m.get('satelliteId')

        if m.get('satelliteName') is not None:
            self.satellite_name = m.get('satelliteName')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

