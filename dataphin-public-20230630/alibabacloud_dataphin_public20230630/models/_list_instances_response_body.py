# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListInstancesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        message: str = None,
        page_result: main_models.ListInstancesResponseBodyPageResult = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. A value of OK indicates that the request is successful.
        self.code = code
        # The HTTP status code returned by the backend.
        self.http_status_code = http_status_code
        # The error message.
        self.message = message
        # The pagination result.
        self.page_result = page_result
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.page_result:
            self.page_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_result is not None:
            result['PageResult'] = self.page_result.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageResult') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResult()
            self.page_result = temp_model.from_map(m.get('PageResult'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListInstancesResponseBodyPageResult(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListInstancesResponseBodyPageResultData] = None,
        total_count: int = None,
    ):
        # The paginated records.
        self.data = data
        # The total number of records.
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

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListInstancesResponseBodyPageResultData()
                self.data.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListInstancesResponseBodyPageResultData(DaraModel):
    def __init__(
        self,
        auto_retry_times: int = None,
        belong_baseline_name: List[str] = None,
        biz_date: str = None,
        due_time: str = None,
        duration: str = None,
        end_execute_time: int = None,
        extend_info: str = None,
        has_related_baseline: bool = None,
        id: str = None,
        in_non_schedule_period: bool = None,
        index: int = None,
        node_info: main_models.ListInstancesResponseBodyPageResultDataNodeInfo = None,
        retry_times: int = None,
        schedule_in_period: List[str] = None,
        start_execute_time: int = None,
        status_list: List[str] = None,
        type: str = None,
    ):
        # The number of automatic retries by the system.
        self.auto_retry_times = auto_retry_times
        # The name of the baseline to which the instance belongs.
        self.belong_baseline_name = belong_baseline_name
        # The business date. The format is YYYY-MM-DD.
        self.biz_date = biz_date
        # The scheduled time. The format is YYYY-MM-DD HH:mm:ss.
        self.due_time = due_time
        # The execution duration, in seconds.
        self.duration = duration
        # The execution end time.
        self.end_execute_time = end_execute_time
        # The node extension information, which includes specific information for instances of different business systems, such as the file ID of a pipeline, whether a logical table is a hierarchy dimension, mid node information, and the instance output name.
        self.extend_info = extend_info
        # Indicates whether a related baseline exists.
        self.has_related_baseline = has_related_baseline
        # The instance ID.
        self.id = id
        # Indicates whether the instance is a daily instance in a non-scheduling period.
        self.in_non_schedule_period = in_non_schedule_period
        # The sequence number of the hourly or minutely instance.
        self.index = index
        # The node details.
        self.node_info = node_info
        # The number of retries, which is equal to the number of runs minus one.
        self.retry_times = retry_times
        # Indicates whether the instance is scheduled within a scheduling period. The elements are true or false strings.
        self.schedule_in_period = schedule_in_period
        # The execution start time.
        self.start_execute_time = start_execute_time
        # The instance status.
        self.status_list = status_list
        # The type of the instance, such as data backfill, periodic, or manual.
        self.type = type

    def validate(self):
        if self.node_info:
            self.node_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_retry_times is not None:
            result['AutoRetryTimes'] = self.auto_retry_times

        if self.belong_baseline_name is not None:
            result['BelongBaselineName'] = self.belong_baseline_name

        if self.biz_date is not None:
            result['BizDate'] = self.biz_date

        if self.due_time is not None:
            result['DueTime'] = self.due_time

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.end_execute_time is not None:
            result['EndExecuteTime'] = self.end_execute_time

        if self.extend_info is not None:
            result['ExtendInfo'] = self.extend_info

        if self.has_related_baseline is not None:
            result['HasRelatedBaseline'] = self.has_related_baseline

        if self.id is not None:
            result['Id'] = self.id

        if self.in_non_schedule_period is not None:
            result['InNonSchedulePeriod'] = self.in_non_schedule_period

        if self.index is not None:
            result['Index'] = self.index

        if self.node_info is not None:
            result['NodeInfo'] = self.node_info.to_map()

        if self.retry_times is not None:
            result['RetryTimes'] = self.retry_times

        if self.schedule_in_period is not None:
            result['ScheduleInPeriod'] = self.schedule_in_period

        if self.start_execute_time is not None:
            result['StartExecuteTime'] = self.start_execute_time

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoRetryTimes') is not None:
            self.auto_retry_times = m.get('AutoRetryTimes')

        if m.get('BelongBaselineName') is not None:
            self.belong_baseline_name = m.get('BelongBaselineName')

        if m.get('BizDate') is not None:
            self.biz_date = m.get('BizDate')

        if m.get('DueTime') is not None:
            self.due_time = m.get('DueTime')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('EndExecuteTime') is not None:
            self.end_execute_time = m.get('EndExecuteTime')

        if m.get('ExtendInfo') is not None:
            self.extend_info = m.get('ExtendInfo')

        if m.get('HasRelatedBaseline') is not None:
            self.has_related_baseline = m.get('HasRelatedBaseline')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('InNonSchedulePeriod') is not None:
            self.in_non_schedule_period = m.get('InNonSchedulePeriod')

        if m.get('Index') is not None:
            self.index = m.get('Index')

        if m.get('NodeInfo') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfo()
            self.node_info = temp_model.from_map(m.get('NodeInfo'))

        if m.get('RetryTimes') is not None:
            self.retry_times = m.get('RetryTimes')

        if m.get('ScheduleInPeriod') is not None:
            self.schedule_in_period = m.get('ScheduleInPeriod')

        if m.get('StartExecuteTime') is not None:
            self.start_execute_time = m.get('StartExecuteTime')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfo(DaraModel):
    def __init__(
        self,
        biz_unit_id: int = None,
        biz_unit_name: str = None,
        brief_resource_group_dto: main_models.ListInstancesResponseBodyPageResultDataNodeInfoBriefResourceGroupDto = None,
        config_brief_resource_group_dto: main_models.ListInstancesResponseBodyPageResultDataNodeInfoConfigBriefResourceGroupDto = None,
        create_time: str = None,
        creator: main_models.ListInstancesResponseBodyPageResultDataNodeInfoCreator = None,
        description: str = None,
        directory_config: main_models.ListInstancesResponseBodyPageResultDataNodeInfoDirectoryConfig = None,
        dry_run: bool = None,
        from_: str = None,
        has_dev: bool = None,
        has_prod: bool = None,
        http_path: str = None,
        id: str = None,
        last_modified_time: str = None,
        modifier: main_models.ListInstancesResponseBodyPageResultDataNodeInfoModifier = None,
        name: str = None,
        node_task_tag_list: List[main_models.ListInstancesResponseBodyPageResultDataNodeInfoNodeTaskTagList] = None,
        output_tables: List[str] = None,
        owner_list: List[main_models.ListInstancesResponseBodyPageResultDataNodeInfoOwnerList] = None,
        priority_list: List[str] = None,
        process_ways: List[str] = None,
        project_dto: main_models.ListInstancesResponseBodyPageResultDataNodeInfoProjectDTO = None,
        resource_group_list: List[str] = None,
        schedule_paused: bool = None,
        schedule_period_list: List[str] = None,
        source_systems: List[str] = None,
        sub_detail_type: str = None,
        tag: str = None,
        task_group: str = None,
        task_tag_id_list: List[int] = None,
        tenant: int = None,
        type: str = None,
    ):
        # The business unit ID.
        self.biz_unit_id = biz_unit_id
        # The business unit.
        self.biz_unit_name = biz_unit_name
        # The resource group information.
        self.brief_resource_group_dto = brief_resource_group_dto
        # The configured resource group information.
        self.config_brief_resource_group_dto = config_brief_resource_group_dto
        # The creation time in the YYYY-MM-DD HH:mm:ss format.
        self.create_time = create_time
        # The creator of the node.
        self.creator = creator
        # The description of the node.
        self.description = description
        # The directory configuration.
        self.directory_config = directory_config
        # Specifies whether dry-run mode is enabled.
        self.dry_run = dry_run
        # The source of the node.
        self.from_ = from_
        # Specifies whether the development environment is available.
        self.has_dev = has_dev
        # Specifies whether the production environment is available.
        self.has_prod = has_prod
        # HTTP path
        self.http_path = http_path
        # The node ID.
        self.id = id
        # The last modified time.
        self.last_modified_time = last_modified_time
        # The modifier.
        self.modifier = modifier
        # The name of the node.
        self.name = name
        # The task tag list.
        self.node_task_tag_list = node_task_tag_list
        # The output table information.
        self.output_tables = output_tables
        # The owner.
        self.owner_list = owner_list
        # The priorities. Valid values:
        # - HIGHEST
        # - HIGH
        # - MIDDLE
        # - LOW
        # - LOWEST
        self.priority_list = priority_list
        # The processing method.
        self.process_ways = process_ways
        # The project information.
        self.project_dto = project_dto
        # The resource groups used for running the node.
        self.resource_group_list = resource_group_list
        # Specifies whether scheduling is paused.
        self.schedule_paused = schedule_paused
        # The scheduling period.
        self.schedule_period_list = schedule_period_list
        # The source systems.
        self.source_systems = source_systems
        # The sub-business types. Valid values:
        # - MAX_COMPUTE_SQL
        # - HIVE_SQL
        # - SHELL
        # - PYTHON
        # - ONE_SERVICE_SQL
        # - DATABASE_SQL
        self.sub_detail_type = sub_detail_type
        # The tag information.
        self.tag = tag
        # The task group.
        self.task_group = task_group
        # The task tag ID list.
        self.task_tag_id_list = task_tag_id_list
        # The tenant ID.
        self.tenant = tenant
        # The business type of the node. Valid values:
        # - SCRIPT: script
        # - LOGICAL_TABLE: logical table
        self.type = type

    def validate(self):
        if self.brief_resource_group_dto:
            self.brief_resource_group_dto.validate()
        if self.config_brief_resource_group_dto:
            self.config_brief_resource_group_dto.validate()
        if self.creator:
            self.creator.validate()
        if self.directory_config:
            self.directory_config.validate()
        if self.modifier:
            self.modifier.validate()
        if self.node_task_tag_list:
            for v1 in self.node_task_tag_list:
                 if v1:
                    v1.validate()
        if self.owner_list:
            for v1 in self.owner_list:
                 if v1:
                    v1.validate()
        if self.project_dto:
            self.project_dto.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.biz_unit_name is not None:
            result['BizUnitName'] = self.biz_unit_name

        if self.brief_resource_group_dto is not None:
            result['BriefResourceGroupDto'] = self.brief_resource_group_dto.to_map()

        if self.config_brief_resource_group_dto is not None:
            result['ConfigBriefResourceGroupDto'] = self.config_brief_resource_group_dto.to_map()

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.creator is not None:
            result['Creator'] = self.creator.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.directory_config is not None:
            result['DirectoryConfig'] = self.directory_config.to_map()

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.from_ is not None:
            result['From'] = self.from_

        if self.has_dev is not None:
            result['HasDev'] = self.has_dev

        if self.has_prod is not None:
            result['HasProd'] = self.has_prod

        if self.http_path is not None:
            result['HttpPath'] = self.http_path

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modified_time is not None:
            result['LastModifiedTime'] = self.last_modified_time

        if self.modifier is not None:
            result['Modifier'] = self.modifier.to_map()

        if self.name is not None:
            result['Name'] = self.name

        result['NodeTaskTagList'] = []
        if self.node_task_tag_list is not None:
            for k1 in self.node_task_tag_list:
                result['NodeTaskTagList'].append(k1.to_map() if k1 else None)

        if self.output_tables is not None:
            result['OutputTables'] = self.output_tables

        result['OwnerList'] = []
        if self.owner_list is not None:
            for k1 in self.owner_list:
                result['OwnerList'].append(k1.to_map() if k1 else None)

        if self.priority_list is not None:
            result['PriorityList'] = self.priority_list

        if self.process_ways is not None:
            result['ProcessWays'] = self.process_ways

        if self.project_dto is not None:
            result['ProjectDTO'] = self.project_dto.to_map()

        if self.resource_group_list is not None:
            result['ResourceGroupList'] = self.resource_group_list

        if self.schedule_paused is not None:
            result['SchedulePaused'] = self.schedule_paused

        if self.schedule_period_list is not None:
            result['SchedulePeriodList'] = self.schedule_period_list

        if self.source_systems is not None:
            result['SourceSystems'] = self.source_systems

        if self.sub_detail_type is not None:
            result['SubDetailType'] = self.sub_detail_type

        if self.tag is not None:
            result['Tag'] = self.tag

        if self.task_group is not None:
            result['TaskGroup'] = self.task_group

        if self.task_tag_id_list is not None:
            result['TaskTagIdList'] = self.task_tag_id_list

        if self.tenant is not None:
            result['Tenant'] = self.tenant

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('BizUnitName') is not None:
            self.biz_unit_name = m.get('BizUnitName')

        if m.get('BriefResourceGroupDto') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoBriefResourceGroupDto()
            self.brief_resource_group_dto = temp_model.from_map(m.get('BriefResourceGroupDto'))

        if m.get('ConfigBriefResourceGroupDto') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoConfigBriefResourceGroupDto()
            self.config_brief_resource_group_dto = temp_model.from_map(m.get('ConfigBriefResourceGroupDto'))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Creator') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoCreator()
            self.creator = temp_model.from_map(m.get('Creator'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DirectoryConfig') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoDirectoryConfig()
            self.directory_config = temp_model.from_map(m.get('DirectoryConfig'))

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('HasDev') is not None:
            self.has_dev = m.get('HasDev')

        if m.get('HasProd') is not None:
            self.has_prod = m.get('HasProd')

        if m.get('HttpPath') is not None:
            self.http_path = m.get('HttpPath')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifiedTime') is not None:
            self.last_modified_time = m.get('LastModifiedTime')

        if m.get('Modifier') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoModifier()
            self.modifier = temp_model.from_map(m.get('Modifier'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.node_task_tag_list = []
        if m.get('NodeTaskTagList') is not None:
            for k1 in m.get('NodeTaskTagList'):
                temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoNodeTaskTagList()
                self.node_task_tag_list.append(temp_model.from_map(k1))

        if m.get('OutputTables') is not None:
            self.output_tables = m.get('OutputTables')

        self.owner_list = []
        if m.get('OwnerList') is not None:
            for k1 in m.get('OwnerList'):
                temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoOwnerList()
                self.owner_list.append(temp_model.from_map(k1))

        if m.get('PriorityList') is not None:
            self.priority_list = m.get('PriorityList')

        if m.get('ProcessWays') is not None:
            self.process_ways = m.get('ProcessWays')

        if m.get('ProjectDTO') is not None:
            temp_model = main_models.ListInstancesResponseBodyPageResultDataNodeInfoProjectDTO()
            self.project_dto = temp_model.from_map(m.get('ProjectDTO'))

        if m.get('ResourceGroupList') is not None:
            self.resource_group_list = m.get('ResourceGroupList')

        if m.get('SchedulePaused') is not None:
            self.schedule_paused = m.get('SchedulePaused')

        if m.get('SchedulePeriodList') is not None:
            self.schedule_period_list = m.get('SchedulePeriodList')

        if m.get('SourceSystems') is not None:
            self.source_systems = m.get('SourceSystems')

        if m.get('SubDetailType') is not None:
            self.sub_detail_type = m.get('SubDetailType')

        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        if m.get('TaskGroup') is not None:
            self.task_group = m.get('TaskGroup')

        if m.get('TaskTagIdList') is not None:
            self.task_tag_id_list = m.get('TaskTagIdList')

        if m.get('Tenant') is not None:
            self.tenant = m.get('Tenant')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoProjectDTO(DaraModel):
    def __init__(
        self,
        mode_enum: str = None,
        project_id: int = None,
        project_name: str = None,
        project_name_cn: str = None,
        project_type: str = None,
    ):
        # The project mode.
        self.mode_enum = mode_enum
        # The project ID.
        self.project_id = project_id
        # The project name.
        self.project_name = project_name
        # The Chinese project name.
        self.project_name_cn = project_name_cn
        # The project type.
        self.project_type = project_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode_enum is not None:
            result['ModeEnum'] = self.mode_enum

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.project_name_cn is not None:
            result['ProjectNameCn'] = self.project_name_cn

        if self.project_type is not None:
            result['ProjectType'] = self.project_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModeEnum') is not None:
            self.mode_enum = m.get('ModeEnum')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('ProjectNameCn') is not None:
            self.project_name_cn = m.get('ProjectNameCn')

        if m.get('ProjectType') is not None:
            self.project_type = m.get('ProjectType')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoOwnerList(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
    ):
        # The user ID.
        self.id = id
        # The username.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoNodeTaskTagList(DaraModel):
    def __init__(
        self,
        tag_id: int = None,
        task_tag_name: str = None,
    ):
        # The tag ID.
        self.tag_id = tag_id
        # The task tag name.
        self.task_tag_name = task_tag_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_id is not None:
            result['TagId'] = self.tag_id

        if self.task_tag_name is not None:
            result['TaskTagName'] = self.task_tag_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagId') is not None:
            self.tag_id = m.get('TagId')

        if m.get('TaskTagName') is not None:
            self.task_tag_name = m.get('TaskTagName')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoModifier(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
    ):
        # The username.
        self.id = id
        # The username.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoDirectoryConfig(DaraModel):
    def __init__(
        self,
        directory: str = None,
        tree_node_category: int = None,
    ):
        # The directory path.
        self.directory = directory
        # The menu tree type, which is consistent with the enumeration defined in the resource subdomain.
        self.tree_node_category = tree_node_category

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directory is not None:
            result['Directory'] = self.directory

        if self.tree_node_category is not None:
            result['TreeNodeCategory'] = self.tree_node_category

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Directory') is not None:
            self.directory = m.get('Directory')

        if m.get('TreeNodeCategory') is not None:
            self.tree_node_category = m.get('TreeNodeCategory')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoCreator(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
    ):
        # The user ID.
        self.id = id
        # The username.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoConfigBriefResourceGroupDto(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
        status: str = None,
    ):
        # The resource group ID.
        self.id = id
        # The resource group name.
        self.name = name
        # The resource group status.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class ListInstancesResponseBodyPageResultDataNodeInfoBriefResourceGroupDto(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
        status: str = None,
    ):
        # The resource group ID.
        self.id = id
        # The resource group name.
        self.name = name
        # The resource group status.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

