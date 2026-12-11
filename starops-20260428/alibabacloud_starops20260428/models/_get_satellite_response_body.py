# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class GetSatelliteResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        satellite: main_models.GetSatelliteResponseBodySatellite = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The detailed information about the environment agent, including the binding token.
        self.satellite = satellite

    def validate(self):
        if self.satellite:
            self.satellite.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.satellite is not None:
            result['satellite'] = self.satellite.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('satellite') is not None:
            temp_model = main_models.GetSatelliteResponseBodySatellite()
            self.satellite = temp_model.from_map(m.get('satellite'))

        return self

class GetSatelliteResponseBodySatellite(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        satellite_id: str = None,
        satellite_name: str = None,
        token: str = None,
        update_time: str = None,
    ):
        # The creation time. The time is in ISO 8601 format (UTC) and accurate to seconds.
        self.create_time = create_time
        # The description of the environment agent. If not set, this field is an empty string.
        self.description = description
        # The ID of the environment agent (Satellite).
        self.satellite_id = satellite_id
        # The name of the environment agent.
        self.satellite_name = satellite_name
        # The binding token. The token is in the format of st- followed by 32 lowercase hexadecimal characters. It is used to bind an environment agent to a machine. Anyone with this token can bind a machine to this environment agent, so keep it secure. After a machine is unbound, you can use the same token to bind a new machine.
        self.token = token
        # The last update time. The time is in ISO 8601 format (UTC) and accurate to seconds.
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

        if self.token is not None:
            result['token'] = self.token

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

        if m.get('token') is not None:
            self.token = m.get('token')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

