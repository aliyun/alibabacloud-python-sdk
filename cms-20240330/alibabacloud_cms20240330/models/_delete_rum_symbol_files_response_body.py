# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteRumSymbolFilesResponseBody(DaraModel):
    def __init__(
        self,
        deleted_object_count: int = None,
        request_id: str = None,
        requested_file_count: int = None,
        requested_object_count: int = None,
        success: bool = None,
    ):
        # The number of objects that were successfully deleted.
        self.deleted_object_count = deleted_object_count
        # The ID of the request.
        self.request_id = request_id
        # The number of file paths requested for deletion.
        self.requested_file_count = requested_file_count
        # The total number of deduplicated objects to be deleted.
        self.requested_object_count = requested_object_count
        # Indicates whether all delete operations are successful. A value of true is returned only when all deduplicated objects to be deleted are successfully deleted. If a partial deletion fails or an exception occurs, the API directly returns an error.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deleted_object_count is not None:
            result['deletedObjectCount'] = self.deleted_object_count

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.requested_file_count is not None:
            result['requestedFileCount'] = self.requested_file_count

        if self.requested_object_count is not None:
            result['requestedObjectCount'] = self.requested_object_count

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deletedObjectCount') is not None:
            self.deleted_object_count = m.get('deletedObjectCount')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('requestedFileCount') is not None:
            self.requested_file_count = m.get('requestedFileCount')

        if m.get('requestedObjectCount') is not None:
            self.requested_object_count = m.get('requestedObjectCount')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

