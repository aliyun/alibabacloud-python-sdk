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
        # The physical location information of the result table in the target Paimon database of the creator. This information is returned only when the status is PUBLISHED and the caller is the creator of the Clean Room.
        self.delivery = delivery
        # The publish time of the output table as a UNIX timestamp in milliseconds. This field is empty if the table is not published.
        self.published_at = published_at
        # The total number of rows in the output results that are written and passed validation.
        self.record_count = record_count
        # The publish status of the output table. Valid values: PUBLISHED (passed validation and published) and REJECTED (rejected due to validation failures such as row count).
        self.status = status
        # The logical output table name declared in the analysis definition.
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

