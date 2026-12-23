# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateLangfuseInstanceShrinkRequest(DaraModel):
    def __init__(
        self,
        click_house_instance_id: str = None,
        click_house_instance_type: str = None,
        client_token: str = None,
        multi_zone_shrink: str = None,
        region_id: str = None,
    ):
        # The ID of the ApsaraDB for ClickHouse instance. Both ApsaraDB for ClickHouse Community Edition and Enterprise Edition are supported.
        # 
        # This parameter is required.
        self.click_house_instance_id = click_house_instance_id
        # The type of the ApsaraDB for ClickHouse instance. Both ApsaraDB for ClickHouse Community Edition and Enterprise Edition are supported.
        self.click_house_instance_type = click_house_instance_type
        # The idempotence parameter.
        self.client_token = client_token
        # 可选。显式传入时使用完整列表，未传时继承源ClickHouse实例拓扑。支持1至3个不同可用区，每区恰好一个交换机。所有交换机必须属于源ClickHouse实例的VPC及指定可用区，允许与源实例跨可用区。
        self.multi_zone_shrink = multi_zone_shrink
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.click_house_instance_id is not None:
            result['ClickHouseInstanceId'] = self.click_house_instance_id

        if self.click_house_instance_type is not None:
            result['ClickHouseInstanceType'] = self.click_house_instance_type

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.multi_zone_shrink is not None:
            result['MultiZone'] = self.multi_zone_shrink

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClickHouseInstanceId') is not None:
            self.click_house_instance_id = m.get('ClickHouseInstanceId')

        if m.get('ClickHouseInstanceType') is not None:
            self.click_house_instance_type = m.get('ClickHouseInstanceType')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('MultiZone') is not None:
            self.multi_zone_shrink = m.get('MultiZone')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

