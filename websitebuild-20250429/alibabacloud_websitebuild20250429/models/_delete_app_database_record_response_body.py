# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class DeleteAppDatabaseRecordResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.DeleteAppDatabaseRecordResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code returned when the request fails.
        self.code = code
        # The result of soft deleting the site content record.
        self.data = data
        # The error message returned when the request fails.
        self.message = message
        # The unique identifier of the request. You can use this ID for troubleshooting.
        self.request_id = request_id
        # Indicates whether the request is successful. For batch operations, also check the processing result of each record.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.DeleteAppDatabaseRecordResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DeleteAppDatabaseRecordResponseBodyData(DaraModel):
    def __init__(
        self,
        already_deleted: bool = None,
        deleted: bool = None,
        deleted_at: str = None,
        id: str = None,
        revision: int = None,
    ):
        # Indicates whether the record was already soft-deleted before the request. Repeated deletions do not update the version or deletion time.
        self.already_deleted = already_deleted
        # Indicates whether the soft delete operation is performed in the current request.
        self.deleted = deleted
        # The time when the record was first soft-deleted.
        self.deleted_at = deleted_at
        # The UUID of the processed record.
        self.id = id
        # The version number of the record after the operation is completed. You can use this version number for the next version check.
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.already_deleted is not None:
            result['AlreadyDeleted'] = self.already_deleted

        if self.deleted is not None:
            result['Deleted'] = self.deleted

        if self.deleted_at is not None:
            result['DeletedAt'] = self.deleted_at

        if self.id is not None:
            result['Id'] = self.id

        if self.revision is not None:
            result['Revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlreadyDeleted') is not None:
            self.already_deleted = m.get('AlreadyDeleted')

        if m.get('Deleted') is not None:
            self.deleted = m.get('Deleted')

        if m.get('DeletedAt') is not None:
            self.deleted_at = m.get('DeletedAt')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        return self

