# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class CleanRoomRunOutput(DaraModel):
    def __init__(
        self,
        delivery: main_models.CleanRoomOutputDelivery = None,
        published_at: int = None,
        record_count: int = None,
        status: str = None,
        table_name: str = None,
    ):
        # 结果表在创建者目标 Paimon 库中的物理定位信息，仅在 status 为 PUBLISHED 且调用方为 Clean Room 创建者时返回。
        self.delivery = delivery
        # 输出表发布时间，Unix 毫秒时间戳，未发布时为空。
        self.published_at = published_at
        # 实际写入并校验通过的输出结果总行数。
        self.record_count = record_count
        # 输出表发布状态，取值：PUBLISHED（校验通过并已发布）、REJECTED（未通过行数等校验被拒绝）。
        self.status = status
        # 分析定义中声明的逻辑输出表名。
        self.table_name = table_name

    def validate(self):
        if self.delivery:
            self.delivery.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.delivery is not None:
            result['delivery'] = self.delivery.to_map()

        if self.published_at is not None:
            result['publishedAt'] = self.published_at

        if self.record_count is not None:
            result['recordCount'] = self.record_count

        if self.status is not None:
            result['status'] = self.status

        if self.table_name is not None:
            result['tableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('delivery') is not None:
            temp_model = main_models.CleanRoomOutputDelivery()
            self.delivery = temp_model.from_map(m.get('delivery'))

        if m.get('publishedAt') is not None:
            self.published_at = m.get('publishedAt')

        if m.get('recordCount') is not None:
            self.record_count = m.get('recordCount')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        return self

