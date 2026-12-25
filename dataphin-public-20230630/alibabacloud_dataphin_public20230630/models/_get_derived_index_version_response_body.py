# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetDerivedIndexVersionResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetDerivedIndexVersionResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. A value of OK indicates that the request is successful.
        self.code = code
        # The snapshot and version information of the derived metric for a specified version. For the version number, see VersionDTO.Version.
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
            temp_model = main_models.GetDerivedIndexVersionResponseBodyData()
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

class GetDerivedIndexVersionResponseBodyData(DaraModel):
    def __init__(
        self,
        biz_owner: str = None,
        biz_owner_name: str = None,
        catalog_dtos: List[main_models.GetDerivedIndexVersionResponseBodyDataCatalogDTOS] = None,
        cn: str = None,
        code: str = None,
        compute_type: int = None,
        construction_flag: bool = None,
        data_domain: main_models.GetDerivedIndexVersionResponseBodyDataDataDomain = None,
        data_domain_id: int = None,
        data_owner: str = None,
        data_owner_name: str = None,
        data_type: str = None,
        des: str = None,
        dim_ids: List[int] = None,
        dispatch_frequency: int = None,
        domain_summary_id: int = None,
        domain_summary_name: str = None,
        file_id: str = None,
        file_name: str = None,
        file_owner_name: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        granularity_cn: str = None,
        granularity_id: int = None,
        has_prod: bool = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        life_cycle: int = None,
        logic: str = None,
        logic_switch: bool = None,
        name: str = None,
        naming_method: int = None,
        need_publish: bool = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        parent_atomic_index: main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndex = None,
        parent_atomic_indexes: List[main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndexes] = None,
        partitions: List[main_models.GetDerivedIndexVersionResponseBodyDataPartitions] = None,
        path_list: List[main_models.GetDerivedIndexVersionResponseBodyDataPathList] = None,
        period_type: int = None,
        physical_catalog_table_name: str = None,
        physical_column_data_type: str = None,
        physical_column_desc: str = None,
        physical_column_exist: bool = None,
        physical_column_name: str = None,
        physical_table_desc: str = None,
        physical_table_exist: bool = None,
        physical_table_guid: str = None,
        physical_table_life_cycle: int = None,
        physical_table_name: str = None,
        physical_table_node_id: str = None,
        physical_table_owner_name: str = None,
        physical_table_update_frequency: str = None,
        project: main_models.GetDerivedIndexVersionResponseBodyDataProject = None,
        servitization_status: int = None,
        source_metrics: Dict[str, Any] = None,
        stat_period: main_models.GetDerivedIndexVersionResponseBodyDataStatPeriod = None,
        status: int = None,
        tenant_id: int = None,
        unit_id: int = None,
        unit_name: str = None,
        unit_summary_id: int = None,
        unit_summary_name: str = None,
        unit_type: int = None,
        version_dto: main_models.GetDerivedIndexVersionResponseBodyDataVersionDTO = None,
    ):
        # The user ID of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The catalog information of the metric. When filtering by catalog, convert the Id to a string and populate the DerivedIndexFilterCriteria.IndexCatalog array.
        self.catalog_dtos = catalog_dtos
        # The Chinese name of the derived metric displayed in the console. For the English name, see Name.
        self.cn = cn
        # The metric code saved in the business model. This is different from the outer request status code in the response.
        self.code = code
        # Valid values:
        # - 1: Automatic coding.
        # - 2: Expert coding.
        # - 3: External table registration.
        # - 4: Dedicated for derived metrics.
        # The registration type may be returned when querying history records.
        self.compute_type = compute_type
        # Indicates whether the metric is materialized. A value of true indicates that the metric is materialized as a field. To check whether a corresponding version exists in the production environment, see HasProd.
        self.construction_flag = construction_flag
        # The information about the data domain to which the metric belongs, including the current level ID, name, and parent data domain ID. You can use this information to locate the business ownership.
        self.data_domain = data_domain
        # The ID of the data domain to which the resource belongs. This ID is used separately from the business segment ID.
        self.data_domain_id = data_domain_id
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The data type of the calculation result, such as BIGINT, DOUBLE, or STRING. The specific data type is determined by the metric definition and the computing engine.
        self.data_type = data_type
        # The business meaning or usage instructions of the derived metric. This field can be empty if not specified.
        self.des = des
        # The list of dimension IDs included in the statistical granularity. If a dimension appears multiple times, it must be distinguished by its role in the path.
        self.dim_ids = dim_ids
        # The scheduling frequency. Valid values: 1 (monthly), 2 (weekly), 3 (daily), 4 (hourly), and 5 (minutely). The frequency and statistical period are configured separately.
        self.dispatch_frequency = dispatch_frequency
        # The identifier of the data unit summary table to which the metric belongs. For the segment-level summary table, see UnitSummaryId.
        self.domain_summary_id = domain_summary_id
        # The name of the data unit summary logical table associated with the metric.
        self.domain_summary_name = domain_summary_name
        # The identifier of the associated development task when expert coding is used.
        self.file_id = file_id
        # The name of the development task associated with the metric when expert coding is used.
        self.file_name = file_name
        # The name of the owner of the associated development task when expert coding is used.
        self.file_owner_name = file_owner_name
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The Chinese name of the statistical granularity, which describes the business granularity represented by each aggregation result.
        self.granularity_cn = granularity_cn
        # The ID of the statistical granularity, which identifies the dimensions by which the metric is aggregated. When filtering by granularity, convert this value to a string and pass it to the DerivedIndexFilterCriteria.GranularityId array.
        self.granularity_id = granularity_id
        # Indicates whether a production version is available. A value of true indicates that a corresponding record exists in the production environment. This does not mean that the latest modification has been published.
        self.has_prod = has_prod
        # The object ID used to query the details of a derived metric. Pass this value to the Id parameter of GetDerivedIndex.
        self.id = id
        # The user ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier for this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The data retention period in days.
        self.life_cycle = life_cycle
        # The calculation definition of the metric. For auto-coded metrics, this is interpreted in combination with the parent atomic metric, business filter, granularity, and statistical period.
        self.logic = logic
        # Indicates whether a calculation expression is configured. For auto-coded metrics, view the statistical criteria in combination with the parent atomic metric and path.
        self.logic_switch = logic_switch
        # The English name of the derived metric. To display the Chinese name, read the Cn field.
        self.name = name
        # The naming method. Valid values: 0: Generated based on naming conventions. 1: Custom name.
        self.naming_method = naming_method
        # Indicates whether the current changes need to be published. A value of true indicates that the changes still require publishing. For dual-environment projects, you must separately complete production publishing after a successful submission.
        self.need_publish = need_publish
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The parent atomic metric and its associated business filters and dimension paths. If multiple parent items exist, also check ParentAtomicIndexes.
        self.parent_atomic_index = parent_atomic_index
        # Multiple parent atomic metrics and their respective associated business filters and dimension paths. Read them separately by parent item to avoid mixing business filters from different sources.
        self.parent_atomic_indexes = parent_atomic_indexes
        # The logical partitions and their physical column mapping information. You can use this to verify the partition format and the existence of the corresponding columns.
        self.partitions = partitions
        # The configured statistical paths and dimension roles used to view how metrics are associated with statistical granularities. Call GetDerivedIndexOptions to retrieve available paths before creation.
        self.path_list = path_list
        # The calculation period type. Valid values: 1: Day. 2: Hour. 3: Minute. Select the corresponding calculation logic based on the period.
        self.period_type = period_type
        # This field may be returned for externally registered metrics. The name of the physical table in the catalog. For the specific table identifier, see PhysicalTableGuid.
        self.physical_catalog_table_name = physical_catalog_table_name
        # This field may be returned for externally registered metrics. The data type of the corresponding physical column, which can be used to verify the metric result mapping.
        self.physical_column_data_type = physical_column_data_type
        # This field may be returned for externally registered metrics. The metadata remark of the corresponding physical column.
        self.physical_column_desc = physical_column_desc
        # This field may be returned for externally registered metrics. Indicates whether the mapped column exists in the corresponding physical table.
        self.physical_column_exist = physical_column_exist
        # This field may be returned for externally registered metrics. The name of the column in the physical table that corresponds to the metric result.
        self.physical_column_name = physical_column_name
        # This field may be returned for externally registered metrics. The metadata remark of the associated physical table.
        self.physical_table_desc = physical_table_desc
        # This field may be returned for externally registered metrics. Indicates whether the associated physical table exists, which does not mean that the table already contains data.
        self.physical_table_exist = physical_table_exist
        # This field may be returned for externally registered metrics. Used to identify the associated physical table in the metadata. The actual format depends on the computing engine.
        self.physical_table_guid = physical_table_guid
        # This field may be returned for externally registered metrics. The data retention period in days for the corresponding physical table.
        self.physical_table_life_cycle = physical_table_life_cycle
        # This field may be returned for externally registered metrics. The name of the physical table to which the metric results are written or mapped.
        self.physical_table_name = physical_table_name
        # This field may be returned for externally registered metrics. The identifier of the scheduling node that produces the physical table. This field can be empty if no associated node exists.
        self.physical_table_node_id = physical_table_node_id
        # This field may be returned for externally registered metrics. The display name of the current owner of the corresponding physical table.
        self.physical_table_owner_name = physical_table_owner_name
        # The update frequency of the associated physical table. This field may be returned for externally registered metrics.
        self.physical_table_update_frequency = physical_table_update_frequency
        # The project to which the derived metric belongs. When querying details, use the Id value as ProjectId and ensure the query environment remains consistent.
        self.project = project
        # The servitization status. Valid values: 0: Not servitized. 1: Servitization succeeded. 2: Servitization failed. This status is independent of the submit status.
        self.servitization_status = servitization_status
        # The mapping of source metrics referenced for calculation. Read the associated string value by key. This field may be empty if no mapping is recorded.
        self.source_metrics = source_metrics
        # The statistical period used by the metric, including the period identifier, window boundary, and period type.
        self.stat_period = stat_period
        # The development status. Valid values: 0: Draft. 1: Submitting. 2: Submitted. 100: In development. A submitted item in the development environment must still be published separately to the production environment.
        self.status = status
        # The ID of the tenant to which this record belongs.
        self.tenant_id = tenant_id
        # The identifier of the measurement unit configured for the metric. This field may be empty if no unit is configured.
        self.unit_id = unit_id
        # The display unit used for the result value. This field may be empty if no unit is configured.
        self.unit_name = unit_name
        # The identifier of the summary table for the business unit to which the metric belongs. You can verify this value against the table IDs in the summary table list of the same business unit.
        self.unit_summary_id = unit_summary_id
        # The name of the summary logical table for the business unit where the metric resides. This name can be used to identify the associated summary table.
        self.unit_summary_name = unit_summary_name
        # The current modeling creation process uses 0 by default. For the specific unit, refer to UnitId and UnitName.
        self.unit_type = unit_type
        # The version record selected for this query. Version is the submitted version number, and ModelId is the ID of the modeling object.
        self.version_dto = version_dto

    def validate(self):
        if self.catalog_dtos:
            for v1 in self.catalog_dtos:
                 if v1:
                    v1.validate()
        if self.data_domain:
            self.data_domain.validate()
        if self.parent_atomic_index:
            self.parent_atomic_index.validate()
        if self.parent_atomic_indexes:
            for v1 in self.parent_atomic_indexes:
                 if v1:
                    v1.validate()
        if self.partitions:
            for v1 in self.partitions:
                 if v1:
                    v1.validate()
        if self.path_list:
            for v1 in self.path_list:
                 if v1:
                    v1.validate()
        if self.project:
            self.project.validate()
        if self.stat_period:
            self.stat_period.validate()
        if self.version_dto:
            self.version_dto.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        result['CatalogDTOS'] = []
        if self.catalog_dtos is not None:
            for k1 in self.catalog_dtos:
                result['CatalogDTOS'].append(k1.to_map() if k1 else None)

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.code is not None:
            result['Code'] = self.code

        if self.compute_type is not None:
            result['ComputeType'] = self.compute_type

        if self.construction_flag is not None:
            result['ConstructionFlag'] = self.construction_flag

        if self.data_domain is not None:
            result['DataDomain'] = self.data_domain.to_map()

        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.des is not None:
            result['Des'] = self.des

        if self.dim_ids is not None:
            result['DimIds'] = self.dim_ids

        if self.dispatch_frequency is not None:
            result['DispatchFrequency'] = self.dispatch_frequency

        if self.domain_summary_id is not None:
            result['DomainSummaryId'] = self.domain_summary_id

        if self.domain_summary_name is not None:
            result['DomainSummaryName'] = self.domain_summary_name

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_owner_name is not None:
            result['FileOwnerName'] = self.file_owner_name

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.granularity_cn is not None:
            result['GranularityCn'] = self.granularity_cn

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.has_prod is not None:
            result['HasProd'] = self.has_prod

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.life_cycle is not None:
            result['LifeCycle'] = self.life_cycle

        if self.logic is not None:
            result['Logic'] = self.logic

        if self.logic_switch is not None:
            result['LogicSwitch'] = self.logic_switch

        if self.name is not None:
            result['Name'] = self.name

        if self.naming_method is not None:
            result['NamingMethod'] = self.naming_method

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

        if self.parent_atomic_index is not None:
            result['ParentAtomicIndex'] = self.parent_atomic_index.to_map()

        result['ParentAtomicIndexes'] = []
        if self.parent_atomic_indexes is not None:
            for k1 in self.parent_atomic_indexes:
                result['ParentAtomicIndexes'].append(k1.to_map() if k1 else None)

        result['Partitions'] = []
        if self.partitions is not None:
            for k1 in self.partitions:
                result['Partitions'].append(k1.to_map() if k1 else None)

        result['PathList'] = []
        if self.path_list is not None:
            for k1 in self.path_list:
                result['PathList'].append(k1.to_map() if k1 else None)

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.physical_catalog_table_name is not None:
            result['PhysicalCatalogTableName'] = self.physical_catalog_table_name

        if self.physical_column_data_type is not None:
            result['PhysicalColumnDataType'] = self.physical_column_data_type

        if self.physical_column_desc is not None:
            result['PhysicalColumnDesc'] = self.physical_column_desc

        if self.physical_column_exist is not None:
            result['PhysicalColumnExist'] = self.physical_column_exist

        if self.physical_column_name is not None:
            result['PhysicalColumnName'] = self.physical_column_name

        if self.physical_table_desc is not None:
            result['PhysicalTableDesc'] = self.physical_table_desc

        if self.physical_table_exist is not None:
            result['PhysicalTableExist'] = self.physical_table_exist

        if self.physical_table_guid is not None:
            result['PhysicalTableGuid'] = self.physical_table_guid

        if self.physical_table_life_cycle is not None:
            result['PhysicalTableLifeCycle'] = self.physical_table_life_cycle

        if self.physical_table_name is not None:
            result['PhysicalTableName'] = self.physical_table_name

        if self.physical_table_node_id is not None:
            result['PhysicalTableNodeId'] = self.physical_table_node_id

        if self.physical_table_owner_name is not None:
            result['PhysicalTableOwnerName'] = self.physical_table_owner_name

        if self.physical_table_update_frequency is not None:
            result['PhysicalTableUpdateFrequency'] = self.physical_table_update_frequency

        if self.project is not None:
            result['Project'] = self.project.to_map()

        if self.servitization_status is not None:
            result['ServitizationStatus'] = self.servitization_status

        if self.source_metrics is not None:
            result['SourceMetrics'] = self.source_metrics

        if self.stat_period is not None:
            result['StatPeriod'] = self.stat_period.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.unit_id is not None:
            result['UnitId'] = self.unit_id

        if self.unit_name is not None:
            result['UnitName'] = self.unit_name

        if self.unit_summary_id is not None:
            result['UnitSummaryId'] = self.unit_summary_id

        if self.unit_summary_name is not None:
            result['UnitSummaryName'] = self.unit_summary_name

        if self.unit_type is not None:
            result['UnitType'] = self.unit_type

        if self.version_dto is not None:
            result['VersionDTO'] = self.version_dto.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        self.catalog_dtos = []
        if m.get('CatalogDTOS') is not None:
            for k1 in m.get('CatalogDTOS'):
                temp_model = main_models.GetDerivedIndexVersionResponseBodyDataCatalogDTOS()
                self.catalog_dtos.append(temp_model.from_map(k1))

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ComputeType') is not None:
            self.compute_type = m.get('ComputeType')

        if m.get('ConstructionFlag') is not None:
            self.construction_flag = m.get('ConstructionFlag')

        if m.get('DataDomain') is not None:
            temp_model = main_models.GetDerivedIndexVersionResponseBodyDataDataDomain()
            self.data_domain = temp_model.from_map(m.get('DataDomain'))

        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('DimIds') is not None:
            self.dim_ids = m.get('DimIds')

        if m.get('DispatchFrequency') is not None:
            self.dispatch_frequency = m.get('DispatchFrequency')

        if m.get('DomainSummaryId') is not None:
            self.domain_summary_id = m.get('DomainSummaryId')

        if m.get('DomainSummaryName') is not None:
            self.domain_summary_name = m.get('DomainSummaryName')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileOwnerName') is not None:
            self.file_owner_name = m.get('FileOwnerName')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('GranularityCn') is not None:
            self.granularity_cn = m.get('GranularityCn')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('HasProd') is not None:
            self.has_prod = m.get('HasProd')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('LifeCycle') is not None:
            self.life_cycle = m.get('LifeCycle')

        if m.get('Logic') is not None:
            self.logic = m.get('Logic')

        if m.get('LogicSwitch') is not None:
            self.logic_switch = m.get('LogicSwitch')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NamingMethod') is not None:
            self.naming_method = m.get('NamingMethod')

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

        if m.get('ParentAtomicIndex') is not None:
            temp_model = main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndex()
            self.parent_atomic_index = temp_model.from_map(m.get('ParentAtomicIndex'))

        self.parent_atomic_indexes = []
        if m.get('ParentAtomicIndexes') is not None:
            for k1 in m.get('ParentAtomicIndexes'):
                temp_model = main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndexes()
                self.parent_atomic_indexes.append(temp_model.from_map(k1))

        self.partitions = []
        if m.get('Partitions') is not None:
            for k1 in m.get('Partitions'):
                temp_model = main_models.GetDerivedIndexVersionResponseBodyDataPartitions()
                self.partitions.append(temp_model.from_map(k1))

        self.path_list = []
        if m.get('PathList') is not None:
            for k1 in m.get('PathList'):
                temp_model = main_models.GetDerivedIndexVersionResponseBodyDataPathList()
                self.path_list.append(temp_model.from_map(k1))

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('PhysicalCatalogTableName') is not None:
            self.physical_catalog_table_name = m.get('PhysicalCatalogTableName')

        if m.get('PhysicalColumnDataType') is not None:
            self.physical_column_data_type = m.get('PhysicalColumnDataType')

        if m.get('PhysicalColumnDesc') is not None:
            self.physical_column_desc = m.get('PhysicalColumnDesc')

        if m.get('PhysicalColumnExist') is not None:
            self.physical_column_exist = m.get('PhysicalColumnExist')

        if m.get('PhysicalColumnName') is not None:
            self.physical_column_name = m.get('PhysicalColumnName')

        if m.get('PhysicalTableDesc') is not None:
            self.physical_table_desc = m.get('PhysicalTableDesc')

        if m.get('PhysicalTableExist') is not None:
            self.physical_table_exist = m.get('PhysicalTableExist')

        if m.get('PhysicalTableGuid') is not None:
            self.physical_table_guid = m.get('PhysicalTableGuid')

        if m.get('PhysicalTableLifeCycle') is not None:
            self.physical_table_life_cycle = m.get('PhysicalTableLifeCycle')

        if m.get('PhysicalTableName') is not None:
            self.physical_table_name = m.get('PhysicalTableName')

        if m.get('PhysicalTableNodeId') is not None:
            self.physical_table_node_id = m.get('PhysicalTableNodeId')

        if m.get('PhysicalTableOwnerName') is not None:
            self.physical_table_owner_name = m.get('PhysicalTableOwnerName')

        if m.get('PhysicalTableUpdateFrequency') is not None:
            self.physical_table_update_frequency = m.get('PhysicalTableUpdateFrequency')

        if m.get('Project') is not None:
            temp_model = main_models.GetDerivedIndexVersionResponseBodyDataProject()
            self.project = temp_model.from_map(m.get('Project'))

        if m.get('ServitizationStatus') is not None:
            self.servitization_status = m.get('ServitizationStatus')

        if m.get('SourceMetrics') is not None:
            self.source_metrics = m.get('SourceMetrics')

        if m.get('StatPeriod') is not None:
            temp_model = main_models.GetDerivedIndexVersionResponseBodyDataStatPeriod()
            self.stat_period = temp_model.from_map(m.get('StatPeriod'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('UnitId') is not None:
            self.unit_id = m.get('UnitId')

        if m.get('UnitName') is not None:
            self.unit_name = m.get('UnitName')

        if m.get('UnitSummaryId') is not None:
            self.unit_summary_id = m.get('UnitSummaryId')

        if m.get('UnitSummaryName') is not None:
            self.unit_summary_name = m.get('UnitSummaryName')

        if m.get('UnitType') is not None:
            self.unit_type = m.get('UnitType')

        if m.get('VersionDTO') is not None:
            temp_model = main_models.GetDerivedIndexVersionResponseBodyDataVersionDTO()
            self.version_dto = temp_model.from_map(m.get('VersionDTO'))

        return self

class GetDerivedIndexVersionResponseBodyDataVersionDTO(DaraModel):
    def __init__(
        self,
        comment: str = None,
        exist_published: bool = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        model_id: int = None,
        one_data_type: str = None,
        tenant_id: int = None,
        user_id: str = None,
        user_name: str = None,
        version: str = None,
    ):
        # The change description provided when this version was submitted.
        self.comment = comment
        # Indicates whether this version has a publish record. You still need to specify the version number to view the version content.
        self.exist_published = exist_published
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The identifier of the version record. Use ModelId and Version when querying version details.
        self.id = id
        # The identifier of the modeling object corresponding to the current version. Pass this value as Id when querying the details of this version.
        self.model_id = model_id
        # The value is DERIVED_INDEX, which indicates that this version belongs to a derived metric.
        self.one_data_type = one_data_type
        # The ID of the tenant to which this record belongs.
        self.tenant_id = tenant_id
        # The identifier of the user who generated this version.
        self.user_id = user_id
        # The display name of the user who generated this version.
        self.user_name = user_name
        # After selecting this version, pass the field value as a string to the ModelVersion parameter of the corresponding version details API operation.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.exist_published is not None:
            result['ExistPublished'] = self.exist_published

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.one_data_type is not None:
            result['OneDataType'] = self.one_data_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.user_name is not None:
            result['UserName'] = self.user_name

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('ExistPublished') is not None:
            self.exist_published = m.get('ExistPublished')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('OneDataType') is not None:
            self.one_data_type = m.get('OneDataType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class GetDerivedIndexVersionResponseBodyDataStatPeriod(DaraModel):
    def __init__(
        self,
        abbreviation: str = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        end_time: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        logic_switch: bool = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        period_end: str = None,
        period_start: str = None,
        period_type: int = None,
        start_time: str = None,
        tenant_id: int = None,
    ):
        # The abbreviation used to identify the statistical window, such as 1d for the last day. Use the period Id for filtering.
        self.abbreviation = abbreviation
        # The user ID of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The Chinese name of the statistical period used for display in the console. For the corresponding English name, refer to Name.
        self.cn = cn
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the statistical period. This field can be empty if not specified.
        self.des = des
        # The end time of the specified time range, in the yyyy-MM-dd HH:mm:ss format. If an expression is used, refer to PeriodEnd.
        self.end_time = end_time
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The identifier of the statistical period. When filtering by statistical period, convert this value to a string and place it in the StatPeriod array.
        self.id = id
        # The user ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier for this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # Specifies whether a period expression is configured. If the value is true, view the calculation expression of the time window through PeriodStart and PeriodEnd.
        self.logic_switch = logic_switch
        # The English name of the statistical period. To display the Chinese name, read the Cn field.
        self.name = name
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The end configuration of the statistical window relative to the baseline period. Read this value based on the original period definition.
        self.period_end = period_end
        # The start configuration of the statistical window relative to the baseline period. Read this value based on the original period definition.
        self.period_start = period_start
        # The calculation period type. Valid values: 1: Day. 2: Hour. 3: Minute. Select the corresponding calculation logic based on the period.
        self.period_type = period_type
        # The start time of the specified time range, in the yyyy-MM-dd HH:mm:ss format. If an expression is used, refer to PeriodStart.
        self.start_time = start_time
        # The ID of the tenant to which this record belongs.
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

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        if self.end_time is not None:
            result['EndTime'] = self.end_time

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

        if self.logic_switch is not None:
            result['LogicSwitch'] = self.logic_switch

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

        if self.period_end is not None:
            result['PeriodEnd'] = self.period_end

        if self.period_start is not None:
            result['PeriodStart'] = self.period_start

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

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

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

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

        if m.get('LogicSwitch') is not None:
            self.logic_switch = m.get('LogicSwitch')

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

        if m.get('PeriodEnd') is not None:
            self.period_end = m.get('PeriodEnd')

        if m.get('PeriodStart') is not None:
            self.period_start = m.get('PeriodStart')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDerivedIndexVersionResponseBodyDataProject(DaraModel):
    def __init__(
        self,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_cn: str = None,
        biz_unit_id: int = None,
        biz_unit_name: str = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        data_source_id: int = None,
        data_source_name: str = None,
        des: str = None,
        env: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        is_share_computer_project: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        mode_enum: str = None,
        name: str = None,
        name_space_tag: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        tenant_id: int = None,
    ):
        # The user ID of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The Chinese name of the business unit used for display purposes. Use BizUnitId for queries.
        self.biz_unit_cn = biz_unit_cn
        # The ID of the business unit to which the record belongs. You can use this ID to limit the scope of list queries.
        self.biz_unit_id = biz_unit_id
        # The English name of the business unit to which the object belongs. This may differ from the project name.
        self.biz_unit_name = biz_unit_name
        # The Chinese name of the project used for display in the console. For the corresponding English name, refer to Name.
        self.cn = cn
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The identifier of the data source used by the project.
        self.data_source_id = data_source_id
        # The name of the data source associated with the project.
        self.data_source_name = data_source_name
        # The business meaning or usage instructions of the project. This field can be empty if not specified.
        self.des = des
        # The project environment. Valid values: DEV: Development environment. PROD: Production environment or basic project.
        self.env = env
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The ID of the project to which the derived metric belongs. Pass this value to ProjectId when calling GetDerivedIndex.
        self.id = id
        # Specifies whether the project is a shared computing project. A value of true indicates that the current project uses the shared computing project configuration.
        self.is_share_computer_project = is_share_computer_project
        # The user ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier for this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The project mode. A value of BASIC indicates a basic project. A value of DEV_PROD indicates a project with isolated development and production environments.
        self.mode_enum = mode_enum
        # The English name of the project. To display the Chinese name, refer to Cn.
        self.name = name
        # The tag used to identify the namespace of the project.
        self.name_space_tag = name_space_tag
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The ID of the tenant to which this record belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_name is not None:
            result['DataSourceName'] = self.data_source_name

        if self.des is not None:
            result['Des'] = self.des

        if self.env is not None:
            result['Env'] = self.env

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.is_share_computer_project is not None:
            result['IsShareComputerProject'] = self.is_share_computer_project

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.mode_enum is not None:
            result['ModeEnum'] = self.mode_enum

        if self.name is not None:
            result['Name'] = self.name

        if self.name_space_tag is not None:
            result['NameSpaceTag'] = self.name_space_tag

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceName') is not None:
            self.data_source_name = m.get('DataSourceName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsShareComputerProject') is not None:
            self.is_share_computer_project = m.get('IsShareComputerProject')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('ModeEnum') is not None:
            self.mode_enum = m.get('ModeEnum')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NameSpaceTag') is not None:
            self.name_space_tag = m.get('NameSpaceTag')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDerivedIndexVersionResponseBodyDataPathList(DaraModel):
    def __init__(
        self,
        atom_index_id: int = None,
        biz_object_cn: str = None,
        biz_object_name: str = None,
        biz_owner: str = None,
        cn: str = None,
        data_owner: str = None,
        derived_index_id: int = None,
        des: str = None,
        dimension_id: int = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        name: str = None,
        ops_owner: str = None,
        owner: str = None,
        role_cn: str = None,
        role_name: str = None,
        status: int = None,
        tenant_id: int = None,
    ):
        # The identifier of the associated atomic metric, which can be passed to the Id parameter of GetAtomicIndex.
        self.atom_index_id = atom_index_id
        # The display name of the business object associated with the path.
        self.biz_object_cn = biz_object_cn
        # The English name of the business object associated with the path.
        self.biz_object_name = biz_object_name
        # The user ID of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The Chinese name used to display the statistical path in the user interface. For the corresponding English name, see Name.
        self.cn = cn
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The identifier of the derived metric to which the path belongs, which can be used as the Id parameter for GetDerivedIndex.
        self.derived_index_id = derived_index_id
        # Records the business meaning or usage instructions of the statistical path. This field can be empty if not specified.
        self.des = des
        # The identifier of the associated dimension, which can be used to locate the corresponding dimension table.
        self.dimension_id = dimension_id
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The unique identifier of the statistical path within its scope.
        self.id = id
        # The user ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The name of the current statistical path, including the source and the traversed dimensions.
        self.name = name
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The Chinese name used to display the business role played by the dimension in the path.
        self.role_cn = role_cn
        # Identifies the purpose of the dimension in this relationship, such as buyer or seller.
        self.role_name = role_name
        # The development status. Valid values: 0: Draft. 1: Submitting. 2: Submitted. 100: In development. A submitted item in the development environment must still be published separately to the production environment.
        self.status = status
        # The ID of the tenant to which this record belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atom_index_id is not None:
            result['AtomIndexId'] = self.atom_index_id

        if self.biz_object_cn is not None:
            result['BizObjectCn'] = self.biz_object_cn

        if self.biz_object_name is not None:
            result['BizObjectName'] = self.biz_object_name

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.derived_index_id is not None:
            result['DerivedIndexId'] = self.derived_index_id

        if self.des is not None:
            result['Des'] = self.des

        if self.dimension_id is not None:
            result['DimensionId'] = self.dimension_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.name is not None:
            result['Name'] = self.name

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.role_cn is not None:
            result['RoleCn'] = self.role_cn

        if self.role_name is not None:
            result['RoleName'] = self.role_name

        if self.status is not None:
            result['Status'] = self.status

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomIndexId') is not None:
            self.atom_index_id = m.get('AtomIndexId')

        if m.get('BizObjectCn') is not None:
            self.biz_object_cn = m.get('BizObjectCn')

        if m.get('BizObjectName') is not None:
            self.biz_object_name = m.get('BizObjectName')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DerivedIndexId') is not None:
            self.derived_index_id = m.get('DerivedIndexId')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('DimensionId') is not None:
            self.dimension_id = m.get('DimensionId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('RoleCn') is not None:
            self.role_cn = m.get('RoleCn')

        if m.get('RoleName') is not None:
            self.role_name = m.get('RoleName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetDerivedIndexVersionResponseBodyDataPartitions(DaraModel):
    def __init__(
        self,
        attribute_id: int = None,
        partition_cn: str = None,
        partition_column_data_type: str = None,
        partition_column_desc: str = None,
        partition_column_name: str = None,
        partition_data_type: str = None,
        partition_format: str = None,
        partition_name: str = None,
        partition_type: int = None,
        physical_column_exist: bool = None,
    ):
        # The identifier of the partition field in the corresponding materialized field or aggregate table attribute.
        self.attribute_id = attribute_id
        # The display name that describes the meaning of the logical partition field.
        self.partition_cn = partition_cn
        # The data type of the partition column in the corresponding physical table.
        self.partition_column_data_type = partition_column_data_type
        # The description of the partition column recorded in the physical table.
        self.partition_column_desc = partition_column_desc
        # The column name used when the logical partition is mapped to the physical table.
        self.partition_column_name = partition_column_name
        # The data type of the logical partition field.
        self.partition_data_type = partition_data_type
        # The format used to generate or parse partition values, such as yyyyMMdd for daily partitions.
        self.partition_format = partition_format
        # The name that identifies the partition in the logical model.
        self.partition_name = partition_name
        # Applies only to time partitions. Valid values: 1: Daily partition. 2: Hourly partition. 3: Minute partition.
        self.partition_type = partition_type
        # This field may be returned for externally registered metrics. Indicates whether the mapped column exists in the corresponding physical table.
        self.physical_column_exist = physical_column_exist

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.partition_cn is not None:
            result['PartitionCn'] = self.partition_cn

        if self.partition_column_data_type is not None:
            result['PartitionColumnDataType'] = self.partition_column_data_type

        if self.partition_column_desc is not None:
            result['PartitionColumnDesc'] = self.partition_column_desc

        if self.partition_column_name is not None:
            result['PartitionColumnName'] = self.partition_column_name

        if self.partition_data_type is not None:
            result['PartitionDataType'] = self.partition_data_type

        if self.partition_format is not None:
            result['PartitionFormat'] = self.partition_format

        if self.partition_name is not None:
            result['PartitionName'] = self.partition_name

        if self.partition_type is not None:
            result['PartitionType'] = self.partition_type

        if self.physical_column_exist is not None:
            result['PhysicalColumnExist'] = self.physical_column_exist

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('PartitionCn') is not None:
            self.partition_cn = m.get('PartitionCn')

        if m.get('PartitionColumnDataType') is not None:
            self.partition_column_data_type = m.get('PartitionColumnDataType')

        if m.get('PartitionColumnDesc') is not None:
            self.partition_column_desc = m.get('PartitionColumnDesc')

        if m.get('PartitionColumnName') is not None:
            self.partition_column_name = m.get('PartitionColumnName')

        if m.get('PartitionDataType') is not None:
            self.partition_data_type = m.get('PartitionDataType')

        if m.get('PartitionFormat') is not None:
            self.partition_format = m.get('PartitionFormat')

        if m.get('PartitionName') is not None:
            self.partition_name = m.get('PartitionName')

        if m.get('PartitionType') is not None:
            self.partition_type = m.get('PartitionType')

        if m.get('PhysicalColumnExist') is not None:
            self.physical_column_exist = m.get('PhysicalColumnExist')

        return self

class GetDerivedIndexVersionResponseBodyDataParentAtomicIndexes(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        biz_condition_id: int = None,
        dim_paths: List[main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndexesDimPaths] = None,
    ):
        # The atomic metric that serves as the calculation basis for the derived metric. Use this value to call GetAtomicIndex.
        self.atomic_index_id = atomic_index_id
        # The business filter associated with the current logic. Pass this value to the Id parameter of GetBizCondition when querying business filters.
        self.biz_condition_id = biz_condition_id
        # The statistical paths from the current parent metric to each dimension. Roles are required to distinguish references only when the same dimension appears multiple times in the granularity.
        self.dim_paths = dim_paths

    def validate(self):
        if self.dim_paths:
            for v1 in self.dim_paths:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        result['DimPaths'] = []
        if self.dim_paths is not None:
            for k1 in self.dim_paths:
                result['DimPaths'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        self.dim_paths = []
        if m.get('DimPaths') is not None:
            for k1 in m.get('DimPaths'):
                temp_model = main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndexesDimPaths()
                self.dim_paths.append(temp_model.from_map(k1))

        return self

class GetDerivedIndexVersionResponseBodyDataParentAtomicIndexesDimPaths(DaraModel):
    def __init__(
        self,
        dim_cn: str = None,
        dim_id: int = None,
        dim_name: str = None,
        path: str = None,
        role_for_index: str = None,
    ):
        # The display name of the destination dimension for the current statistical path.
        self.dim_cn = dim_cn
        # The identifier of the dimension table associated with the path. Use this value as the ModelId parameter when calling GetDimTable.
        self.dim_id = dim_id
        # The name of the dimension to which the current statistical path points.
        self.dim_name = dim_name
        # The path from the source table to the destination dimension. When creating a metric, use the actual available paths returned by GetDerivedIndexOptions.
        self.path = path
        # The role used to distinguish multiple references to the same dimension within the same granularity. This parameter is required when the same dimension is referenced multiple times. Leave it empty in other scenarios.
        self.role_for_index = role_for_index

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dim_cn is not None:
            result['DimCn'] = self.dim_cn

        if self.dim_id is not None:
            result['DimId'] = self.dim_id

        if self.dim_name is not None:
            result['DimName'] = self.dim_name

        if self.path is not None:
            result['Path'] = self.path

        if self.role_for_index is not None:
            result['RoleForIndex'] = self.role_for_index

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DimCn') is not None:
            self.dim_cn = m.get('DimCn')

        if m.get('DimId') is not None:
            self.dim_id = m.get('DimId')

        if m.get('DimName') is not None:
            self.dim_name = m.get('DimName')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('RoleForIndex') is not None:
            self.role_for_index = m.get('RoleForIndex')

        return self

class GetDerivedIndexVersionResponseBodyDataParentAtomicIndex(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        biz_condition_id: int = None,
        dim_paths: List[main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndexDimPaths] = None,
    ):
        # The atomic metric that serves as the calculation basis for the derived metric. Use this value to call GetAtomicIndex.
        self.atomic_index_id = atomic_index_id
        # The business filter associated with the current logic. Pass this value to the Id parameter of GetBizCondition when querying business filters.
        self.biz_condition_id = biz_condition_id
        # The statistical paths from the current parent metric to each dimension. Roles are required to distinguish references only when the same dimension appears multiple times in the granularity.
        self.dim_paths = dim_paths

    def validate(self):
        if self.dim_paths:
            for v1 in self.dim_paths:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        result['DimPaths'] = []
        if self.dim_paths is not None:
            for k1 in self.dim_paths:
                result['DimPaths'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        self.dim_paths = []
        if m.get('DimPaths') is not None:
            for k1 in m.get('DimPaths'):
                temp_model = main_models.GetDerivedIndexVersionResponseBodyDataParentAtomicIndexDimPaths()
                self.dim_paths.append(temp_model.from_map(k1))

        return self

class GetDerivedIndexVersionResponseBodyDataParentAtomicIndexDimPaths(DaraModel):
    def __init__(
        self,
        dim_cn: str = None,
        dim_id: int = None,
        dim_name: str = None,
        path: str = None,
        role_for_index: str = None,
    ):
        # The display name of the destination dimension for the current statistical path.
        self.dim_cn = dim_cn
        # The identifier of the dimension table associated with the path. Use this value as the ModelId parameter when calling GetDimTable.
        self.dim_id = dim_id
        # The name of the dimension to which the current statistical path points.
        self.dim_name = dim_name
        # The path from the source table to the destination dimension. When creating a metric, use the actual available paths returned by GetDerivedIndexOptions.
        self.path = path
        # The role used to distinguish multiple references to the same dimension within the same granularity. This parameter is required when the same dimension is referenced multiple times. Leave it empty in other scenarios.
        self.role_for_index = role_for_index

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dim_cn is not None:
            result['DimCn'] = self.dim_cn

        if self.dim_id is not None:
            result['DimId'] = self.dim_id

        if self.dim_name is not None:
            result['DimName'] = self.dim_name

        if self.path is not None:
            result['Path'] = self.path

        if self.role_for_index is not None:
            result['RoleForIndex'] = self.role_for_index

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DimCn') is not None:
            self.dim_cn = m.get('DimCn')

        if m.get('DimId') is not None:
            self.dim_id = m.get('DimId')

        if m.get('DimName') is not None:
            self.dim_name = m.get('DimName')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('RoleForIndex') is not None:
            self.role_for_index = m.get('RoleForIndex')

        return self

class GetDerivedIndexVersionResponseBodyDataDataDomain(DaraModel):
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
        # The English abbreviation configured for the data domain. You can use it to identify the data domain part in the naming.
        self.abbreviation = abbreviation
        # The user ID of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The ID of the business unit to which the record belongs. You can use this ID to limit the scope of list queries.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the data domain displayed in the user interface. For the corresponding English name, see Name.
        self.cn = cn
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the data domain. This field can be empty if not specified.
        self.des = des
        # The Chinese path containing the names of parent data domains.
        self.full_cn = full_cn
        # The English path containing the names of parent data domains.
        self.full_name = full_name
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The unique identifier of the data domain within its scope.
        self.id = id
        # The user ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier for this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The English name of the data domain. To display the Chinese name, read the Cn field.
        self.name = name
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The ID of the direct parent data domain used to build the data domain hierarchy. Top-level data domains may not have a parent.
        self.parent_data_domain_id = parent_data_domain_id
        # The ID of the tenant to which this record belongs.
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

class GetDerivedIndexVersionResponseBodyDataCatalogDTOS(DaraModel):
    def __init__(
        self,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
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
        tenant_id: int = None,
    ):
        # The user ID of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The ID of the business unit to which the record belongs. You can use this ID to limit the scope of list queries.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the metric catalog displayed in the console. For the English name, see Name.
        self.cn = cn
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the metric catalog. This field can be empty if not specified.
        self.des = des
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The unique identifier of the metric catalog within its scope.
        self.id = id
        # The user ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier for this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The English name of the metric catalog. To display the Chinese name, read Cn.
        self.name = name
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The ID of the tenant to which this record belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

