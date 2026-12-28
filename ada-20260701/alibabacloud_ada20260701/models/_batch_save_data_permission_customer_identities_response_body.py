# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class BatchSaveDataPermissionCustomerIdentitiesResponseBody(DaraModel):
    def __init__(
        self,
        cleared_count: int = None,
        request_id: str = None,
        success: bool = None,
        sync_result: main_models.BatchSaveDataPermissionCustomerIdentitiesResponseBodySyncResult = None,
        unchanged_count: int = None,
        updated_count: int = None,
    ):
        # The cleared count. The number of records for which the existing binding relationship was cleared in this request.
        self.cleared_count = cleared_count
        # The request ID. The unique identifier of the request, used to correlate the request with server logs.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The database synchronization result. The execution receipt for synchronizing the data to the managed identity mapping table of the current database after writing.
        self.sync_result = sync_result
        # The unchanged count. The number of records that were skipped because the target value was the same as the original value in this request.
        self.unchanged_count = unchanged_count
        # The updated count. The number of records for which the business system user ID was added or updated in this request.
        self.updated_count = updated_count

    def validate(self):
        if self.sync_result:
            self.sync_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cleared_count is not None:
            result['ClearedCount'] = self.cleared_count

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.sync_result is not None:
            result['SyncResult'] = self.sync_result.to_map()

        if self.unchanged_count is not None:
            result['UnchangedCount'] = self.unchanged_count

        if self.updated_count is not None:
            result['UpdatedCount'] = self.updated_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClearedCount') is not None:
            self.cleared_count = m.get('ClearedCount')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('SyncResult') is not None:
            temp_model = main_models.BatchSaveDataPermissionCustomerIdentitiesResponseBodySyncResult()
            self.sync_result = temp_model.from_map(m.get('SyncResult'))

        if m.get('UnchangedCount') is not None:
            self.unchanged_count = m.get('UnchangedCount')

        if m.get('UpdatedCount') is not None:
            self.updated_count = m.get('UpdatedCount')

        return self

class BatchSaveDataPermissionCustomerIdentitiesResponseBodySyncResult(DaraModel):
    def __init__(
        self,
        engine_user: str = None,
        error: str = None,
        synced: bool = None,
    ):
        # The database execution account. The name of the database execution account involved in this synchronization. This can be an empty string during batch synchronization.
        self.engine_user = engine_user
        # The synchronization failure summary. The desensitized diagnostic summary when synchronization fails. This is an empty string when synchronization is successful.
        self.error = error
        # Indicates whether the data was successfully synchronized to the managed identity mapping table of the current database.
        self.synced = synced

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.engine_user is not None:
            result['EngineUser'] = self.engine_user

        if self.error is not None:
            result['Error'] = self.error

        if self.synced is not None:
            result['Synced'] = self.synced

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EngineUser') is not None:
            self.engine_user = m.get('EngineUser')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('Synced') is not None:
            self.synced = m.get('Synced')

        return self

