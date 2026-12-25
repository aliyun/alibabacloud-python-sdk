# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetDimTableResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetDimTableResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. OK indicates that the request is successful.
        self.code = code
        # The dimension table details.
        self.data = data
        # The HTTP status code returned by the backend.
        self.http_status_code = http_status_code
        # The error message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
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
            temp_model = main_models.GetDimTableResponseBodyData()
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

class GetDimTableResponseBodyData(DaraModel):
    def __init__(
        self,
        attribute_list: List[main_models.GetDimTableResponseBodyDataAttributeList] = None,
        child_dims: List[main_models.GetDimTableResponseBodyDataChildDims] = None,
        dim_dto: main_models.GetDimTableResponseBodyDataDimDTO = None,
        logical_table_schedule_config_json: str = None,
        parent_dim: main_models.GetDimTableResponseBodyDataParentDim = None,
    ):
        # The list of fields in the dimension table.
        self.attribute_list = attribute_list
        # The list of child dimensions.
        self.child_dims = child_dims
        # The basic information about the dimension table.
        self.dim_dto = dim_dto
        # The scheduling configuration string.
        self.logical_table_schedule_config_json = logical_table_schedule_config_json
        # The parent dimension information.
        self.parent_dim = parent_dim

    def validate(self):
        if self.attribute_list:
            for v1 in self.attribute_list:
                 if v1:
                    v1.validate()
        if self.child_dims:
            for v1 in self.child_dims:
                 if v1:
                    v1.validate()
        if self.dim_dto:
            self.dim_dto.validate()
        if self.parent_dim:
            self.parent_dim.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AttributeList'] = []
        if self.attribute_list is not None:
            for k1 in self.attribute_list:
                result['AttributeList'].append(k1.to_map() if k1 else None)

        result['ChildDims'] = []
        if self.child_dims is not None:
            for k1 in self.child_dims:
                result['ChildDims'].append(k1.to_map() if k1 else None)

        if self.dim_dto is not None:
            result['DimDTO'] = self.dim_dto.to_map()

        if self.logical_table_schedule_config_json is not None:
            result['LogicalTableScheduleConfigJson'] = self.logical_table_schedule_config_json

        if self.parent_dim is not None:
            result['ParentDim'] = self.parent_dim.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attribute_list = []
        if m.get('AttributeList') is not None:
            for k1 in m.get('AttributeList'):
                temp_model = main_models.GetDimTableResponseBodyDataAttributeList()
                self.attribute_list.append(temp_model.from_map(k1))

        self.child_dims = []
        if m.get('ChildDims') is not None:
            for k1 in m.get('ChildDims'):
                temp_model = main_models.GetDimTableResponseBodyDataChildDims()
                self.child_dims.append(temp_model.from_map(k1))

        if m.get('DimDTO') is not None:
            temp_model = main_models.GetDimTableResponseBodyDataDimDTO()
            self.dim_dto = temp_model.from_map(m.get('DimDTO'))

        if m.get('LogicalTableScheduleConfigJson') is not None:
            self.logical_table_schedule_config_json = m.get('LogicalTableScheduleConfigJson')

        if m.get('ParentDim') is not None:
            temp_model = main_models.GetDimTableResponseBodyDataParentDim()
            self.parent_dim = temp_model.from_map(m.get('ParentDim'))

        return self

class GetDimTableResponseBodyDataParentDim(DaraModel):
    def __init__(
        self,
        attribute_list: List[main_models.GetDimTableResponseBodyDataParentDimAttributeList] = None,
        cn: str = None,
        model_id: int = None,
        name: str = None,
    ):
        # The list of fields of the parent dimension.
        self.attribute_list = attribute_list
        # The Chinese name of the parent dimension.
        self.cn = cn
        # The parent dimension ID.
        self.model_id = model_id
        # The English name of the parent dimension.
        self.name = name

    def validate(self):
        if self.attribute_list:
            for v1 in self.attribute_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AttributeList'] = []
        if self.attribute_list is not None:
            for k1 in self.attribute_list:
                result['AttributeList'].append(k1.to_map() if k1 else None)

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attribute_list = []
        if m.get('AttributeList') is not None:
            for k1 in m.get('AttributeList'):
                temp_model = main_models.GetDimTableResponseBodyDataParentDimAttributeList()
                self.attribute_list.append(temp_model.from_map(k1))

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class GetDimTableResponseBodyDataParentDimAttributeList(DaraModel):
    def __init__(
        self,
        attribute_data_type: str = None,
        attribute_is_partition: bool = None,
        attribute_logic: str = None,
        attribute_scope: str = None,
        attribute_seq: int = None,
        attribute_type: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_process_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        dim_relation_dtolist: List[main_models.GetDimTableResponseBodyDataParentDimAttributeListDimRelationDTOList] = None,
        dimension_id: int = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_child_dependence: bool = None,
        has_online: bool = None,
        hot_val: float = None,
        id: int = None,
        is_fk: bool = None,
        is_not_null: bool = None,
        is_physical: bool = None,
        is_pk: bool = None,
        is_repeat: bool = None,
        is_unique: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        model_id: int = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        partition_seq: int = None,
        partition_type: int = None,
        recommend: bool = None,
        remark: str = None,
        status: int = None,
        table: str = None,
        tenant_id: int = None,
        type: int = None,
    ):
        # The data type of the field.
        self.attribute_data_type = attribute_data_type
        # Indicates whether the field is a partition field.
        self.attribute_is_partition = attribute_is_partition
        # The calculation logic of the field.
        self.attribute_logic = attribute_logic
        # The scope of the field.
        self.attribute_scope = attribute_scope
        # The order of the field.
        self.attribute_seq = attribute_seq
        # The code of the attribute type.
        self.attribute_type = attribute_type
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the business process to which the event belongs.
        self.biz_process_id = biz_process_id
        # The Chinese name of the field.
        self.cn = cn
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the field.
        self.des = des
        # The list of dimension relation information for the parent dimension field.
        self.dim_relation_dtolist = dim_relation_dtolist
        # The ID of the dimension.
        self.dimension_id = dimension_id
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Indicates whether a downstream dependency exists.
        self.has_child_dependence = has_child_dependence
        # Indicates whether online attributes exist.
        self.has_online = has_online
        # The popularity of the field.
        self.hot_val = hot_val
        # The ID of the field.
        self.id = id
        # Indicates whether the field is a foreign key.
        self.is_fk = is_fk
        # Indicates whether the field has a not null constraint.
        self.is_not_null = is_not_null
        # Indicates whether the field is a physical field.
        self.is_physical = is_physical
        # Indicates whether the field is a primary key.
        self.is_pk = is_pk
        # Indicates whether the field is duplicated with the parent dimension.
        self.is_repeat = is_repeat
        # Indicates whether the field has a unique constraint.
        self.is_unique = is_unique
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The ID of the model to which the field belongs.
        self.model_id = model_id
        # The English name of the field.
        self.name = name
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The sequence of the partition.
        self.partition_seq = partition_seq
        # The type of the time partition.
        self.partition_type = partition_type
        # Indicates whether the field is a recommended field.
        self.recommend = recommend
        # The remark of the field.
        self.remark = remark
        # The validation status of the field.
        self.status = status
        # The name of the source table.
        self.table = table
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id
        # The type code of the field.
        self.type = type

    def validate(self):
        if self.dim_relation_dtolist:
            for v1 in self.dim_relation_dtolist:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_data_type is not None:
            result['AttributeDataType'] = self.attribute_data_type

        if self.attribute_is_partition is not None:
            result['AttributeIsPartition'] = self.attribute_is_partition

        if self.attribute_logic is not None:
            result['AttributeLogic'] = self.attribute_logic

        if self.attribute_scope is not None:
            result['AttributeScope'] = self.attribute_scope

        if self.attribute_seq is not None:
            result['AttributeSeq'] = self.attribute_seq

        if self.attribute_type is not None:
            result['AttributeType'] = self.attribute_type

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_process_id is not None:
            result['BizProcessId'] = self.biz_process_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        result['DimRelationDTOList'] = []
        if self.dim_relation_dtolist is not None:
            for k1 in self.dim_relation_dtolist:
                result['DimRelationDTOList'].append(k1.to_map() if k1 else None)

        if self.dimension_id is not None:
            result['DimensionId'] = self.dimension_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_child_dependence is not None:
            result['HasChildDependence'] = self.has_child_dependence

        if self.has_online is not None:
            result['HasOnline'] = self.has_online

        if self.hot_val is not None:
            result['HotVal'] = self.hot_val

        if self.id is not None:
            result['Id'] = self.id

        if self.is_fk is not None:
            result['IsFk'] = self.is_fk

        if self.is_not_null is not None:
            result['IsNotNull'] = self.is_not_null

        if self.is_physical is not None:
            result['IsPhysical'] = self.is_physical

        if self.is_pk is not None:
            result['IsPk'] = self.is_pk

        if self.is_repeat is not None:
            result['IsRepeat'] = self.is_repeat

        if self.is_unique is not None:
            result['IsUnique'] = self.is_unique

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.partition_seq is not None:
            result['PartitionSeq'] = self.partition_seq

        if self.partition_type is not None:
            result['PartitionType'] = self.partition_type

        if self.recommend is not None:
            result['Recommend'] = self.recommend

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.status is not None:
            result['Status'] = self.status

        if self.table is not None:
            result['Table'] = self.table

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDataType') is not None:
            self.attribute_data_type = m.get('AttributeDataType')

        if m.get('AttributeIsPartition') is not None:
            self.attribute_is_partition = m.get('AttributeIsPartition')

        if m.get('AttributeLogic') is not None:
            self.attribute_logic = m.get('AttributeLogic')

        if m.get('AttributeScope') is not None:
            self.attribute_scope = m.get('AttributeScope')

        if m.get('AttributeSeq') is not None:
            self.attribute_seq = m.get('AttributeSeq')

        if m.get('AttributeType') is not None:
            self.attribute_type = m.get('AttributeType')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizProcessId') is not None:
            self.biz_process_id = m.get('BizProcessId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        self.dim_relation_dtolist = []
        if m.get('DimRelationDTOList') is not None:
            for k1 in m.get('DimRelationDTOList'):
                temp_model = main_models.GetDimTableResponseBodyDataParentDimAttributeListDimRelationDTOList()
                self.dim_relation_dtolist.append(temp_model.from_map(k1))

        if m.get('DimensionId') is not None:
            self.dimension_id = m.get('DimensionId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasChildDependence') is not None:
            self.has_child_dependence = m.get('HasChildDependence')

        if m.get('HasOnline') is not None:
            self.has_online = m.get('HasOnline')

        if m.get('HotVal') is not None:
            self.hot_val = m.get('HotVal')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsFk') is not None:
            self.is_fk = m.get('IsFk')

        if m.get('IsNotNull') is not None:
            self.is_not_null = m.get('IsNotNull')

        if m.get('IsPhysical') is not None:
            self.is_physical = m.get('IsPhysical')

        if m.get('IsPk') is not None:
            self.is_pk = m.get('IsPk')

        if m.get('IsRepeat') is not None:
            self.is_repeat = m.get('IsRepeat')

        if m.get('IsUnique') is not None:
            self.is_unique = m.get('IsUnique')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('PartitionSeq') is not None:
            self.partition_seq = m.get('PartitionSeq')

        if m.get('PartitionType') is not None:
            self.partition_type = m.get('PartitionType')

        if m.get('Recommend') is not None:
            self.recommend = m.get('Recommend')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetDimTableResponseBodyDataParentDimAttributeListDimRelationDTOList(DaraModel):
    def __init__(
        self,
        attribute_default_value: str = None,
        attribute_id: int = None,
        dim_id: int = None,
        have_denepency: bool = None,
        ref_biz_object_id: int = None,
        ref_dim_id: int = None,
        ref_dim_role: str = None,
        ref_dim_role_cn: str = None,
        ref_dimension_partition_mapping_type: str = None,
        relation_type: int = None,
        tenant_id: int = None,
    ):
        # The default value for the association.
        self.attribute_default_value = attribute_default_value
        # The ID of the logical attribute.
        self.attribute_id = attribute_id
        # The ID of the associated dimension.
        self.dim_id = dim_id
        # Indicates whether a dependency exists.
        self.have_denepency = have_denepency
        # The ID of the referenced business object.
        self.ref_biz_object_id = ref_biz_object_id
        # The ID of the referenced dimension.
        self.ref_dim_id = ref_dim_id
        # The associated dimension role.
        self.ref_dim_role = ref_dim_role
        # The Chinese name of the associated dimension role.
        self.ref_dim_role_cn = ref_dim_role_cn
        # The mapping method for the dimension partition.
        self.ref_dimension_partition_mapping_type = ref_dimension_partition_mapping_type
        # The handling method for unmatched associations.
        self.relation_type = relation_type
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_default_value is not None:
            result['AttributeDefaultValue'] = self.attribute_default_value

        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.dim_id is not None:
            result['DimId'] = self.dim_id

        if self.have_denepency is not None:
            result['HaveDenepency'] = self.have_denepency

        if self.ref_biz_object_id is not None:
            result['RefBizObjectId'] = self.ref_biz_object_id

        if self.ref_dim_id is not None:
            result['RefDimId'] = self.ref_dim_id

        if self.ref_dim_role is not None:
            result['RefDimRole'] = self.ref_dim_role

        if self.ref_dim_role_cn is not None:
            result['RefDimRoleCn'] = self.ref_dim_role_cn

        if self.ref_dimension_partition_mapping_type is not None:
            result['RefDimensionPartitionMappingType'] = self.ref_dimension_partition_mapping_type

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDefaultValue') is not None:
            self.attribute_default_value = m.get('AttributeDefaultValue')

        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('DimId') is not None:
            self.dim_id = m.get('DimId')

        if m.get('HaveDenepency') is not None:
            self.have_denepency = m.get('HaveDenepency')

        if m.get('RefBizObjectId') is not None:
            self.ref_biz_object_id = m.get('RefBizObjectId')

        if m.get('RefDimId') is not None:
            self.ref_dim_id = m.get('RefDimId')

        if m.get('RefDimRole') is not None:
            self.ref_dim_role = m.get('RefDimRole')

        if m.get('RefDimRoleCn') is not None:
            self.ref_dim_role_cn = m.get('RefDimRoleCn')

        if m.get('RefDimensionPartitionMappingType') is not None:
            self.ref_dimension_partition_mapping_type = m.get('RefDimensionPartitionMappingType')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDimTableResponseBodyDataDimDTO(DaraModel):
    def __init__(
        self,
        allow_rebuild: bool = None,
        asset_owner_id: str = None,
        asset_owner_name: str = None,
        attribute_id: int = None,
        biz_object_id: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_cn: str = None,
        biz_unit_id: int = None,
        biz_unit_name: str = None,
        bridge_dim_ids: List[int] = None,
        cn: str = None,
        column_data_type: str = None,
        compute_type: str = None,
        data_domain: main_models.GetDimTableResponseBodyDataDimDTODataDomain = None,
        data_owner: str = None,
        data_owner_name: str = None,
        derived_index_partition: str = None,
        des: str = None,
        design_archive_logic: str = None,
        design_gmt_create: str = None,
        design_gmt_modified: str = None,
        design_is_archive: bool = None,
        design_last_modifier: str = None,
        design_lifecycle: int = None,
        design_owner: str = None,
        design_status: str = None,
        dev_owner_id: str = None,
        dev_owner_name: str = None,
        dim_column_desc: str = None,
        dim_column_name: str = None,
        dimension_pk: str = None,
        dimension_pk_cn: str = None,
        dimension_pk_data_type: str = None,
        dimension_pk_id: int = None,
        dimension_pk_logic: str = None,
        dimension_pk_source_table: str = None,
        dimension_type: str = None,
        enum_dimension_value_list: List[main_models.GetDimTableResponseBodyDataDimDTOEnumDimensionValueList] = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_prod_dim_table: bool = None,
        id: int = None,
        is_composite_pk: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        level_config: main_models.GetDimTableResponseBodyDataDimDTOLevelConfig = None,
        main_dim_id: int = None,
        name: str = None,
        need_publish: bool = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        parent_dimension_id: int = None,
        period_type: str = None,
        physical_column_exist: bool = None,
        project_cn: str = None,
        project_id: int = None,
        project_name: str = None,
        role_cn_for_index: str = None,
        role_for_index: str = None,
        status: int = None,
        tenant_id: int = None,
    ):
        # Specifies whether version upgrade is allowed.
        self.allow_rebuild = allow_rebuild
        # The ID of the asset owner.
        self.asset_owner_id = asset_owner_id
        # The name of the asset owner.
        self.asset_owner_name = asset_owner_name
        # The ID of the dimension mapping attribute.
        self.attribute_id = attribute_id
        # The business object ID.
        self.biz_object_id = biz_object_id
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The Chinese name of the business unit.
        self.biz_unit_cn = biz_unit_cn
        # The ID of the business unit.
        self.biz_unit_id = biz_unit_id
        # The English name of the business unit.
        self.biz_unit_name = biz_unit_name
        # The list of dimensions.
        self.bridge_dim_ids = bridge_dim_ids
        # The Chinese name of the dimension table.
        self.cn = cn
        # The type of the mapping column.
        self.column_data_type = column_data_type
        # The calculation method of the dimension.
        self.compute_type = compute_type
        # The data domain information.
        self.data_domain = data_domain
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The partitioning policy for derived metrics.
        self.derived_index_partition = derived_index_partition
        # The description of the dimension table.
        self.des = des
        # The archiving logic.
        self.design_archive_logic = design_archive_logic
        # The design creation time.
        self.design_gmt_create = design_gmt_create
        # The design modification time.
        self.design_gmt_modified = design_gmt_modified
        # Specifies whether archiving is enabled.
        self.design_is_archive = design_is_archive
        # The ID of the last design modifier.
        self.design_last_modifier = design_last_modifier
        # The design lifecycle.
        self.design_lifecycle = design_lifecycle
        # The ID of the design owner.
        self.design_owner = design_owner
        # The design status.
        self.design_status = design_status
        # The development owner ID.
        self.dev_owner_id = dev_owner_id
        # The name of the development owner.
        self.dev_owner_name = dev_owner_name
        # The description of the dimension column.
        self.dim_column_desc = dim_column_desc
        # The name of the dimension column.
        self.dim_column_name = dim_column_name
        # The name of the dimension primary key.
        self.dimension_pk = dimension_pk
        # The Chinese name of the dimension primary key.
        self.dimension_pk_cn = dimension_pk_cn
        # The data type of the primary key.
        self.dimension_pk_data_type = dimension_pk_data_type
        # The ID of the primary key attribute.
        self.dimension_pk_id = dimension_pk_id
        # The calculation logic of the primary key.
        self.dimension_pk_logic = dimension_pk_logic
        # The source table of the primary key.
        self.dimension_pk_source_table = dimension_pk_source_table
        # The type of the dimension.
        self.dimension_type = dimension_type
        # The list of dimension enumeration values.
        self.enum_dimension_value_list = enum_dimension_value_list
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Specifies whether a production dimension already exists.
        self.has_prod_dim_table = has_prod_dim_table
        # The ID of the dimension table.
        self.id = id
        # Specifies whether it is a composite primary key.
        self.is_composite_pk = is_composite_pk
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The dimension hierarchy configuration information.
        self.level_config = level_config
        # The main dimension ID.
        self.main_dim_id = main_dim_id
        # The English name of the dimension table.
        self.name = name
        # Specifies whether publishing is required.
        self.need_publish = need_publish
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The parent dimension ID.
        self.parent_dimension_id = parent_dimension_id
        # The dimension calculation period.
        self.period_type = period_type
        # Specifies whether the physical column exists.
        self.physical_column_exist = physical_column_exist
        # The Chinese name of the project.
        self.project_cn = project_cn
        # The ID of the project.
        self.project_id = project_id
        # The English name of the project.
        self.project_name = project_name
        # The Chinese name of the metric dimension role.
        self.role_cn_for_index = role_cn_for_index
        # The metric dimension role.
        self.role_for_index = role_for_index
        # The development status.
        self.status = status
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id

    def validate(self):
        if self.data_domain:
            self.data_domain.validate()
        if self.enum_dimension_value_list:
            for v1 in self.enum_dimension_value_list:
                 if v1:
                    v1.validate()
        if self.level_config:
            self.level_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_rebuild is not None:
            result['AllowRebuild'] = self.allow_rebuild

        if self.asset_owner_id is not None:
            result['AssetOwnerId'] = self.asset_owner_id

        if self.asset_owner_name is not None:
            result['AssetOwnerName'] = self.asset_owner_name

        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.biz_object_id is not None:
            result['BizObjectId'] = self.biz_object_id

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_unit_cn is not None:
            result['BizUnitCn'] = self.biz_unit_cn

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.biz_unit_name is not None:
            result['BizUnitName'] = self.biz_unit_name

        if self.bridge_dim_ids is not None:
            result['BridgeDimIds'] = self.bridge_dim_ids

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.column_data_type is not None:
            result['ColumnDataType'] = self.column_data_type

        if self.compute_type is not None:
            result['ComputeType'] = self.compute_type

        if self.data_domain is not None:
            result['DataDomain'] = self.data_domain.to_map()

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.derived_index_partition is not None:
            result['DerivedIndexPartition'] = self.derived_index_partition

        if self.des is not None:
            result['Des'] = self.des

        if self.design_archive_logic is not None:
            result['DesignArchiveLogic'] = self.design_archive_logic

        if self.design_gmt_create is not None:
            result['DesignGmtCreate'] = self.design_gmt_create

        if self.design_gmt_modified is not None:
            result['DesignGmtModified'] = self.design_gmt_modified

        if self.design_is_archive is not None:
            result['DesignIsArchive'] = self.design_is_archive

        if self.design_last_modifier is not None:
            result['DesignLastModifier'] = self.design_last_modifier

        if self.design_lifecycle is not None:
            result['DesignLifecycle'] = self.design_lifecycle

        if self.design_owner is not None:
            result['DesignOwner'] = self.design_owner

        if self.design_status is not None:
            result['DesignStatus'] = self.design_status

        if self.dev_owner_id is not None:
            result['DevOwnerId'] = self.dev_owner_id

        if self.dev_owner_name is not None:
            result['DevOwnerName'] = self.dev_owner_name

        if self.dim_column_desc is not None:
            result['DimColumnDesc'] = self.dim_column_desc

        if self.dim_column_name is not None:
            result['DimColumnName'] = self.dim_column_name

        if self.dimension_pk is not None:
            result['DimensionPk'] = self.dimension_pk

        if self.dimension_pk_cn is not None:
            result['DimensionPkCn'] = self.dimension_pk_cn

        if self.dimension_pk_data_type is not None:
            result['DimensionPkDataType'] = self.dimension_pk_data_type

        if self.dimension_pk_id is not None:
            result['DimensionPkId'] = self.dimension_pk_id

        if self.dimension_pk_logic is not None:
            result['DimensionPkLogic'] = self.dimension_pk_logic

        if self.dimension_pk_source_table is not None:
            result['DimensionPkSourceTable'] = self.dimension_pk_source_table

        if self.dimension_type is not None:
            result['DimensionType'] = self.dimension_type

        result['EnumDimensionValueList'] = []
        if self.enum_dimension_value_list is not None:
            for k1 in self.enum_dimension_value_list:
                result['EnumDimensionValueList'].append(k1.to_map() if k1 else None)

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_prod_dim_table is not None:
            result['HasProdDimTable'] = self.has_prod_dim_table

        if self.id is not None:
            result['Id'] = self.id

        if self.is_composite_pk is not None:
            result['IsCompositePk'] = self.is_composite_pk

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.level_config is not None:
            result['LevelConfig'] = self.level_config.to_map()

        if self.main_dim_id is not None:
            result['MainDimId'] = self.main_dim_id

        if self.name is not None:
            result['Name'] = self.name

        if self.need_publish is not None:
            result['NeedPublish'] = self.need_publish

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.parent_dimension_id is not None:
            result['ParentDimensionId'] = self.parent_dimension_id

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.physical_column_exist is not None:
            result['PhysicalColumnExist'] = self.physical_column_exist

        if self.project_cn is not None:
            result['ProjectCn'] = self.project_cn

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.role_cn_for_index is not None:
            result['RoleCnForIndex'] = self.role_cn_for_index

        if self.role_for_index is not None:
            result['RoleForIndex'] = self.role_for_index

        if self.status is not None:
            result['Status'] = self.status

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowRebuild') is not None:
            self.allow_rebuild = m.get('AllowRebuild')

        if m.get('AssetOwnerId') is not None:
            self.asset_owner_id = m.get('AssetOwnerId')

        if m.get('AssetOwnerName') is not None:
            self.asset_owner_name = m.get('AssetOwnerName')

        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('BizObjectId') is not None:
            self.biz_object_id = m.get('BizObjectId')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizUnitCn') is not None:
            self.biz_unit_cn = m.get('BizUnitCn')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('BizUnitName') is not None:
            self.biz_unit_name = m.get('BizUnitName')

        if m.get('BridgeDimIds') is not None:
            self.bridge_dim_ids = m.get('BridgeDimIds')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('ColumnDataType') is not None:
            self.column_data_type = m.get('ColumnDataType')

        if m.get('ComputeType') is not None:
            self.compute_type = m.get('ComputeType')

        if m.get('DataDomain') is not None:
            temp_model = main_models.GetDimTableResponseBodyDataDimDTODataDomain()
            self.data_domain = temp_model.from_map(m.get('DataDomain'))

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('DerivedIndexPartition') is not None:
            self.derived_index_partition = m.get('DerivedIndexPartition')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('DesignArchiveLogic') is not None:
            self.design_archive_logic = m.get('DesignArchiveLogic')

        if m.get('DesignGmtCreate') is not None:
            self.design_gmt_create = m.get('DesignGmtCreate')

        if m.get('DesignGmtModified') is not None:
            self.design_gmt_modified = m.get('DesignGmtModified')

        if m.get('DesignIsArchive') is not None:
            self.design_is_archive = m.get('DesignIsArchive')

        if m.get('DesignLastModifier') is not None:
            self.design_last_modifier = m.get('DesignLastModifier')

        if m.get('DesignLifecycle') is not None:
            self.design_lifecycle = m.get('DesignLifecycle')

        if m.get('DesignOwner') is not None:
            self.design_owner = m.get('DesignOwner')

        if m.get('DesignStatus') is not None:
            self.design_status = m.get('DesignStatus')

        if m.get('DevOwnerId') is not None:
            self.dev_owner_id = m.get('DevOwnerId')

        if m.get('DevOwnerName') is not None:
            self.dev_owner_name = m.get('DevOwnerName')

        if m.get('DimColumnDesc') is not None:
            self.dim_column_desc = m.get('DimColumnDesc')

        if m.get('DimColumnName') is not None:
            self.dim_column_name = m.get('DimColumnName')

        if m.get('DimensionPk') is not None:
            self.dimension_pk = m.get('DimensionPk')

        if m.get('DimensionPkCn') is not None:
            self.dimension_pk_cn = m.get('DimensionPkCn')

        if m.get('DimensionPkDataType') is not None:
            self.dimension_pk_data_type = m.get('DimensionPkDataType')

        if m.get('DimensionPkId') is not None:
            self.dimension_pk_id = m.get('DimensionPkId')

        if m.get('DimensionPkLogic') is not None:
            self.dimension_pk_logic = m.get('DimensionPkLogic')

        if m.get('DimensionPkSourceTable') is not None:
            self.dimension_pk_source_table = m.get('DimensionPkSourceTable')

        if m.get('DimensionType') is not None:
            self.dimension_type = m.get('DimensionType')

        self.enum_dimension_value_list = []
        if m.get('EnumDimensionValueList') is not None:
            for k1 in m.get('EnumDimensionValueList'):
                temp_model = main_models.GetDimTableResponseBodyDataDimDTOEnumDimensionValueList()
                self.enum_dimension_value_list.append(temp_model.from_map(k1))

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasProdDimTable') is not None:
            self.has_prod_dim_table = m.get('HasProdDimTable')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsCompositePk') is not None:
            self.is_composite_pk = m.get('IsCompositePk')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('LevelConfig') is not None:
            temp_model = main_models.GetDimTableResponseBodyDataDimDTOLevelConfig()
            self.level_config = temp_model.from_map(m.get('LevelConfig'))

        if m.get('MainDimId') is not None:
            self.main_dim_id = m.get('MainDimId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NeedPublish') is not None:
            self.need_publish = m.get('NeedPublish')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('ParentDimensionId') is not None:
            self.parent_dimension_id = m.get('ParentDimensionId')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('PhysicalColumnExist') is not None:
            self.physical_column_exist = m.get('PhysicalColumnExist')

        if m.get('ProjectCn') is not None:
            self.project_cn = m.get('ProjectCn')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('RoleCnForIndex') is not None:
            self.role_cn_for_index = m.get('RoleCnForIndex')

        if m.get('RoleForIndex') is not None:
            self.role_for_index = m.get('RoleForIndex')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDimTableResponseBodyDataDimDTOLevelConfig(DaraModel):
    def __init__(
        self,
        child_field_name: str = None,
        cn: str = None,
        des: str = None,
        dimension_list: List[int] = None,
        empty_level_default_value: str = None,
        filter_condition: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_leaf: bool = None,
        id: int = None,
        last_modifier: str = None,
        max_level: int = None,
        mid_table_name: str = None,
        name: str = None,
        naming_field_cn: str = None,
        naming_field_name: str = None,
        owner: str = None,
        parent_field_name: str = None,
        project_id: int = None,
        project_name: str = None,
        root_condition: str = None,
        source_pk: str = None,
        source_pk_cn: str = None,
        source_pk_data_type: str = None,
        source_table_name: str = None,
        status: int = None,
        tenant_id: int = None,
    ):
        # The name of the child node field.
        self.child_field_name = child_field_name
        # The Chinese name of the hierarchy configuration.
        self.cn = cn
        # The description of the hierarchy configuration.
        self.des = des
        # The list of dimensions.
        self.dimension_list = dimension_list
        # The default value for empty hierarchy levels.
        self.empty_level_default_value = empty_level_default_value
        # The filter condition for the hierarchy.
        self.filter_condition = filter_condition
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Specifies whether the hierarchy includes leaf nodes.
        self.has_leaf = has_leaf
        # The ID of the hierarchy configuration.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The maximum number of levels.
        self.max_level = max_level
        # The name of the intermediate table for the hierarchy.
        self.mid_table_name = mid_table_name
        # The English name of the hierarchy configuration.
        self.name = name
        # The Chinese name of the naming field.
        self.naming_field_cn = naming_field_cn
        # The English name of the naming field.
        self.naming_field_name = naming_field_name
        # The ID of the owner.
        self.owner = owner
        # The name of the parent node field.
        self.parent_field_name = parent_field_name
        # The ID of the project.
        self.project_id = project_id
        # The English name of the project.
        self.project_name = project_name
        # The condition for the root node.
        self.root_condition = root_condition
        # The source primary key field.
        self.source_pk = source_pk
        # The Chinese name of the source primary key.
        self.source_pk_cn = source_pk_cn
        # The data type of the source primary key.
        self.source_pk_data_type = source_pk_data_type
        # The source table for the hierarchy.
        self.source_table_name = source_table_name
        # The development status.
        self.status = status
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.child_field_name is not None:
            result['ChildFieldName'] = self.child_field_name

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.des is not None:
            result['Des'] = self.des

        if self.dimension_list is not None:
            result['DimensionList'] = self.dimension_list

        if self.empty_level_default_value is not None:
            result['EmptyLevelDefaultValue'] = self.empty_level_default_value

        if self.filter_condition is not None:
            result['FilterCondition'] = self.filter_condition

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_leaf is not None:
            result['HasLeaf'] = self.has_leaf

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.max_level is not None:
            result['MaxLevel'] = self.max_level

        if self.mid_table_name is not None:
            result['MidTableName'] = self.mid_table_name

        if self.name is not None:
            result['Name'] = self.name

        if self.naming_field_cn is not None:
            result['NamingFieldCn'] = self.naming_field_cn

        if self.naming_field_name is not None:
            result['NamingFieldName'] = self.naming_field_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.parent_field_name is not None:
            result['ParentFieldName'] = self.parent_field_name

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.root_condition is not None:
            result['RootCondition'] = self.root_condition

        if self.source_pk is not None:
            result['SourcePk'] = self.source_pk

        if self.source_pk_cn is not None:
            result['SourcePkCn'] = self.source_pk_cn

        if self.source_pk_data_type is not None:
            result['SourcePkDataType'] = self.source_pk_data_type

        if self.source_table_name is not None:
            result['SourceTableName'] = self.source_table_name

        if self.status is not None:
            result['Status'] = self.status

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChildFieldName') is not None:
            self.child_field_name = m.get('ChildFieldName')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('DimensionList') is not None:
            self.dimension_list = m.get('DimensionList')

        if m.get('EmptyLevelDefaultValue') is not None:
            self.empty_level_default_value = m.get('EmptyLevelDefaultValue')

        if m.get('FilterCondition') is not None:
            self.filter_condition = m.get('FilterCondition')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasLeaf') is not None:
            self.has_leaf = m.get('HasLeaf')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('MaxLevel') is not None:
            self.max_level = m.get('MaxLevel')

        if m.get('MidTableName') is not None:
            self.mid_table_name = m.get('MidTableName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NamingFieldCn') is not None:
            self.naming_field_cn = m.get('NamingFieldCn')

        if m.get('NamingFieldName') is not None:
            self.naming_field_name = m.get('NamingFieldName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('ParentFieldName') is not None:
            self.parent_field_name = m.get('ParentFieldName')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('RootCondition') is not None:
            self.root_condition = m.get('RootCondition')

        if m.get('SourcePk') is not None:
            self.source_pk = m.get('SourcePk')

        if m.get('SourcePkCn') is not None:
            self.source_pk_cn = m.get('SourcePkCn')

        if m.get('SourcePkDataType') is not None:
            self.source_pk_data_type = m.get('SourcePkDataType')

        if m.get('SourceTableName') is not None:
            self.source_table_name = m.get('SourceTableName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDimTableResponseBodyDataDimDTOEnumDimensionValueList(DaraModel):
    def __init__(
        self,
        cn: str = None,
        des: str = None,
        dimension_id: int = None,
        enum_desc: str = None,
        enum_value: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        owner: str = None,
        owner_name: str = None,
        tenant_id: int = None,
    ):
        # The Chinese name of the enumeration member.
        self.cn = cn
        # The description of the enumeration member.
        self.des = des
        # The ID of the dimension.
        self.dimension_id = dimension_id
        # The description of the enumeration value.
        self.enum_desc = enum_desc
        # The enumeration code.
        self.enum_value = enum_value
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The ID of the enumeration member.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The English name of the enumeration member.
        self.name = name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cn is not None:
            result['Cn'] = self.cn

        if self.des is not None:
            result['Des'] = self.des

        if self.dimension_id is not None:
            result['DimensionId'] = self.dimension_id

        if self.enum_desc is not None:
            result['EnumDesc'] = self.enum_desc

        if self.enum_value is not None:
            result['EnumValue'] = self.enum_value

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.name is not None:
            result['Name'] = self.name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('DimensionId') is not None:
            self.dimension_id = m.get('DimensionId')

        if m.get('EnumDesc') is not None:
            self.enum_desc = m.get('EnumDesc')

        if m.get('EnumValue') is not None:
            self.enum_value = m.get('EnumValue')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDimTableResponseBodyDataDimDTODataDomain(DaraModel):
    def __init__(
        self,
        abbreviation: str = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        full_cn: str = None,
        full_name: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        parent_data_domain_id: int = None,
        tenant_id: int = None,
    ):
        # The abbreviation of the data domain.
        self.abbreviation = abbreviation
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the business unit.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the data domain.
        self.cn = cn
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the data domain.
        self.des = des
        # The full Chinese name of the data domain.
        self.full_cn = full_cn
        # The full English name of the data domain.
        self.full_name = full_name
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The ID of the data domain.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The English name of the data domain.
        self.name = name
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The ID of the parent data domain.
        self.parent_data_domain_id = parent_data_domain_id
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.abbreviation is not None:
            result['Abbreviation'] = self.abbreviation

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        if self.full_cn is not None:
            result['FullCn'] = self.full_cn

        if self.full_name is not None:
            result['FullName'] = self.full_name

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.name is not None:
            result['Name'] = self.name

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.parent_data_domain_id is not None:
            result['ParentDataDomainId'] = self.parent_data_domain_id

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Abbreviation') is not None:
            self.abbreviation = m.get('Abbreviation')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('FullCn') is not None:
            self.full_cn = m.get('FullCn')

        if m.get('FullName') is not None:
            self.full_name = m.get('FullName')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('ParentDataDomainId') is not None:
            self.parent_data_domain_id = m.get('ParentDataDomainId')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDimTableResponseBodyDataChildDims(DaraModel):
    def __init__(
        self,
        attribute_list: List[main_models.GetDimTableResponseBodyDataChildDimsAttributeList] = None,
        cn: str = None,
        model_id: int = None,
        name: str = None,
    ):
        # The list of fields in the child dimension.
        self.attribute_list = attribute_list
        # The Chinese name of the child dimension.
        self.cn = cn
        # The ID of the child dimension.
        self.model_id = model_id
        # The English name of the child dimension.
        self.name = name

    def validate(self):
        if self.attribute_list:
            for v1 in self.attribute_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AttributeList'] = []
        if self.attribute_list is not None:
            for k1 in self.attribute_list:
                result['AttributeList'].append(k1.to_map() if k1 else None)

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attribute_list = []
        if m.get('AttributeList') is not None:
            for k1 in m.get('AttributeList'):
                temp_model = main_models.GetDimTableResponseBodyDataChildDimsAttributeList()
                self.attribute_list.append(temp_model.from_map(k1))

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class GetDimTableResponseBodyDataChildDimsAttributeList(DaraModel):
    def __init__(
        self,
        attribute_data_type: str = None,
        attribute_is_partition: bool = None,
        attribute_logic: str = None,
        attribute_scope: str = None,
        attribute_seq: int = None,
        attribute_type: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_process_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        dim_relation_dtolist: List[main_models.GetDimTableResponseBodyDataChildDimsAttributeListDimRelationDTOList] = None,
        dimension_id: int = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_child_dependence: bool = None,
        has_online: bool = None,
        hot_val: float = None,
        id: int = None,
        is_fk: bool = None,
        is_not_null: bool = None,
        is_physical: bool = None,
        is_pk: bool = None,
        is_repeat: bool = None,
        is_unique: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        model_id: int = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        partition_seq: int = None,
        partition_type: int = None,
        recommend: bool = None,
        remark: str = None,
        status: int = None,
        table: str = None,
        tenant_id: int = None,
        type: int = None,
    ):
        # The data type of the field.
        self.attribute_data_type = attribute_data_type
        # Indicates whether the field is a partition field.
        self.attribute_is_partition = attribute_is_partition
        # The calculation logic of the field.
        self.attribute_logic = attribute_logic
        # The scope of the field.
        self.attribute_scope = attribute_scope
        # The order of the field.
        self.attribute_seq = attribute_seq
        # The code of the attribute type.
        self.attribute_type = attribute_type
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the business process to which the event belongs.
        self.biz_process_id = biz_process_id
        # The Chinese name of the field.
        self.cn = cn
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the field.
        self.des = des
        # The list of dimension relation information for the child dimension field.
        self.dim_relation_dtolist = dim_relation_dtolist
        # The ID of the dimension.
        self.dimension_id = dimension_id
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Indicates whether a downstream dependency exists.
        self.has_child_dependence = has_child_dependence
        # Indicates whether online attributes exist.
        self.has_online = has_online
        # The popularity of the field.
        self.hot_val = hot_val
        # The ID of the field.
        self.id = id
        # Indicates whether the field is a foreign key.
        self.is_fk = is_fk
        # Indicates whether the field has a not null constraint.
        self.is_not_null = is_not_null
        # Indicates whether the field is a physical field.
        self.is_physical = is_physical
        # Indicates whether the field is a primary key.
        self.is_pk = is_pk
        # Indicates whether the field is duplicated with the parent dimension.
        self.is_repeat = is_repeat
        # Indicates whether the field has a unique constraint.
        self.is_unique = is_unique
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The ID of the model to which the field belongs.
        self.model_id = model_id
        # The English name of the field.
        self.name = name
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The sequence of the partition.
        self.partition_seq = partition_seq
        # The type of the time partition.
        self.partition_type = partition_type
        # Indicates whether the field is a recommended field.
        self.recommend = recommend
        # The remark of the field.
        self.remark = remark
        # The validation status of the field.
        self.status = status
        # The name of the source table.
        self.table = table
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id
        # The type code of the field.
        self.type = type

    def validate(self):
        if self.dim_relation_dtolist:
            for v1 in self.dim_relation_dtolist:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_data_type is not None:
            result['AttributeDataType'] = self.attribute_data_type

        if self.attribute_is_partition is not None:
            result['AttributeIsPartition'] = self.attribute_is_partition

        if self.attribute_logic is not None:
            result['AttributeLogic'] = self.attribute_logic

        if self.attribute_scope is not None:
            result['AttributeScope'] = self.attribute_scope

        if self.attribute_seq is not None:
            result['AttributeSeq'] = self.attribute_seq

        if self.attribute_type is not None:
            result['AttributeType'] = self.attribute_type

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_process_id is not None:
            result['BizProcessId'] = self.biz_process_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        result['DimRelationDTOList'] = []
        if self.dim_relation_dtolist is not None:
            for k1 in self.dim_relation_dtolist:
                result['DimRelationDTOList'].append(k1.to_map() if k1 else None)

        if self.dimension_id is not None:
            result['DimensionId'] = self.dimension_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_child_dependence is not None:
            result['HasChildDependence'] = self.has_child_dependence

        if self.has_online is not None:
            result['HasOnline'] = self.has_online

        if self.hot_val is not None:
            result['HotVal'] = self.hot_val

        if self.id is not None:
            result['Id'] = self.id

        if self.is_fk is not None:
            result['IsFk'] = self.is_fk

        if self.is_not_null is not None:
            result['IsNotNull'] = self.is_not_null

        if self.is_physical is not None:
            result['IsPhysical'] = self.is_physical

        if self.is_pk is not None:
            result['IsPk'] = self.is_pk

        if self.is_repeat is not None:
            result['IsRepeat'] = self.is_repeat

        if self.is_unique is not None:
            result['IsUnique'] = self.is_unique

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.partition_seq is not None:
            result['PartitionSeq'] = self.partition_seq

        if self.partition_type is not None:
            result['PartitionType'] = self.partition_type

        if self.recommend is not None:
            result['Recommend'] = self.recommend

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.status is not None:
            result['Status'] = self.status

        if self.table is not None:
            result['Table'] = self.table

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDataType') is not None:
            self.attribute_data_type = m.get('AttributeDataType')

        if m.get('AttributeIsPartition') is not None:
            self.attribute_is_partition = m.get('AttributeIsPartition')

        if m.get('AttributeLogic') is not None:
            self.attribute_logic = m.get('AttributeLogic')

        if m.get('AttributeScope') is not None:
            self.attribute_scope = m.get('AttributeScope')

        if m.get('AttributeSeq') is not None:
            self.attribute_seq = m.get('AttributeSeq')

        if m.get('AttributeType') is not None:
            self.attribute_type = m.get('AttributeType')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizProcessId') is not None:
            self.biz_process_id = m.get('BizProcessId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        self.dim_relation_dtolist = []
        if m.get('DimRelationDTOList') is not None:
            for k1 in m.get('DimRelationDTOList'):
                temp_model = main_models.GetDimTableResponseBodyDataChildDimsAttributeListDimRelationDTOList()
                self.dim_relation_dtolist.append(temp_model.from_map(k1))

        if m.get('DimensionId') is not None:
            self.dimension_id = m.get('DimensionId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasChildDependence') is not None:
            self.has_child_dependence = m.get('HasChildDependence')

        if m.get('HasOnline') is not None:
            self.has_online = m.get('HasOnline')

        if m.get('HotVal') is not None:
            self.hot_val = m.get('HotVal')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsFk') is not None:
            self.is_fk = m.get('IsFk')

        if m.get('IsNotNull') is not None:
            self.is_not_null = m.get('IsNotNull')

        if m.get('IsPhysical') is not None:
            self.is_physical = m.get('IsPhysical')

        if m.get('IsPk') is not None:
            self.is_pk = m.get('IsPk')

        if m.get('IsRepeat') is not None:
            self.is_repeat = m.get('IsRepeat')

        if m.get('IsUnique') is not None:
            self.is_unique = m.get('IsUnique')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('PartitionSeq') is not None:
            self.partition_seq = m.get('PartitionSeq')

        if m.get('PartitionType') is not None:
            self.partition_type = m.get('PartitionType')

        if m.get('Recommend') is not None:
            self.recommend = m.get('Recommend')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetDimTableResponseBodyDataChildDimsAttributeListDimRelationDTOList(DaraModel):
    def __init__(
        self,
        attribute_default_value: str = None,
        attribute_id: int = None,
        dim_id: int = None,
        have_denepency: bool = None,
        ref_biz_object_id: int = None,
        ref_dim_id: int = None,
        ref_dim_role: str = None,
        ref_dim_role_cn: str = None,
        ref_dimension_partition_mapping_type: str = None,
        relation_type: int = None,
        tenant_id: int = None,
    ):
        # The default value for the association.
        self.attribute_default_value = attribute_default_value
        # The ID of the logical attribute.
        self.attribute_id = attribute_id
        # The ID of the associated dimension.
        self.dim_id = dim_id
        # Indicates whether a dependency exists.
        self.have_denepency = have_denepency
        # The ID of the referenced business object.
        self.ref_biz_object_id = ref_biz_object_id
        # The ID of the referenced dimension.
        self.ref_dim_id = ref_dim_id
        # The associated dimension role.
        self.ref_dim_role = ref_dim_role
        # The Chinese name of the associated dimension role.
        self.ref_dim_role_cn = ref_dim_role_cn
        # The mapping method for the dimension partition.
        self.ref_dimension_partition_mapping_type = ref_dimension_partition_mapping_type
        # The handling method for unmatched associations.
        self.relation_type = relation_type
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_default_value is not None:
            result['AttributeDefaultValue'] = self.attribute_default_value

        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.dim_id is not None:
            result['DimId'] = self.dim_id

        if self.have_denepency is not None:
            result['HaveDenepency'] = self.have_denepency

        if self.ref_biz_object_id is not None:
            result['RefBizObjectId'] = self.ref_biz_object_id

        if self.ref_dim_id is not None:
            result['RefDimId'] = self.ref_dim_id

        if self.ref_dim_role is not None:
            result['RefDimRole'] = self.ref_dim_role

        if self.ref_dim_role_cn is not None:
            result['RefDimRoleCn'] = self.ref_dim_role_cn

        if self.ref_dimension_partition_mapping_type is not None:
            result['RefDimensionPartitionMappingType'] = self.ref_dimension_partition_mapping_type

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDefaultValue') is not None:
            self.attribute_default_value = m.get('AttributeDefaultValue')

        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('DimId') is not None:
            self.dim_id = m.get('DimId')

        if m.get('HaveDenepency') is not None:
            self.have_denepency = m.get('HaveDenepency')

        if m.get('RefBizObjectId') is not None:
            self.ref_biz_object_id = m.get('RefBizObjectId')

        if m.get('RefDimId') is not None:
            self.ref_dim_id = m.get('RefDimId')

        if m.get('RefDimRole') is not None:
            self.ref_dim_role = m.get('RefDimRole')

        if m.get('RefDimRoleCn') is not None:
            self.ref_dim_role_cn = m.get('RefDimRoleCn')

        if m.get('RefDimensionPartitionMappingType') is not None:
            self.ref_dimension_partition_mapping_type = m.get('RefDimensionPartitionMappingType')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDimTableResponseBodyDataAttributeList(DaraModel):
    def __init__(
        self,
        attribute_data_type: str = None,
        attribute_is_partition: bool = None,
        attribute_logic: str = None,
        attribute_scope: str = None,
        attribute_seq: int = None,
        attribute_type: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_process_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        dim_relation_dtolist: List[main_models.GetDimTableResponseBodyDataAttributeListDimRelationDTOList] = None,
        dimension_id: int = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_child_dependence: bool = None,
        has_online: bool = None,
        hot_val: float = None,
        id: int = None,
        is_fk: bool = None,
        is_not_null: bool = None,
        is_physical: bool = None,
        is_pk: bool = None,
        is_repeat: bool = None,
        is_unique: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        model_id: int = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        partition_seq: int = None,
        partition_type: int = None,
        recommend: bool = None,
        remark: str = None,
        status: int = None,
        table: str = None,
        tenant_id: int = None,
        type: int = None,
    ):
        # The data type of the field.
        self.attribute_data_type = attribute_data_type
        # Indicates whether the field is a partition field.
        self.attribute_is_partition = attribute_is_partition
        # The calculation logic of the field.
        self.attribute_logic = attribute_logic
        # The scope of the field.
        self.attribute_scope = attribute_scope
        # The order of the field.
        self.attribute_seq = attribute_seq
        # The code of the attribute type.
        self.attribute_type = attribute_type
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the business process to which the event belongs.
        self.biz_process_id = biz_process_id
        # The Chinese name of the field.
        self.cn = cn
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the field.
        self.des = des
        # The list of dimension association information for the field.
        self.dim_relation_dtolist = dim_relation_dtolist
        # The ID of the dimension.
        self.dimension_id = dimension_id
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Indicates whether a downstream dependency exists.
        self.has_child_dependence = has_child_dependence
        # Indicates whether online attributes exist.
        self.has_online = has_online
        # The popularity of the field.
        self.hot_val = hot_val
        # The ID of the field.
        self.id = id
        # Indicates whether the field is a foreign key.
        self.is_fk = is_fk
        # Indicates whether the field has a not null constraint.
        self.is_not_null = is_not_null
        # Indicates whether the field is a physical field.
        self.is_physical = is_physical
        # Indicates whether the field is a primary key.
        self.is_pk = is_pk
        # Indicates whether the field is duplicated with the parent dimension.
        self.is_repeat = is_repeat
        # Indicates whether the field has a unique constraint.
        self.is_unique = is_unique
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The ID of the model to which the field belongs.
        self.model_id = model_id
        # The English name of the field.
        self.name = name
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The sequence of the partition.
        self.partition_seq = partition_seq
        # The type of the time partition.
        self.partition_type = partition_type
        # Indicates whether the field is a recommended field.
        self.recommend = recommend
        # The remark of the field.
        self.remark = remark
        # The validation status of the field.
        self.status = status
        # The name of the source table.
        self.table = table
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id
        # The type code of the field.
        self.type = type

    def validate(self):
        if self.dim_relation_dtolist:
            for v1 in self.dim_relation_dtolist:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_data_type is not None:
            result['AttributeDataType'] = self.attribute_data_type

        if self.attribute_is_partition is not None:
            result['AttributeIsPartition'] = self.attribute_is_partition

        if self.attribute_logic is not None:
            result['AttributeLogic'] = self.attribute_logic

        if self.attribute_scope is not None:
            result['AttributeScope'] = self.attribute_scope

        if self.attribute_seq is not None:
            result['AttributeSeq'] = self.attribute_seq

        if self.attribute_type is not None:
            result['AttributeType'] = self.attribute_type

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_process_id is not None:
            result['BizProcessId'] = self.biz_process_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        result['DimRelationDTOList'] = []
        if self.dim_relation_dtolist is not None:
            for k1 in self.dim_relation_dtolist:
                result['DimRelationDTOList'].append(k1.to_map() if k1 else None)

        if self.dimension_id is not None:
            result['DimensionId'] = self.dimension_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_child_dependence is not None:
            result['HasChildDependence'] = self.has_child_dependence

        if self.has_online is not None:
            result['HasOnline'] = self.has_online

        if self.hot_val is not None:
            result['HotVal'] = self.hot_val

        if self.id is not None:
            result['Id'] = self.id

        if self.is_fk is not None:
            result['IsFk'] = self.is_fk

        if self.is_not_null is not None:
            result['IsNotNull'] = self.is_not_null

        if self.is_physical is not None:
            result['IsPhysical'] = self.is_physical

        if self.is_pk is not None:
            result['IsPk'] = self.is_pk

        if self.is_repeat is not None:
            result['IsRepeat'] = self.is_repeat

        if self.is_unique is not None:
            result['IsUnique'] = self.is_unique

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.partition_seq is not None:
            result['PartitionSeq'] = self.partition_seq

        if self.partition_type is not None:
            result['PartitionType'] = self.partition_type

        if self.recommend is not None:
            result['Recommend'] = self.recommend

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.status is not None:
            result['Status'] = self.status

        if self.table is not None:
            result['Table'] = self.table

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDataType') is not None:
            self.attribute_data_type = m.get('AttributeDataType')

        if m.get('AttributeIsPartition') is not None:
            self.attribute_is_partition = m.get('AttributeIsPartition')

        if m.get('AttributeLogic') is not None:
            self.attribute_logic = m.get('AttributeLogic')

        if m.get('AttributeScope') is not None:
            self.attribute_scope = m.get('AttributeScope')

        if m.get('AttributeSeq') is not None:
            self.attribute_seq = m.get('AttributeSeq')

        if m.get('AttributeType') is not None:
            self.attribute_type = m.get('AttributeType')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizProcessId') is not None:
            self.biz_process_id = m.get('BizProcessId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        self.dim_relation_dtolist = []
        if m.get('DimRelationDTOList') is not None:
            for k1 in m.get('DimRelationDTOList'):
                temp_model = main_models.GetDimTableResponseBodyDataAttributeListDimRelationDTOList()
                self.dim_relation_dtolist.append(temp_model.from_map(k1))

        if m.get('DimensionId') is not None:
            self.dimension_id = m.get('DimensionId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasChildDependence') is not None:
            self.has_child_dependence = m.get('HasChildDependence')

        if m.get('HasOnline') is not None:
            self.has_online = m.get('HasOnline')

        if m.get('HotVal') is not None:
            self.hot_val = m.get('HotVal')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsFk') is not None:
            self.is_fk = m.get('IsFk')

        if m.get('IsNotNull') is not None:
            self.is_not_null = m.get('IsNotNull')

        if m.get('IsPhysical') is not None:
            self.is_physical = m.get('IsPhysical')

        if m.get('IsPk') is not None:
            self.is_pk = m.get('IsPk')

        if m.get('IsRepeat') is not None:
            self.is_repeat = m.get('IsRepeat')

        if m.get('IsUnique') is not None:
            self.is_unique = m.get('IsUnique')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('PartitionSeq') is not None:
            self.partition_seq = m.get('PartitionSeq')

        if m.get('PartitionType') is not None:
            self.partition_type = m.get('PartitionType')

        if m.get('Recommend') is not None:
            self.recommend = m.get('Recommend')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetDimTableResponseBodyDataAttributeListDimRelationDTOList(DaraModel):
    def __init__(
        self,
        attribute_default_value: str = None,
        attribute_id: int = None,
        dim_id: int = None,
        have_denepency: bool = None,
        ref_biz_object_id: int = None,
        ref_dim_id: int = None,
        ref_dim_role: str = None,
        ref_dim_role_cn: str = None,
        ref_dimension_partition_mapping_type: str = None,
        relation_type: int = None,
        tenant_id: int = None,
    ):
        # The default value for the association.
        self.attribute_default_value = attribute_default_value
        # The ID of the logical attribute.
        self.attribute_id = attribute_id
        # The ID of the associated dimension.
        self.dim_id = dim_id
        # Indicates whether a dependency exists.
        self.have_denepency = have_denepency
        # The ID of the referenced business object.
        self.ref_biz_object_id = ref_biz_object_id
        # The ID of the referenced dimension.
        self.ref_dim_id = ref_dim_id
        # The associated dimension role.
        self.ref_dim_role = ref_dim_role
        # The Chinese name of the associated dimension role.
        self.ref_dim_role_cn = ref_dim_role_cn
        # The mapping method for the dimension partition.
        self.ref_dimension_partition_mapping_type = ref_dimension_partition_mapping_type
        # The handling method for unmatched associations.
        self.relation_type = relation_type
        # The ID of the tenant to which the item belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_default_value is not None:
            result['AttributeDefaultValue'] = self.attribute_default_value

        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.dim_id is not None:
            result['DimId'] = self.dim_id

        if self.have_denepency is not None:
            result['HaveDenepency'] = self.have_denepency

        if self.ref_biz_object_id is not None:
            result['RefBizObjectId'] = self.ref_biz_object_id

        if self.ref_dim_id is not None:
            result['RefDimId'] = self.ref_dim_id

        if self.ref_dim_role is not None:
            result['RefDimRole'] = self.ref_dim_role

        if self.ref_dim_role_cn is not None:
            result['RefDimRoleCn'] = self.ref_dim_role_cn

        if self.ref_dimension_partition_mapping_type is not None:
            result['RefDimensionPartitionMappingType'] = self.ref_dimension_partition_mapping_type

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDefaultValue') is not None:
            self.attribute_default_value = m.get('AttributeDefaultValue')

        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('DimId') is not None:
            self.dim_id = m.get('DimId')

        if m.get('HaveDenepency') is not None:
            self.have_denepency = m.get('HaveDenepency')

        if m.get('RefBizObjectId') is not None:
            self.ref_biz_object_id = m.get('RefBizObjectId')

        if m.get('RefDimId') is not None:
            self.ref_dim_id = m.get('RefDimId')

        if m.get('RefDimRole') is not None:
            self.ref_dim_role = m.get('RefDimRole')

        if m.get('RefDimRoleCn') is not None:
            self.ref_dim_role_cn = m.get('RefDimRoleCn')

        if m.get('RefDimensionPartitionMappingType') is not None:
            self.ref_dimension_partition_mapping_type = m.get('RefDimensionPartitionMappingType')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

