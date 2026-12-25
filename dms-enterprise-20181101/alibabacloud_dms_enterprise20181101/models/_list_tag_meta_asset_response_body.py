# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class ListTagMetaAssetResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListTagMetaAssetResponseBodyData] = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The returned data.
        self.data = data
        # The error code. This parameter is returned when an error occurs.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_message = error_message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request was successful. Valid values:
        # - **true**: The request was successful.
        # - **false**: The request failed.
        self.success = success
        # The total number of records that meet the specified conditions.
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListTagMetaAssetResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListTagMetaAssetResponseBodyData(DaraModel):
    def __init__(
        self,
        meta_entity_attrs: Dict[str, Any] = None,
        meta_type: str = None,
    ):
        # The metadata entity attributes.
        # When **MetaType** is set to **META_DATABASE**, the following information is included:
        # - schemaName: the database name. For PostgreSQL databases, this is the schema name.
        # - catalogName: the catalog name. For PostgreSQL databases, this is the database name.
        # - dbId: the DMS database ID.
        # - instanceResourceId: the instance resource ID. If the database is an ApsaraDB RDS instance, this value is the RDS instance ID.
        # - dbType: the DMS database type.
        # 
        # When **MetaType** is set to **META_TABLE**, the following information is included:
        # - schemaName: the database name. For PostgreSQL databases, this is the schema name.
        # - catalogName: the catalog name. For PostgreSQL databases, this is the database name.
        # - dbId: the DMS database ID.
        # - dbType: the DMS database type.
        # - tableName: the table name.
        # - tableSchemaName: the table schema name. This parameter is valid only for SQL Server databases.
        self.meta_entity_attrs = meta_entity_attrs
        # The metadata type. Valid values:
        # - META_DATABASE: database information.
        # - META_TABLE: table information.
        self.meta_type = meta_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.meta_entity_attrs is not None:
            result['MetaEntityAttrs'] = self.meta_entity_attrs

        if self.meta_type is not None:
            result['MetaType'] = self.meta_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MetaEntityAttrs') is not None:
            self.meta_entity_attrs = m.get('MetaEntityAttrs')

        if m.get('MetaType') is not None:
            self.meta_type = m.get('MetaType')

        return self

