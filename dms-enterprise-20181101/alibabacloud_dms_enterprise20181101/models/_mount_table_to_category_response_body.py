# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class MountTableToCategoryResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.MountTableToCategoryResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The mount result.
        self.data = data
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - **true**: The request is successful.
        # - **false**: The request fails.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.MountTableToCategoryResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class MountTableToCategoryResponseBodyData(DaraModel):
    def __init__(
        self,
        category_id: int = None,
        newly_mounted: bool = None,
        removed_category_ids: List[int] = None,
        table_id: int = None,
    ):
        # The ID of the category to which the table is finally mounted. This parameter is empty if the table is only unmounted and no category parameters are specified.
        self.category_id = category_id
        # Indicates whether a new mount relationship is created. A value of false indicates that the relationship between the table and the target category already exists.
        self.newly_mounted = newly_mounted
        # The IDs of the original categories from which the table is unmounted in this request. Under single-mount semantics, mounting the table to a new category automatically unmounts it from the old categories.
        self.removed_category_ids = removed_category_ids
        # The table ID.
        self.table_id = table_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.newly_mounted is not None:
            result['NewlyMounted'] = self.newly_mounted

        if self.removed_category_ids is not None:
            result['RemovedCategoryIds'] = self.removed_category_ids

        if self.table_id is not None:
            result['TableId'] = self.table_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('NewlyMounted') is not None:
            self.newly_mounted = m.get('NewlyMounted')

        if m.get('RemovedCategoryIds') is not None:
            self.removed_category_ids = m.get('RemovedCategoryIds')

        if m.get('TableId') is not None:
            self.table_id = m.get('TableId')

        return self

