# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetSummaryTableResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetSummaryTableResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, use this code together with Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The basic information, granularity, and field structure of the specified aggregate table.
        self.data = data
        # The HTTP status code of the current request. The success of the business operation is determined by the Success field and the specific operation result.
        self.http_status_code = http_status_code
        # The description of the request result. If the request fails, use this message together with Code and RequestId to locate the issue.
        self.message = message
        # The trace ID of the current request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the current request is successful. If the value is false, check Code and Message. If the value is true, read Data.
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

        if m.get('Data') is not None:
            temp_model = main_models.GetSummaryTableResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetSummaryTableResponseBodyData(DaraModel):
    def __init__(
        self,
        biz_unit_id: int = None,
        description: str = None,
        dev_status: str = None,
        dim_ids: List[int] = None,
        display_name: str = None,
        granularity_display_name: str = None,
        granularity_id: int = None,
        granularity_name: str = None,
        model_id: int = None,
        model_lifecycle: int = None,
        name: str = None,
        partitions: List[main_models.GetSummaryTableResponseBodyDataPartitions] = None,
        period_type: str = None,
        physical_columns: List[main_models.GetSummaryTableResponseBodyDataPhysicalColumns] = None,
        primary_keys: List[main_models.GetSummaryTableResponseBodyDataPrimaryKeys] = None,
        project_id: int = None,
    ):
        # The ID of the business unit to which the aggregate table belongs. Use this value when calling GetSummaryTable.
        self.biz_unit_id = biz_unit_id
        # The business description of the aggregate table.
        self.description = description
        # The development status of the aggregate table. Valid values: DRAFT (draft), DEVELOPING (developing), and SUBMITTED (submitted).
        self.dev_status = dev_status
        # The array of dimension table IDs that make up the statistical granularity.
        self.dim_ids = dim_ids
        # The Chinese name of the aggregate table.
        self.display_name = display_name
        # The Chinese name of the statistical granularity.
        self.granularity_display_name = granularity_display_name
        # The ID of the statistical granularity. You can use this ID to identify aggregate tables of the same granularity. Do not use it as a ModelId.
        self.granularity_id = granularity_id
        # The English name of the statistical granularity.
        self.granularity_name = granularity_name
        # The ID of the aggregate table. You can use this ID together with BizUnitId and Env to query details, or use it with ProjectId when taking the table offline or deleting it.
        self.model_id = model_id
        # The lifecycle settings of the aggregate table. This field is empty if not configured.
        self.model_lifecycle = model_lifecycle
        # The English name of the aggregate table.
        self.name = name
        # The list of partition fields. For the time partition type, see TimePartitionType.
        self.partitions = partitions
        # The period type of the aggregate table. Valid values: DAY (day), HOUR (hour), and MINUTE (minute).
        self.period_type = period_type
        # The physical columns and source mappings of the current aggregate table.
        self.physical_columns = physical_columns
        # The list of primary key fields of the aggregate table. The field order is identified by Sequence.
        self.primary_keys = primary_keys
        # The ID of the project to which the aggregate table belongs. Use this value when calling OfflineSummaryTable, DeleteSummaryTable, and the subsequent GetModelAsyncResult.
        self.project_id = project_id

    def validate(self):
        if self.partitions:
            for v1 in self.partitions:
                 if v1:
                    v1.validate()
        if self.physical_columns:
            for v1 in self.physical_columns:
                 if v1:
                    v1.validate()
        if self.primary_keys:
            for v1 in self.primary_keys:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.description is not None:
            result['Description'] = self.description

        if self.dev_status is not None:
            result['DevStatus'] = self.dev_status

        if self.dim_ids is not None:
            result['DimIds'] = self.dim_ids

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.granularity_display_name is not None:
            result['GranularityDisplayName'] = self.granularity_display_name

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.granularity_name is not None:
            result['GranularityName'] = self.granularity_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_lifecycle is not None:
            result['ModelLifecycle'] = self.model_lifecycle

        if self.name is not None:
            result['Name'] = self.name

        result['Partitions'] = []
        if self.partitions is not None:
            for k1 in self.partitions:
                result['Partitions'].append(k1.to_map() if k1 else None)

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        result['PhysicalColumns'] = []
        if self.physical_columns is not None:
            for k1 in self.physical_columns:
                result['PhysicalColumns'].append(k1.to_map() if k1 else None)

        result['PrimaryKeys'] = []
        if self.primary_keys is not None:
            for k1 in self.primary_keys:
                result['PrimaryKeys'].append(k1.to_map() if k1 else None)

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DevStatus') is not None:
            self.dev_status = m.get('DevStatus')

        if m.get('DimIds') is not None:
            self.dim_ids = m.get('DimIds')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('GranularityDisplayName') is not None:
            self.granularity_display_name = m.get('GranularityDisplayName')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('GranularityName') is not None:
            self.granularity_name = m.get('GranularityName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelLifecycle') is not None:
            self.model_lifecycle = m.get('ModelLifecycle')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.partitions = []
        if m.get('Partitions') is not None:
            for k1 in m.get('Partitions'):
                temp_model = main_models.GetSummaryTableResponseBodyDataPartitions()
                self.partitions.append(temp_model.from_map(k1))

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        self.physical_columns = []
        if m.get('PhysicalColumns') is not None:
            for k1 in m.get('PhysicalColumns'):
                temp_model = main_models.GetSummaryTableResponseBodyDataPhysicalColumns()
                self.physical_columns.append(temp_model.from_map(k1))

        self.primary_keys = []
        if m.get('PrimaryKeys') is not None:
            for k1 in m.get('PrimaryKeys'):
                temp_model = main_models.GetSummaryTableResponseBodyDataPrimaryKeys()
                self.primary_keys.append(temp_model.from_map(k1))

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class GetSummaryTableResponseBodyDataPrimaryKeys(DaraModel):
    def __init__(
        self,
        attribute_id: int = None,
        data_type: str = None,
        display_name: str = None,
        name: str = None,
        ref_dimension_id: int = None,
        ref_dimension_role: str = None,
        ref_dimension_role_display_name: str = None,
        sequence: int = None,
        time_partition_type: int = None,
    ):
        # The ID of the logical field, which is used to identify a primary key or partition field.
        self.attribute_id = attribute_id
        # The data type of the field. The specific type depends on the computing engine and field definition.
        self.data_type = data_type
        # The Chinese name of the primary key field.
        self.display_name = display_name
        # The English name of the primary key field.
        self.name = name
        # The ID of the associated dimension table. This field can be empty if no dimension table is associated.
        self.ref_dimension_id = ref_dimension_id
        # The English name of the role of the same dimension table in the current association.
        self.ref_dimension_role = ref_dimension_role
        # The Chinese name of the associated dimension role.
        self.ref_dimension_role_display_name = ref_dimension_role_display_name
        # The sequence of the field within its field group.
        self.sequence = sequence
        # The time partition type. Valid values: 1 (day), 2 (hour), and 3 (minute). This field can be empty for non-time partition fields.
        self.time_partition_type = time_partition_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        if self.ref_dimension_id is not None:
            result['RefDimensionId'] = self.ref_dimension_id

        if self.ref_dimension_role is not None:
            result['RefDimensionRole'] = self.ref_dimension_role

        if self.ref_dimension_role_display_name is not None:
            result['RefDimensionRoleDisplayName'] = self.ref_dimension_role_display_name

        if self.sequence is not None:
            result['Sequence'] = self.sequence

        if self.time_partition_type is not None:
            result['TimePartitionType'] = self.time_partition_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RefDimensionId') is not None:
            self.ref_dimension_id = m.get('RefDimensionId')

        if m.get('RefDimensionRole') is not None:
            self.ref_dimension_role = m.get('RefDimensionRole')

        if m.get('RefDimensionRoleDisplayName') is not None:
            self.ref_dimension_role_display_name = m.get('RefDimensionRoleDisplayName')

        if m.get('Sequence') is not None:
            self.sequence = m.get('Sequence')

        if m.get('TimePartitionType') is not None:
            self.time_partition_type = m.get('TimePartitionType')

        return self

class GetSummaryTableResponseBodyDataPhysicalColumns(DaraModel):
    def __init__(
        self,
        data_type: str = None,
        display_name: str = None,
        id: int = None,
        join_dim_id: int = None,
        name: str = None,
        partition_name: str = None,
        source_column_name: str = None,
        source_table_name: str = None,
    ):
        # The data type of the field. The specific type depends on the computing engine and field definition.
        self.data_type = data_type
        # The Chinese name of the physical column.
        self.display_name = display_name
        # The ID of the physical column, used to identify the physical field.
        self.id = id
        # The ID of the dimension table associated with the physical column. This field is empty if no association exists.
        self.join_dim_id = join_dim_id
        # The English name of the physical column.
        self.name = name
        # The name of the corresponding partition field.
        self.partition_name = partition_name
        # The name of the source column for the physical column.
        self.source_column_name = source_column_name
        # The name of the source table for the physical column.
        self.source_table_name = source_table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.id is not None:
            result['Id'] = self.id

        if self.join_dim_id is not None:
            result['JoinDimId'] = self.join_dim_id

        if self.name is not None:
            result['Name'] = self.name

        if self.partition_name is not None:
            result['PartitionName'] = self.partition_name

        if self.source_column_name is not None:
            result['SourceColumnName'] = self.source_column_name

        if self.source_table_name is not None:
            result['SourceTableName'] = self.source_table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('JoinDimId') is not None:
            self.join_dim_id = m.get('JoinDimId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PartitionName') is not None:
            self.partition_name = m.get('PartitionName')

        if m.get('SourceColumnName') is not None:
            self.source_column_name = m.get('SourceColumnName')

        if m.get('SourceTableName') is not None:
            self.source_table_name = m.get('SourceTableName')

        return self

class GetSummaryTableResponseBodyDataPartitions(DaraModel):
    def __init__(
        self,
        attribute_id: int = None,
        data_type: str = None,
        display_name: str = None,
        name: str = None,
        ref_dimension_id: int = None,
        ref_dimension_role: str = None,
        ref_dimension_role_display_name: str = None,
        sequence: int = None,
        time_partition_type: int = None,
    ):
        # The ID of the logical field, which is used to identify a primary key or partition field.
        self.attribute_id = attribute_id
        # The data type of the field. The specific type depends on the computing engine and field definition.
        self.data_type = data_type
        # The Chinese name of the partition field.
        self.display_name = display_name
        # The English name of the partition field.
        self.name = name
        # The ID of the associated dimension table. This field can be empty if no dimension table is associated.
        self.ref_dimension_id = ref_dimension_id
        # The English name of the role of the same dimension table in the current association.
        self.ref_dimension_role = ref_dimension_role
        # The Chinese name of the associated dimension role.
        self.ref_dimension_role_display_name = ref_dimension_role_display_name
        # The sequence of the field within its field group.
        self.sequence = sequence
        # The time partition type. Valid values: 1 (day), 2 (hour), and 3 (minute). This field can be empty for non-time partition fields.
        self.time_partition_type = time_partition_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        if self.ref_dimension_id is not None:
            result['RefDimensionId'] = self.ref_dimension_id

        if self.ref_dimension_role is not None:
            result['RefDimensionRole'] = self.ref_dimension_role

        if self.ref_dimension_role_display_name is not None:
            result['RefDimensionRoleDisplayName'] = self.ref_dimension_role_display_name

        if self.sequence is not None:
            result['Sequence'] = self.sequence

        if self.time_partition_type is not None:
            result['TimePartitionType'] = self.time_partition_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RefDimensionId') is not None:
            self.ref_dimension_id = m.get('RefDimensionId')

        if m.get('RefDimensionRole') is not None:
            self.ref_dimension_role = m.get('RefDimensionRole')

        if m.get('RefDimensionRoleDisplayName') is not None:
            self.ref_dimension_role_display_name = m.get('RefDimensionRoleDisplayName')

        if m.get('Sequence') is not None:
            self.sequence = m.get('Sequence')

        if m.get('TimePartitionType') is not None:
            self.time_partition_type = m.get('TimePartitionType')

        return self

