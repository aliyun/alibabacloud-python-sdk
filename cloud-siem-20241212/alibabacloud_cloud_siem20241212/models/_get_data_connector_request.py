# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDataConnectorRequest(DaraModel):
    def __init__(
        self,
        data_connector_id: str = None,
        data_connector_name: str = None,
        lang: str = None,
        region_id: str = None,
        role_for: int = None,
    ):
        # The ID of the data connector.
        self.data_connector_id = data_connector_id
        # The name of the data connector.
        self.data_connector_name = data_connector_name
        # The language of the returned message. Valid values:
        # - **zh** (default): Chinese.
        # - **en**: English.
        self.lang = lang
        # The region where the data management center for threat analysis is located. Select the region of the management center based on the region where your assets are located. Valid values:
        # - cn-hangzhou: Select this value if your assets are located in the Chinese mainland or Hong Kong (China).
        # - ap-southeast-1: Select this value if your assets are located outside China.
        self.region_id = region_id
        # The ID of the user whose perspective the administrator switches to.
        self.role_for = role_for

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_connector_id is not None:
            result['DataConnectorId'] = self.data_connector_id

        if self.data_connector_name is not None:
            result['DataConnectorName'] = self.data_connector_name

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataConnectorId') is not None:
            self.data_connector_id = m.get('DataConnectorId')

        if m.get('DataConnectorName') is not None:
            self.data_connector_name = m.get('DataConnectorName')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        return self

