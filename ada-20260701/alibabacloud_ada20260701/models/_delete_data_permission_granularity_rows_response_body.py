# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteDataPermissionGranularityRowsResponseBody(DaraModel):
    def __init__(
        self,
        deleted_count: int = None,
        granularity_id: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The actual number of authorization rows deleted from the managed authorization table in this request.
        self.deleted_count = deleted_count
        # The unique identifier of the permission granularity corresponding to this deletion.
        self.granularity_id = granularity_id
        # The unique identifier of the request, which is used to associate the request with server logs.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success. If the request fails, an error response is returned.
        self.success = success
        # The total number of remaining authorization rows in the managed authorization table after this deletion.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deleted_count is not None:
            result['DeletedCount'] = self.deleted_count

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeletedCount') is not None:
            self.deleted_count = m.get('DeletedCount')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

