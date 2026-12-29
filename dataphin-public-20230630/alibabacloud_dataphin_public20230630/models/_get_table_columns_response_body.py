# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetTableColumnsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        column_list: List[main_models.GetTableColumnsResponseBodyColumnList] = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The backend response code.
        self.code = code
        # The list of asset table columns.
        self.column_list = column_list
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The backend exception details.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.column_list:
            for v1 in self.column_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['ColumnList'] = []
        if self.column_list is not None:
            for k1 in self.column_list:
                result['ColumnList'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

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

        self.column_list = []
        if m.get('ColumnList') is not None:
            for k1 in m.get('ColumnList'):
                temp_model = main_models.GetTableColumnsResponseBodyColumnList()
                self.column_list.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetTableColumnsResponseBodyColumnList(DaraModel):
    def __init__(
        self,
        classify_id: int = None,
        classify_name: str = None,
        comment: str = None,
        create_time: str = None,
        creator: str = None,
        data_source_id: int = None,
        data_source_type: str = None,
        data_type: str = None,
        default_value: str = None,
        display_name: str = None,
        env: str = None,
        guid: str = None,
        is_foreign_key: bool = None,
        is_partition_column: bool = None,
        is_primary_key: bool = None,
        last_modifier: str = None,
        level_abbreviation: str = None,
        modify_time: str = None,
        name: str = None,
        nullable: bool = None,
        seq_number: int = None,
        standard_rule_info: List[main_models.GetTableColumnsResponseBodyColumnListStandardRuleInfo] = None,
        table_guid: str = None,
        table_name: str = None,
        visit_count_30d: int = None,
    ):
        # The ID of the data classification.
        self.classify_id = classify_id
        # The name of the data classification.
        self.classify_name = classify_name
        # The field comment.
        self.comment = comment
        # The creation time. The format is YYYY-MM-DD HH:mm:ss.
        self.create_time = create_time
        # The creator.
        self.creator = creator
        # The ID of the data source.
        self.data_source_id = data_source_id
        # The type of the data source.
        self.data_source_type = data_source_type
        # The data type.
        self.data_type = data_type
        # The default value.
        self.default_value = default_value
        # The display name of the field.
        self.display_name = display_name
        # The environment to which the column belongs. Valid values: dev and prod.
        self.env = env
        # The GUID of the column.
        self.guid = guid
        # Indicates whether the field is a foreign key.
        self.is_foreign_key = is_foreign_key
        # Indicates whether the field is a partition key.
        self.is_partition_column = is_partition_column
        # Indicates whether the field is a primary key.
        self.is_primary_key = is_primary_key
        # The user who last modified the field.
        self.last_modifier = last_modifier
        # The abbreviation of the data level.
        self.level_abbreviation = level_abbreviation
        # The update time. The format is YYYY-MM-DD HH:mm:ss.
        self.modify_time = modify_time
        # The name of the field.
        self.name = name
        # Indicates whether the field is nullable.
        self.nullable = nullable
        # The sequence number.
        self.seq_number = seq_number
        # The summary of the standard associated with the field. If the query is not enabled, this parameter is empty. If the query is enabled but no standard is associated, an empty array is returned.
        self.standard_rule_info = standard_rule_info
        # The GUID of the table.
        self.table_guid = table_guid
        # The table name.
        self.table_name = table_name
        # The number of queries in the last 30 days.
        self.visit_count_30d = visit_count_30d

    def validate(self):
        if self.standard_rule_info:
            for v1 in self.standard_rule_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.classify_id is not None:
            result['ClassifyId'] = self.classify_id

        if self.classify_name is not None:
            result['ClassifyName'] = self.classify_name

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.creator is not None:
            result['Creator'] = self.creator

        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_type is not None:
            result['DataSourceType'] = self.data_source_type

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.default_value is not None:
            result['DefaultValue'] = self.default_value

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.env is not None:
            result['Env'] = self.env

        if self.guid is not None:
            result['Guid'] = self.guid

        if self.is_foreign_key is not None:
            result['IsForeignKey'] = self.is_foreign_key

        if self.is_partition_column is not None:
            result['IsPartitionColumn'] = self.is_partition_column

        if self.is_primary_key is not None:
            result['IsPrimaryKey'] = self.is_primary_key

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.level_abbreviation is not None:
            result['LevelAbbreviation'] = self.level_abbreviation

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.name is not None:
            result['Name'] = self.name

        if self.nullable is not None:
            result['Nullable'] = self.nullable

        if self.seq_number is not None:
            result['SeqNumber'] = self.seq_number

        result['StandardRuleInfo'] = []
        if self.standard_rule_info is not None:
            for k1 in self.standard_rule_info:
                result['StandardRuleInfo'].append(k1.to_map() if k1 else None)

        if self.table_guid is not None:
            result['TableGuid'] = self.table_guid

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.visit_count_30d is not None:
            result['VisitCount30d'] = self.visit_count_30d

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClassifyId') is not None:
            self.classify_id = m.get('ClassifyId')

        if m.get('ClassifyName') is not None:
            self.classify_name = m.get('ClassifyName')

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Creator') is not None:
            self.creator = m.get('Creator')

        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceType') is not None:
            self.data_source_type = m.get('DataSourceType')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('DefaultValue') is not None:
            self.default_value = m.get('DefaultValue')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('Guid') is not None:
            self.guid = m.get('Guid')

        if m.get('IsForeignKey') is not None:
            self.is_foreign_key = m.get('IsForeignKey')

        if m.get('IsPartitionColumn') is not None:
            self.is_partition_column = m.get('IsPartitionColumn')

        if m.get('IsPrimaryKey') is not None:
            self.is_primary_key = m.get('IsPrimaryKey')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LevelAbbreviation') is not None:
            self.level_abbreviation = m.get('LevelAbbreviation')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Nullable') is not None:
            self.nullable = m.get('Nullable')

        if m.get('SeqNumber') is not None:
            self.seq_number = m.get('SeqNumber')

        self.standard_rule_info = []
        if m.get('StandardRuleInfo') is not None:
            for k1 in m.get('StandardRuleInfo'):
                temp_model = main_models.GetTableColumnsResponseBodyColumnListStandardRuleInfo()
                self.standard_rule_info.append(temp_model.from_map(k1))

        if m.get('TableGuid') is not None:
            self.table_guid = m.get('TableGuid')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('VisitCount30d') is not None:
            self.visit_count_30d = m.get('VisitCount30d')

        return self

class GetTableColumnsResponseBodyColumnListStandardRuleInfo(DaraModel):
    def __init__(
        self,
        code: str = None,
        env: str = None,
        id: int = None,
        name: str = None,
        standard_set_id: int = None,
    ):
        # The code of the standard.
        self.code = code
        # The stage of the standard. Valid values: PROD and DEV. This parameter corresponds to the StandardStage parameter in the GetStandard operation.
        self.env = env
        # The ID of the standard. You can use this ID to query the standard details.
        self.id = id
        # The name of the standard.
        self.name = name
        # The ID of the standard set.
        self.standard_set_id = standard_set_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.env is not None:
            result['Env'] = self.env

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.standard_set_id is not None:
            result['StandardSetId'] = self.standard_set_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('StandardSetId') is not None:
            self.standard_set_id = m.get('StandardSetId')

        return self

