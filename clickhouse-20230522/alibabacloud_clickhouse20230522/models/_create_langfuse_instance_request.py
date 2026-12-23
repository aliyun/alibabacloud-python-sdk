# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_clickhouse20230522 import models as main_models
from darabonba.model import DaraModel

class CreateLangfuseInstanceRequest(DaraModel):
    def __init__(
        self,
        click_house_instance_id: str = None,
        click_house_instance_type: str = None,
        client_token: str = None,
        multi_zone: List[main_models.CreateLangfuseInstanceRequestMultiZone] = None,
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
        self.multi_zone = multi_zone
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        if self.multi_zone:
            for v1 in self.multi_zone:
                 if v1:
                    v1.validate()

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

        result['MultiZone'] = []
        if self.multi_zone is not None:
            for k1 in self.multi_zone:
                result['MultiZone'].append(k1.to_map() if k1 else None)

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

        self.multi_zone = []
        if m.get('MultiZone') is not None:
            for k1 in m.get('MultiZone'):
                temp_model = main_models.CreateLangfuseInstanceRequestMultiZone()
                self.multi_zone.append(temp_model.from_map(k1))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

class CreateLangfuseInstanceRequestMultiZone(DaraModel):
    def __init__(
        self,
        v_switch_ids: List[str] = None,
        zone_id: str = None,
    ):
        # 该可用区的交换机ID列表，仅支持一个交换机；交换机必须属于源ClickHouse实例的VPC及指定可用区。
        self.v_switch_ids = v_switch_ids
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

