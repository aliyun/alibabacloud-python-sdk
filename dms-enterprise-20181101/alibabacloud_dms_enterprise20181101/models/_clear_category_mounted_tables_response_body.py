# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class ClearCategoryMountedTablesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ClearCategoryMountedTablesResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The clearing results.
        # 
        # This parameter is required.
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
            temp_model = main_models.ClearCategoryMountedTablesResponseBodyData()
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

class ClearCategoryMountedTablesResponseBodyData(DaraModel):
    def __init__(
        self,
        category_id: int = None,
        category_name: str = None,
        cleared_relation_count: int = None,
        cleared_table_count: int = None,
        cleared_table_ids: List[int] = None,
        dry_run: bool = None,
        scanned_category_count: int = None,
    ):
        # The ID of the cleared category.
        self.category_id = category_id
        # The name of the cleared category.
        self.category_name = category_name
        # The number of mount relationships cleared. If DryRun is set to true, this value indicates the number of mount relationships that will be cleared.
        self.cleared_relation_count = cleared_relation_count
        # The number of affected tables after deduplication.
        self.cleared_table_count = cleared_table_count
        # The sample IDs of the affected tables. A maximum of 200 IDs are returned.
        self.cleared_table_ids = cleared_table_ids
        # Indicates whether the dry run mode is enabled.
        self.dry_run = dry_run
        # The number of categories scanned in this operation, including the specified category and all its descendant categories.
        self.scanned_category_count = scanned_category_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.category_name is not None:
            result['CategoryName'] = self.category_name

        if self.cleared_relation_count is not None:
            result['ClearedRelationCount'] = self.cleared_relation_count

        if self.cleared_table_count is not None:
            result['ClearedTableCount'] = self.cleared_table_count

        if self.cleared_table_ids is not None:
            result['ClearedTableIds'] = self.cleared_table_ids

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.scanned_category_count is not None:
            result['ScannedCategoryCount'] = self.scanned_category_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('CategoryName') is not None:
            self.category_name = m.get('CategoryName')

        if m.get('ClearedRelationCount') is not None:
            self.cleared_relation_count = m.get('ClearedRelationCount')

        if m.get('ClearedTableCount') is not None:
            self.cleared_table_count = m.get('ClearedTableCount')

        if m.get('ClearedTableIds') is not None:
            self.cleared_table_ids = m.get('ClearedTableIds')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('ScannedCategoryCount') is not None:
            self.scanned_category_count = m.get('ScannedCategoryCount')

        return self

