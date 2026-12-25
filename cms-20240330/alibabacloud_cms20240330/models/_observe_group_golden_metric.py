# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ObserveGroupGoldenMetric(DaraModel):
    def __init__(
        self,
        aggregation: str = None,
        id: str = None,
        interval_seconds: int = None,
        name: str = None,
        name_en: str = None,
        name_zh: str = None,
        status: str = None,
        unit: str = None,
    ):
        # 聚合方式。
        self.aggregation = aggregation
        # 指标唯一标识。
        self.id = id
        # 采样周期秒数。
        self.interval_seconds = interval_seconds
        # 指标名。
        self.name = name
        # 指标英文名称。
        self.name_en = name_en
        # 指标中文名称。
        self.name_zh = name_zh
        # 指标可用性。
        self.status = status
        # 指标单位。
        self.unit = unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aggregation is not None:
            result['aggregation'] = self.aggregation

        if self.id is not None:
            result['id'] = self.id

        if self.interval_seconds is not None:
            result['intervalSeconds'] = self.interval_seconds

        if self.name is not None:
            result['name'] = self.name

        if self.name_en is not None:
            result['nameEn'] = self.name_en

        if self.name_zh is not None:
            result['nameZh'] = self.name_zh

        if self.status is not None:
            result['status'] = self.status

        if self.unit is not None:
            result['unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aggregation') is not None:
            self.aggregation = m.get('aggregation')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('intervalSeconds') is not None:
            self.interval_seconds = m.get('intervalSeconds')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nameEn') is not None:
            self.name_en = m.get('nameEn')

        if m.get('nameZh') is not None:
            self.name_zh = m.get('nameZh')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        return self

