# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class DescribeReplicationJobsResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        replication_jobs: main_models.DescribeReplicationJobsResponseBodyReplicationJobs = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The page number of the migration task list.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        self.replication_jobs = replication_jobs
        # The request ID.
        self.request_id = request_id
        # The total number of migration jobs.
        self.total_count = total_count

    def validate(self):
        if self.replication_jobs:
            self.replication_jobs.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.replication_jobs is not None:
            result['ReplicationJobs'] = self.replication_jobs.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ReplicationJobs') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobs()
            self.replication_jobs = temp_model.from_map(m.get('ReplicationJobs'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobs(DaraModel):
    def __init__(
        self,
        replication_job: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJob] = None,
    ):
        self.replication_job = replication_job

    def validate(self):
        if self.replication_job:
            for v1 in self.replication_job:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ReplicationJob'] = []
        if self.replication_job is not None:
            for k1 in self.replication_job:
                result['ReplicationJob'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.replication_job = []
        if m.get('ReplicationJob') is not None:
            for k1 in m.get('ReplicationJob'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJob()
                self.replication_job.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJob(DaraModel):
    def __init__(
        self,
        business_status: str = None,
        container_namespace: str = None,
        container_repository: str = None,
        container_tag: str = None,
        creation_time: str = None,
        data_disks: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisks = None,
        description: str = None,
        disks: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisks = None,
        end_time: str = None,
        error_code: str = None,
        frequency: int = None,
        image_id: str = None,
        image_name: str = None,
        instance_id: str = None,
        instance_ram_role: str = None,
        instance_type: str = None,
        job_id: str = None,
        job_type: int = None,
        launch_check_instances: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobLaunchCheckInstances = None,
        launch_template_id: str = None,
        launch_template_version: str = None,
        license_type: str = None,
        max_number_of_image_to_keep: int = None,
        name: str = None,
        net_mode: int = None,
        progress: float = None,
        region_id: str = None,
        replication_job_runs: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobReplicationJobRuns = None,
        replication_parameters: str = None,
        resource_group_id: str = None,
        run_once: bool = None,
        scheduled_start_time: str = None,
        source_id: str = None,
        start_time: str = None,
        status: str = None,
        status_info: str = None,
        system_disk_parts: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobSystemDiskParts = None,
        system_disk_size: int = None,
        tags: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobTags = None,
        target_type: str = None,
        transition_instance_id: str = None,
        v_switch_id: str = None,
        valid_time: str = None,
        vpc_id: str = None,
        workgroup_id: str = None,
    ):
        self.business_status = business_status
        self.container_namespace = container_namespace
        self.container_repository = container_repository
        self.container_tag = container_tag
        self.creation_time = creation_time
        self.data_disks = data_disks
        self.description = description
        self.disks = disks
        self.end_time = end_time
        self.error_code = error_code
        self.frequency = frequency
        self.image_id = image_id
        self.image_name = image_name
        self.instance_id = instance_id
        self.instance_ram_role = instance_ram_role
        self.instance_type = instance_type
        self.job_id = job_id
        self.job_type = job_type
        self.launch_check_instances = launch_check_instances
        self.launch_template_id = launch_template_id
        self.launch_template_version = launch_template_version
        self.license_type = license_type
        self.max_number_of_image_to_keep = max_number_of_image_to_keep
        self.name = name
        self.net_mode = net_mode
        self.progress = progress
        self.region_id = region_id
        self.replication_job_runs = replication_job_runs
        self.replication_parameters = replication_parameters
        self.resource_group_id = resource_group_id
        self.run_once = run_once
        self.scheduled_start_time = scheduled_start_time
        self.source_id = source_id
        self.start_time = start_time
        self.status = status
        self.status_info = status_info
        self.system_disk_parts = system_disk_parts
        self.system_disk_size = system_disk_size
        self.tags = tags
        self.target_type = target_type
        self.transition_instance_id = transition_instance_id
        self.v_switch_id = v_switch_id
        self.valid_time = valid_time
        self.vpc_id = vpc_id
        self.workgroup_id = workgroup_id

    def validate(self):
        if self.data_disks:
            self.data_disks.validate()
        if self.disks:
            self.disks.validate()
        if self.launch_check_instances:
            self.launch_check_instances.validate()
        if self.replication_job_runs:
            self.replication_job_runs.validate()
        if self.system_disk_parts:
            self.system_disk_parts.validate()
        if self.tags:
            self.tags.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_status is not None:
            result['BusinessStatus'] = self.business_status

        if self.container_namespace is not None:
            result['ContainerNamespace'] = self.container_namespace

        if self.container_repository is not None:
            result['ContainerRepository'] = self.container_repository

        if self.container_tag is not None:
            result['ContainerTag'] = self.container_tag

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.data_disks is not None:
            result['DataDisks'] = self.data_disks.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.disks is not None:
            result['Disks'] = self.disks.to_map()

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.frequency is not None:
            result['Frequency'] = self.frequency

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_ram_role is not None:
            result['InstanceRamRole'] = self.instance_ram_role

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.launch_check_instances is not None:
            result['LaunchCheckInstances'] = self.launch_check_instances.to_map()

        if self.launch_template_id is not None:
            result['LaunchTemplateId'] = self.launch_template_id

        if self.launch_template_version is not None:
            result['LaunchTemplateVersion'] = self.launch_template_version

        if self.license_type is not None:
            result['LicenseType'] = self.license_type

        if self.max_number_of_image_to_keep is not None:
            result['MaxNumberOfImageToKeep'] = self.max_number_of_image_to_keep

        if self.name is not None:
            result['Name'] = self.name

        if self.net_mode is not None:
            result['NetMode'] = self.net_mode

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.replication_job_runs is not None:
            result['ReplicationJobRuns'] = self.replication_job_runs.to_map()

        if self.replication_parameters is not None:
            result['ReplicationParameters'] = self.replication_parameters

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.run_once is not None:
            result['RunOnce'] = self.run_once

        if self.scheduled_start_time is not None:
            result['ScheduledStartTime'] = self.scheduled_start_time

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        if self.status_info is not None:
            result['StatusInfo'] = self.status_info

        if self.system_disk_parts is not None:
            result['SystemDiskParts'] = self.system_disk_parts.to_map()

        if self.system_disk_size is not None:
            result['SystemDiskSize'] = self.system_disk_size

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.transition_instance_id is not None:
            result['TransitionInstanceId'] = self.transition_instance_id

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.valid_time is not None:
            result['ValidTime'] = self.valid_time

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.workgroup_id is not None:
            result['WorkgroupId'] = self.workgroup_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessStatus') is not None:
            self.business_status = m.get('BusinessStatus')

        if m.get('ContainerNamespace') is not None:
            self.container_namespace = m.get('ContainerNamespace')

        if m.get('ContainerRepository') is not None:
            self.container_repository = m.get('ContainerRepository')

        if m.get('ContainerTag') is not None:
            self.container_tag = m.get('ContainerTag')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('DataDisks') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisks()
            self.data_disks = temp_model.from_map(m.get('DataDisks'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Disks') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisks()
            self.disks = temp_model.from_map(m.get('Disks'))

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('Frequency') is not None:
            self.frequency = m.get('Frequency')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceRamRole') is not None:
            self.instance_ram_role = m.get('InstanceRamRole')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('LaunchCheckInstances') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobLaunchCheckInstances()
            self.launch_check_instances = temp_model.from_map(m.get('LaunchCheckInstances'))

        if m.get('LaunchTemplateId') is not None:
            self.launch_template_id = m.get('LaunchTemplateId')

        if m.get('LaunchTemplateVersion') is not None:
            self.launch_template_version = m.get('LaunchTemplateVersion')

        if m.get('LicenseType') is not None:
            self.license_type = m.get('LicenseType')

        if m.get('MaxNumberOfImageToKeep') is not None:
            self.max_number_of_image_to_keep = m.get('MaxNumberOfImageToKeep')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NetMode') is not None:
            self.net_mode = m.get('NetMode')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ReplicationJobRuns') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobReplicationJobRuns()
            self.replication_job_runs = temp_model.from_map(m.get('ReplicationJobRuns'))

        if m.get('ReplicationParameters') is not None:
            self.replication_parameters = m.get('ReplicationParameters')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RunOnce') is not None:
            self.run_once = m.get('RunOnce')

        if m.get('ScheduledStartTime') is not None:
            self.scheduled_start_time = m.get('ScheduledStartTime')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StatusInfo') is not None:
            self.status_info = m.get('StatusInfo')

        if m.get('SystemDiskParts') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobSystemDiskParts()
            self.system_disk_parts = temp_model.from_map(m.get('SystemDiskParts'))

        if m.get('SystemDiskSize') is not None:
            self.system_disk_size = m.get('SystemDiskSize')

        if m.get('Tags') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('TransitionInstanceId') is not None:
            self.transition_instance_id = m.get('TransitionInstanceId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ValidTime') is not None:
            self.valid_time = m.get('ValidTime')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('WorkgroupId') is not None:
            self.workgroup_id = m.get('WorkgroupId')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobTags(DaraModel):
    def __init__(
        self,
        tag: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobTagsTag] = None,
    ):
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobTagsTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobTagsTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobSystemDiskParts(DaraModel):
    def __init__(
        self,
        system_disk_part: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobSystemDiskPartsSystemDiskPart] = None,
    ):
        self.system_disk_part = system_disk_part

    def validate(self):
        if self.system_disk_part:
            for v1 in self.system_disk_part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['SystemDiskPart'] = []
        if self.system_disk_part is not None:
            for k1 in self.system_disk_part:
                result['SystemDiskPart'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.system_disk_part = []
        if m.get('SystemDiskPart') is not None:
            for k1 in m.get('SystemDiskPart'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobSystemDiskPartsSystemDiskPart()
                self.system_disk_part.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobSystemDiskPartsSystemDiskPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        device: str = None,
        size_bytes: int = None,
    ):
        self.block = block
        self.device = device
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.device is not None:
            result['Device'] = self.device

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobReplicationJobRuns(DaraModel):
    def __init__(
        self,
        replication_job_run: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobReplicationJobRunsReplicationJobRun] = None,
    ):
        self.replication_job_run = replication_job_run

    def validate(self):
        if self.replication_job_run:
            for v1 in self.replication_job_run:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ReplicationJobRun'] = []
        if self.replication_job_run is not None:
            for k1 in self.replication_job_run:
                result['ReplicationJobRun'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.replication_job_run = []
        if m.get('ReplicationJobRun') is not None:
            for k1 in m.get('ReplicationJobRun'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobReplicationJobRunsReplicationJobRun()
                self.replication_job_run.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobReplicationJobRunsReplicationJobRun(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        image_id: str = None,
        start_time: str = None,
        type: str = None,
    ):
        self.end_time = end_time
        self.image_id = image_id
        self.start_time = start_time
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobLaunchCheckInstances(DaraModel):
    def __init__(
        self,
        launch_check_instance: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobLaunchCheckInstancesLaunchCheckInstance] = None,
    ):
        self.launch_check_instance = launch_check_instance

    def validate(self):
        if self.launch_check_instance:
            for v1 in self.launch_check_instance:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['LaunchCheckInstance'] = []
        if self.launch_check_instance is not None:
            for k1 in self.launch_check_instance:
                result['LaunchCheckInstance'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.launch_check_instance = []
        if m.get('LaunchCheckInstance') is not None:
            for k1 in m.get('LaunchCheckInstance'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobLaunchCheckInstancesLaunchCheckInstance()
                self.launch_check_instance.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobLaunchCheckInstancesLaunchCheckInstance(DaraModel):
    def __init__(
        self,
        check_instance_id: str = None,
        check_status: str = None,
        check_time: str = None,
        error_info: str = None,
    ):
        self.check_instance_id = check_instance_id
        self.check_status = check_status
        self.check_time = check_time
        self.error_info = error_info

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_instance_id is not None:
            result['CheckInstanceId'] = self.check_instance_id

        if self.check_status is not None:
            result['CheckStatus'] = self.check_status

        if self.check_time is not None:
            result['CheckTime'] = self.check_time

        if self.error_info is not None:
            result['ErrorInfo'] = self.error_info

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckInstanceId') is not None:
            self.check_instance_id = m.get('CheckInstanceId')

        if m.get('CheckStatus') is not None:
            self.check_status = m.get('CheckStatus')

        if m.get('CheckTime') is not None:
            self.check_time = m.get('CheckTime')

        if m.get('ErrorInfo') is not None:
            self.error_info = m.get('ErrorInfo')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisks(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksData = None,
        system: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystem = None,
    ):
        self.data = data
        self.system = system

    def validate(self):
        if self.data:
            self.data.validate()
        if self.system:
            self.system.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.system is not None:
            result['System'] = self.system.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('System') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystem()
            self.system = temp_model.from_map(m.get('System'))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystem(DaraModel):
    def __init__(
        self,
        disk_id: str = None,
        lvm: bool = None,
        parts: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystemParts = None,
        size: int = None,
    ):
        self.disk_id = disk_id
        self.lvm = lvm
        self.parts = parts
        self.size = size

    def validate(self):
        if self.parts:
            self.parts.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_id is not None:
            result['DiskId'] = self.disk_id

        if self.lvm is not None:
            result['LVM'] = self.lvm

        if self.parts is not None:
            result['Parts'] = self.parts.to_map()

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskId') is not None:
            self.disk_id = m.get('DiskId')

        if m.get('LVM') is not None:
            self.lvm = m.get('LVM')

        if m.get('Parts') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystemParts()
            self.parts = temp_model.from_map(m.get('Parts'))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystemParts(DaraModel):
    def __init__(
        self,
        part: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystemPartsPart] = None,
    ):
        self.part = part

    def validate(self):
        if self.part:
            for v1 in self.part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Part'] = []
        if self.part is not None:
            for k1 in self.part:
                result['Part'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.part = []
        if m.get('Part') is not None:
            for k1 in m.get('Part'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystemPartsPart()
                self.part.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksSystemPartsPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        path: str = None,
        size_bytes: int = None,
    ):
        self.block = block
        self.path = path
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksData(DaraModel):
    def __init__(
        self,
        data: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataData] = None,
    ):
        self.data = data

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataData()
                self.data.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataData(DaraModel):
    def __init__(
        self,
        disk_id: str = None,
        lvm: bool = None,
        parts: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataDataParts = None,
        size: int = None,
    ):
        self.disk_id = disk_id
        self.lvm = lvm
        self.parts = parts
        self.size = size

    def validate(self):
        if self.parts:
            self.parts.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_id is not None:
            result['DiskId'] = self.disk_id

        if self.lvm is not None:
            result['LVM'] = self.lvm

        if self.parts is not None:
            result['Parts'] = self.parts.to_map()

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskId') is not None:
            self.disk_id = m.get('DiskId')

        if m.get('LVM') is not None:
            self.lvm = m.get('LVM')

        if m.get('Parts') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataDataParts()
            self.parts = temp_model.from_map(m.get('Parts'))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataDataParts(DaraModel):
    def __init__(
        self,
        part: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataDataPartsPart] = None,
    ):
        self.part = part

    def validate(self):
        if self.part:
            for v1 in self.part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Part'] = []
        if self.part is not None:
            for k1 in self.part:
                result['Part'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.part = []
        if m.get('Part') is not None:
            for k1 in m.get('Part'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataDataPartsPart()
                self.part.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDisksDataDataPartsPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        path: str = None,
        size_bytes: int = None,
    ):
        self.block = block
        self.path = path
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisks(DaraModel):
    def __init__(
        self,
        data_disk: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDisk] = None,
    ):
        self.data_disk = data_disk

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DataDisk'] = []
        if self.data_disk is not None:
            for k1 in self.data_disk:
                result['DataDisk'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDisk(DaraModel):
    def __init__(
        self,
        index: int = None,
        parts: main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDiskParts = None,
        size: int = None,
    ):
        self.index = index
        self.parts = parts
        self.size = size

    def validate(self):
        if self.parts:
            self.parts.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.index is not None:
            result['Index'] = self.index

        if self.parts is not None:
            result['Parts'] = self.parts.to_map()

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Index') is not None:
            self.index = m.get('Index')

        if m.get('Parts') is not None:
            temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDiskParts()
            self.parts = temp_model.from_map(m.get('Parts'))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDiskParts(DaraModel):
    def __init__(
        self,
        part: List[main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDiskPartsPart] = None,
    ):
        self.part = part

    def validate(self):
        if self.part:
            for v1 in self.part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Part'] = []
        if self.part is not None:
            for k1 in self.part:
                result['Part'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.part = []
        if m.get('Part') is not None:
            for k1 in m.get('Part'):
                temp_model = main_models.DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDiskPartsPart()
                self.part.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsResponseBodyReplicationJobsReplicationJobDataDisksDataDiskPartsPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        device: str = None,
        size_bytes: int = None,
    ):
        self.block = block
        self.device = device
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.device is not None:
            result['Device'] = self.device

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

