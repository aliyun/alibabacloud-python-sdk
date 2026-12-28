# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReplaceDataPermissionUserGranularityRowsResponseBody(DaraModel):
    def __init__(
        self,
        added_count: int = None,
        current_row_count: int = None,
        customer_user_id: str = None,
        granularity_id: str = None,
        previous_row_count: int = None,
        removed_count: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The number of authorization rows added in this overwrite operation compared to the original set.
        self.added_count = added_count
        # The number of authorization rows for the user at this granularity after the overwrite operation.
        self.current_row_count = current_row_count
        # The ID of the business system user corresponding to this overwrite operation.
        self.customer_user_id = customer_user_id
        # The unique identifier of the permission granularity corresponding to this overwrite operation.
        self.granularity_id = granularity_id
        # The number of authorization rows for the user at this granularity before the overwrite operation.
        self.previous_row_count = previous_row_count
        # The number of authorization rows removed in this overwrite operation compared to the original set.
        self.removed_count = removed_count
        # The unique identifier of the request. It is used to associate the request with server logs.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success. If the request fails, an error response is returned.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.added_count is not None:
            result['AddedCount'] = self.added_count

        if self.current_row_count is not None:
            result['CurrentRowCount'] = self.current_row_count

        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.previous_row_count is not None:
            result['PreviousRowCount'] = self.previous_row_count

        if self.removed_count is not None:
            result['RemovedCount'] = self.removed_count

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddedCount') is not None:
            self.added_count = m.get('AddedCount')

        if m.get('CurrentRowCount') is not None:
            self.current_row_count = m.get('CurrentRowCount')

        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('PreviousRowCount') is not None:
            self.previous_row_count = m.get('PreviousRowCount')

        if m.get('RemovedCount') is not None:
            self.removed_count = m.get('RemovedCount')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

