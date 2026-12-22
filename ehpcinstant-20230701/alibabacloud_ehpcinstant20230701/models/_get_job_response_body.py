# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ehpcinstant20230701 import models as main_models
from darabonba.model import DaraModel

class GetJobResponseBody(DaraModel):
    def __init__(
        self,
        job_info: main_models.GetJobResponseBodyJobInfo = None,
        request_id: str = None,
    ):
        # The job details.
        self.job_info = job_info
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.job_info:
            self.job_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_info is not None:
            result['JobInfo'] = self.job_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobInfo') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfo()
            self.job_info = temp_model.from_map(m.get('JobInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetJobResponseBodyJobInfo(DaraModel):
    def __init__(
        self,
        app_extra_info: str = None,
        create_time: str = None,
        dependency_policy: main_models.GetJobResponseBodyJobInfoDependencyPolicy = None,
        deployment_policy: main_models.GetJobResponseBodyJobInfoDeploymentPolicy = None,
        end_time: str = None,
        job_description: str = None,
        job_id: str = None,
        job_name: str = None,
        job_scheduler: str = None,
        security_policy: main_models.GetJobResponseBodyJobInfoSecurityPolicy = None,
        start_time: str = None,
        status: str = None,
        tasks: List[main_models.GetJobResponseBodyJobInfoTasks] = None,
    ):
        # The additional information about the application.
        self.app_extra_info = app_extra_info
        # The time when the job was submitted. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.create_time = create_time
        # The dependency policy.
        self.dependency_policy = dependency_policy
        # The resource deployment policy.
        self.deployment_policy = deployment_policy
        # The time when the job ended. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.end_time = end_time
        # The job description.
        self.job_description = job_description
        # The job ID.
        self.job_id = job_id
        # The job name.
        self.job_name = job_name
        self.job_scheduler = job_scheduler
        # The security policy.
        self.security_policy = security_policy
        # The time when the job started. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.start_time = start_time
        # The job status. Valid values:
        # - Pending: The job is queued.
        # - Initing: The job is being initialized.
        # - Succeed: The job completed successfully.
        # - Failed: The job failed.
        # - Running: The job is running.
        # - Exception: A scheduling exception occurred.
        # - Retrying: The job is being retried.
        # - Expired: The job timed out.
        # - Deleted: The job is deleted.
        # - Suspended: The job is suspended.
        # - Restarting: The job is being restarted.
        self.status = status
        # The list of tasks. Currently, only one task is supported.
        self.tasks = tasks

    def validate(self):
        if self.dependency_policy:
            self.dependency_policy.validate()
        if self.deployment_policy:
            self.deployment_policy.validate()
        if self.security_policy:
            self.security_policy.validate()
        if self.tasks:
            for v1 in self.tasks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_extra_info is not None:
            result['AppExtraInfo'] = self.app_extra_info

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dependency_policy is not None:
            result['DependencyPolicy'] = self.dependency_policy.to_map()

        if self.deployment_policy is not None:
            result['DeploymentPolicy'] = self.deployment_policy.to_map()

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.job_description is not None:
            result['JobDescription'] = self.job_description

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_name is not None:
            result['JobName'] = self.job_name

        if self.job_scheduler is not None:
            result['JobScheduler'] = self.job_scheduler

        if self.security_policy is not None:
            result['SecurityPolicy'] = self.security_policy.to_map()

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        result['Tasks'] = []
        if self.tasks is not None:
            for k1 in self.tasks:
                result['Tasks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppExtraInfo') is not None:
            self.app_extra_info = m.get('AppExtraInfo')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DependencyPolicy') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoDependencyPolicy()
            self.dependency_policy = temp_model.from_map(m.get('DependencyPolicy'))

        if m.get('DeploymentPolicy') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoDeploymentPolicy()
            self.deployment_policy = temp_model.from_map(m.get('DeploymentPolicy'))

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('JobDescription') is not None:
            self.job_description = m.get('JobDescription')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobName') is not None:
            self.job_name = m.get('JobName')

        if m.get('JobScheduler') is not None:
            self.job_scheduler = m.get('JobScheduler')

        if m.get('SecurityPolicy') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoSecurityPolicy()
            self.security_policy = temp_model.from_map(m.get('SecurityPolicy'))

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tasks = []
        if m.get('Tasks') is not None:
            for k1 in m.get('Tasks'):
                temp_model = main_models.GetJobResponseBodyJobInfoTasks()
                self.tasks.append(temp_model.from_map(k1))

        return self

class GetJobResponseBodyJobInfoTasks(DaraModel):
    def __init__(
        self,
        executor_policy: main_models.GetJobResponseBodyJobInfoTasksExecutorPolicy = None,
        executor_status: List[main_models.GetJobResponseBodyJobInfoTasksExecutorStatus] = None,
        task_name: str = None,
        task_spec: main_models.GetJobResponseBodyJobInfoTasksTaskSpec = None,
        task_sustainable: bool = None,
    ):
        # The task execution policy.
        self.executor_policy = executor_policy
        # The task execution status.
        self.executor_status = executor_status
        # The task name.
        self.task_name = task_name
        # The task specification details.
        self.task_spec = task_spec
        # Specifies whether the job is a long-running job.
        self.task_sustainable = task_sustainable

    def validate(self):
        if self.executor_policy:
            self.executor_policy.validate()
        if self.executor_status:
            for v1 in self.executor_status:
                 if v1:
                    v1.validate()
        if self.task_spec:
            self.task_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.executor_policy is not None:
            result['ExecutorPolicy'] = self.executor_policy.to_map()

        result['ExecutorStatus'] = []
        if self.executor_status is not None:
            for k1 in self.executor_status:
                result['ExecutorStatus'].append(k1.to_map() if k1 else None)

        if self.task_name is not None:
            result['TaskName'] = self.task_name

        if self.task_spec is not None:
            result['TaskSpec'] = self.task_spec.to_map()

        if self.task_sustainable is not None:
            result['TaskSustainable'] = self.task_sustainable

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExecutorPolicy') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoTasksExecutorPolicy()
            self.executor_policy = temp_model.from_map(m.get('ExecutorPolicy'))

        self.executor_status = []
        if m.get('ExecutorStatus') is not None:
            for k1 in m.get('ExecutorStatus'):
                temp_model = main_models.GetJobResponseBodyJobInfoTasksExecutorStatus()
                self.executor_status.append(temp_model.from_map(k1))

        if m.get('TaskName') is not None:
            self.task_name = m.get('TaskName')

        if m.get('TaskSpec') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpec()
            self.task_spec = temp_model.from_map(m.get('TaskSpec'))

        if m.get('TaskSustainable') is not None:
            self.task_sustainable = m.get('TaskSustainable')

        return self

class GetJobResponseBodyJobInfoTasksTaskSpec(DaraModel):
    def __init__(
        self,
        dataset_ids: List[str] = None,
        resource: main_models.GetJobResponseBodyJobInfoTasksTaskSpecResource = None,
        retry_policy: main_models.GetJobResponseBodyJobInfoTasksTaskSpecRetryPolicy = None,
        task_executor: List[main_models.GetJobResponseBodyJobInfoTasksTaskSpecTaskExecutor] = None,
        volume_mount: List[main_models.GetJobResponseBodyJobInfoTasksTaskSpecVolumeMount] = None,
    ):
        # The list of dataset IDs.
        self.dataset_ids = dataset_ids
        # The resource information.
        self.resource = resource
        # The task retry policy.
        self.retry_policy = retry_policy
        # The task execution configuration.
        self.task_executor = task_executor
        # The list of data volumes mounted to the task. A maximum of 10 data volumes are supported.
        self.volume_mount = volume_mount

    def validate(self):
        if self.resource:
            self.resource.validate()
        if self.retry_policy:
            self.retry_policy.validate()
        if self.task_executor:
            for v1 in self.task_executor:
                 if v1:
                    v1.validate()
        if self.volume_mount:
            for v1 in self.volume_mount:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset_ids is not None:
            result['DatasetIds'] = self.dataset_ids

        if self.resource is not None:
            result['Resource'] = self.resource.to_map()

        if self.retry_policy is not None:
            result['RetryPolicy'] = self.retry_policy.to_map()

        result['TaskExecutor'] = []
        if self.task_executor is not None:
            for k1 in self.task_executor:
                result['TaskExecutor'].append(k1.to_map() if k1 else None)

        result['VolumeMount'] = []
        if self.volume_mount is not None:
            for k1 in self.volume_mount:
                result['VolumeMount'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatasetIds') is not None:
            self.dataset_ids = m.get('DatasetIds')

        if m.get('Resource') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpecResource()
            self.resource = temp_model.from_map(m.get('Resource'))

        if m.get('RetryPolicy') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpecRetryPolicy()
            self.retry_policy = temp_model.from_map(m.get('RetryPolicy'))

        self.task_executor = []
        if m.get('TaskExecutor') is not None:
            for k1 in m.get('TaskExecutor'):
                temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpecTaskExecutor()
                self.task_executor.append(temp_model.from_map(k1))

        self.volume_mount = []
        if m.get('VolumeMount') is not None:
            for k1 in m.get('VolumeMount'):
                temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpecVolumeMount()
                self.volume_mount.append(temp_model.from_map(k1))

        return self

class GetJobResponseBodyJobInfoTasksTaskSpecVolumeMount(DaraModel):
    def __init__(
        self,
        mount_options: str = None,
        mount_path: str = None,
        volume_driver: str = None,
    ):
        # The list of mount parameters for the data volume. The parameters are in key-value pair format and passed in JSON.
        # - Sample format for mounting a NAS file system: {"server":"xxxxx-xxxxx.cn-heyuan.nas.aliyuncs.com","vers":"3","path":"/data","options":"nolock,tcp,noresvport"}
        # > server indicates the mount target address of the NAS file system. path indicates the subdirectory under the NAS path, which must start with a forward slash (/) and already exist. vers indicates the NFS protocol version used to mount the NAS file system. We recommend that you use v3. options indicates the custom parameters used when mounting the NAS file system, in the format of "xxx,xxx,xxx".
        # 
        # - Sample format for mounting an OSS bucket: {"bucket":"xxxxx", "url":"oss-cn-heyuan-internal.aliyuncs.com","path":"/data","akId":"xxxxx","akSecret":"xxxxx"}
        # > bucket indicates the name of the OSS bucket. url indicates the endpoint of the OSS bucket. You can log on to the OSS console and obtain the endpoint on the Overview page of the bucket. path indicates the directory structure relative to the root directory of the bucket when mounting. The default value is /, and the directory must already exist. akId indicates the AccessKey ID used for direct authorization. akSecret indicates the AccessKey secret used for direct authorization.
        self.mount_options = mount_options
        # The directory where the data volume is mounted.
        # 
        # > The content in the mount directory is directly overwritten by the content of the volume. Use this parameter with caution.
        self.mount_path = mount_path
        # The supported data volume types. Valid values:
        # - alicloud/nas: mounts a NAS file system.
        # - alicloud/oss: mounts an OSS bucket.
        self.volume_driver = volume_driver

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mount_options is not None:
            result['MountOptions'] = self.mount_options

        if self.mount_path is not None:
            result['MountPath'] = self.mount_path

        if self.volume_driver is not None:
            result['VolumeDriver'] = self.volume_driver

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MountOptions') is not None:
            self.mount_options = m.get('MountOptions')

        if m.get('MountPath') is not None:
            self.mount_path = m.get('MountPath')

        if m.get('VolumeDriver') is not None:
            self.volume_driver = m.get('VolumeDriver')

        return self

class GetJobResponseBodyJobInfoTasksTaskSpecTaskExecutor(DaraModel):
    def __init__(
        self,
        vm: main_models.GetJobResponseBodyJobInfoTasksTaskSpecTaskExecutorVM = None,
    ):
        # The ECS instance.
        self.vm = vm

    def validate(self):
        if self.vm:
            self.vm.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vm is not None:
            result['VM'] = self.vm.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VM') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpecTaskExecutorVM()
            self.vm = temp_model.from_map(m.get('VM'))

        return self

class GetJobResponseBodyJobInfoTasksTaskSpecTaskExecutorVM(DaraModel):
    def __init__(
        self,
        image: str = None,
        prolog_script: str = None,
        script: str = None,
    ):
        # The image ID.
        self.image = image
        # The pre-processing script. The script must be Base64-encoded.
        self.prolog_script = prolog_script
        # The job execution script. The script must be Base64-encoded.
        self.script = script

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image is not None:
            result['Image'] = self.image

        if self.prolog_script is not None:
            result['PrologScript'] = self.prolog_script

        if self.script is not None:
            result['Script'] = self.script

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('PrologScript') is not None:
            self.prolog_script = m.get('PrologScript')

        if m.get('Script') is not None:
            self.script = m.get('Script')

        return self

class GetJobResponseBodyJobInfoTasksTaskSpecRetryPolicy(DaraModel):
    def __init__(
        self,
        exit_code_actions: List[main_models.GetJobResponseBodyJobInfoTasksTaskSpecRetryPolicyExitCodeActions] = None,
        retry_count: int = None,
    ):
        # The retry rules. A maximum of 10 rules are supported.
        self.exit_code_actions = exit_code_actions
        # The number of retries. Valid values: 1 to 10. Default value: 3.
        self.retry_count = retry_count

    def validate(self):
        if self.exit_code_actions:
            for v1 in self.exit_code_actions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ExitCodeActions'] = []
        if self.exit_code_actions is not None:
            for k1 in self.exit_code_actions:
                result['ExitCodeActions'].append(k1.to_map() if k1 else None)

        if self.retry_count is not None:
            result['RetryCount'] = self.retry_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.exit_code_actions = []
        if m.get('ExitCodeActions') is not None:
            for k1 in m.get('ExitCodeActions'):
                temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpecRetryPolicyExitCodeActions()
                self.exit_code_actions.append(temp_model.from_map(k1))

        if m.get('RetryCount') is not None:
            self.retry_count = m.get('RetryCount')

        return self

class GetJobResponseBodyJobInfoTasksTaskSpecRetryPolicyExitCodeActions(DaraModel):
    def __init__(
        self,
        action: str = None,
        exit_code: int = None,
    ):
        # The next action of the task. Valid values:
        # 
        # - Retry: The job starts a new retry when a specific exit code is matched.
        # 
        # - Exit: The job exits when a specific exit code is matched.
        self.action = action
        # The task exit code, which is used together with Action to form a job retry rule. Valid values: 0 to 255.
        self.exit_code = exit_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        if self.exit_code is not None:
            result['ExitCode'] = self.exit_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        if m.get('ExitCode') is not None:
            self.exit_code = m.get('ExitCode')

        return self

class GetJobResponseBodyJobInfoTasksTaskSpecResource(DaraModel):
    def __init__(
        self,
        cores: float = None,
        disks: List[main_models.GetJobResponseBodyJobInfoTasksTaskSpecResourceDisks] = None,
        enable_ht: bool = None,
        host_name_prefix: str = None,
        instance_types: List[str] = None,
        memory: int = None,
    ):
        # The number of CPUs used to run the job.
        self.cores = cores
        # The cloud disk array.
        self.disks = disks
        # Specifies whether to enable hyper-threading in the runtime environment. Default value: true.
        self.enable_ht = enable_ht
        # The hostname prefix of the runtime environment. The following limits apply:
        # 
        # - Periods (.) and hyphens (-) cannot be used as the first or last character, and cannot be used consecutively.
        # - Windows environment: The length cannot exceed 10 characters. Periods (.) are not supported, and the name cannot contain only digits. It can contain uppercase and lowercase letters, digits, and hyphens (-).
        # - Linux environment: The length cannot exceed 32 characters. Multiple periods (.) are supported. The string between two periods is a segment, and each segment can contain uppercase and lowercase letters, digits, and hyphens (-).
        self.host_name_prefix = host_name_prefix
        # The instance types of the runtime environment. A maximum of five instance types are supported.
        self.instance_types = instance_types
        # The total amount of memory resources. Unit: GiB.
        self.memory = memory

    def validate(self):
        if self.disks:
            for v1 in self.disks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cores is not None:
            result['Cores'] = self.cores

        result['Disks'] = []
        if self.disks is not None:
            for k1 in self.disks:
                result['Disks'].append(k1.to_map() if k1 else None)

        if self.enable_ht is not None:
            result['EnableHT'] = self.enable_ht

        if self.host_name_prefix is not None:
            result['HostNamePrefix'] = self.host_name_prefix

        if self.instance_types is not None:
            result['InstanceTypes'] = self.instance_types

        if self.memory is not None:
            result['Memory'] = self.memory

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cores') is not None:
            self.cores = m.get('Cores')

        self.disks = []
        if m.get('Disks') is not None:
            for k1 in m.get('Disks'):
                temp_model = main_models.GetJobResponseBodyJobInfoTasksTaskSpecResourceDisks()
                self.disks.append(temp_model.from_map(k1))

        if m.get('EnableHT') is not None:
            self.enable_ht = m.get('EnableHT')

        if m.get('HostNamePrefix') is not None:
            self.host_name_prefix = m.get('HostNamePrefix')

        if m.get('InstanceTypes') is not None:
            self.instance_types = m.get('InstanceTypes')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        return self

class GetJobResponseBodyJobInfoTasksTaskSpecResourceDisks(DaraModel):
    def __init__(
        self,
        size: int = None,
        type: str = None,
    ):
        # The size of the cloud disk.
        self.size = size
        # The cloud disk type. Valid values:
        # 
        # - System: system cloud disk.
        # - Data: data cloud disk.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.size is not None:
            result['Size'] = self.size

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetJobResponseBodyJobInfoTasksExecutorStatus(DaraModel):
    def __init__(
        self,
        array_id: int = None,
        create_time: str = None,
        end_time: str = None,
        start_time: str = None,
        status: str = None,
        status_reason: str = None,
    ):
        # The sub-job ID.
        self.array_id = array_id
        # The time when the job was created. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.create_time = create_time
        # The time when the job ended. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.end_time = end_time
        # The time when the job started. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.start_time = start_time
        # The job status.
        self.status = status
        # The description of the status reason.
        self.status_reason = status_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.array_id is not None:
            result['ArrayId'] = self.array_id

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        if self.status_reason is not None:
            result['StatusReason'] = self.status_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArrayId') is not None:
            self.array_id = m.get('ArrayId')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StatusReason') is not None:
            self.status_reason = m.get('StatusReason')

        return self

class GetJobResponseBodyJobInfoTasksExecutorPolicy(DaraModel):
    def __init__(
        self,
        array_spec: main_models.GetJobResponseBodyJobInfoTasksExecutorPolicyArraySpec = None,
        max_count: int = None,
    ):
        # The array job details.
        self.array_spec = array_spec
        # The maximum number of nodes for job execution.
        self.max_count = max_count

    def validate(self):
        if self.array_spec:
            self.array_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.array_spec is not None:
            result['ArraySpec'] = self.array_spec.to_map()

        if self.max_count is not None:
            result['MaxCount'] = self.max_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArraySpec') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoTasksExecutorPolicyArraySpec()
            self.array_spec = temp_model.from_map(m.get('ArraySpec'))

        if m.get('MaxCount') is not None:
            self.max_count = m.get('MaxCount')

        return self

class GetJobResponseBodyJobInfoTasksExecutorPolicyArraySpec(DaraModel):
    def __init__(
        self,
        index_end: int = None,
        index_start: int = None,
        index_step: int = None,
    ):
        # The end value of the array job index. Valid values: 0 to 4999. The value must be greater than or equal to IndexStart.
        self.index_end = index_end
        # The start value of the array job index. Valid values: 0 to 4999.
        self.index_start = index_start
        # The step size of the array job index.
        # > For example, if IndexStart is 1, IndexEnd is 5, and IndexStep is 2, the array job contains three subtasks with indexes 1, 3, and 5.
        self.index_step = index_step

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.index_end is not None:
            result['IndexEnd'] = self.index_end

        if self.index_start is not None:
            result['IndexStart'] = self.index_start

        if self.index_step is not None:
            result['IndexStep'] = self.index_step

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IndexEnd') is not None:
            self.index_end = m.get('IndexEnd')

        if m.get('IndexStart') is not None:
            self.index_start = m.get('IndexStart')

        if m.get('IndexStep') is not None:
            self.index_step = m.get('IndexStep')

        return self

class GetJobResponseBodyJobInfoSecurityPolicy(DaraModel):
    def __init__(
        self,
        fire_wall_policy: main_models.GetJobResponseBodyJobInfoSecurityPolicyFireWallPolicy = None,
        security_group: main_models.GetJobResponseBodyJobInfoSecurityPolicySecurityGroup = None,
    ):
        # The firewall policy.
        self.fire_wall_policy = fire_wall_policy
        # The security group.
        self.security_group = security_group

    def validate(self):
        if self.fire_wall_policy:
            self.fire_wall_policy.validate()
        if self.security_group:
            self.security_group.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fire_wall_policy is not None:
            result['FireWallPolicy'] = self.fire_wall_policy.to_map()

        if self.security_group is not None:
            result['SecurityGroup'] = self.security_group.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FireWallPolicy') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoSecurityPolicyFireWallPolicy()
            self.fire_wall_policy = temp_model.from_map(m.get('FireWallPolicy'))

        if m.get('SecurityGroup') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoSecurityPolicySecurityGroup()
            self.security_group = temp_model.from_map(m.get('SecurityGroup'))

        return self

class GetJobResponseBodyJobInfoSecurityPolicySecurityGroup(DaraModel):
    def __init__(
        self,
        security_group_ids: List[str] = None,
    ):
        # The security group ID array.
        self.security_group_ids = security_group_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.security_group_ids is not None:
            result['SecurityGroupIds'] = self.security_group_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SecurityGroupIds') is not None:
            self.security_group_ids = m.get('SecurityGroupIds')

        return self

class GetJobResponseBodyJobInfoSecurityPolicyFireWallPolicy(DaraModel):
    def __init__(
        self,
        firewall_policy_ids: List[str] = None,
    ):
        # The firewall policy array.
        self.firewall_policy_ids = firewall_policy_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.firewall_policy_ids is not None:
            result['FirewallPolicyIds'] = self.firewall_policy_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FirewallPolicyIds') is not None:
            self.firewall_policy_ids = m.get('FirewallPolicyIds')

        return self

class GetJobResponseBodyJobInfoDeploymentPolicy(DaraModel):
    def __init__(
        self,
        allocation_spec: str = None,
        level: str = None,
        network: main_models.GetJobResponseBodyJobInfoDeploymentPolicyNetwork = None,
        pool: str = None,
        priority: int = None,
        tags: List[main_models.GetJobResponseBodyJobInfoDeploymentPolicyTags] = None,
    ):
        # The resource type. Currently, only Dedicated is supported. To use this value, you must apply to be added to the whitelist.
        self.allocation_spec = allocation_spec
        # The computing power level. Valid values:
        # - General: general-purpose.
        # - Performance: high-performance.
        # 
        # Default value: General.
        self.level = level
        # The network configuration information.
        self.network = network
        # The resource pool.
        self.pool = pool
        # The priority.
        self.priority = priority
        # The list of job tags.
        self.tags = tags

    def validate(self):
        if self.network:
            self.network.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allocation_spec is not None:
            result['AllocationSpec'] = self.allocation_spec

        if self.level is not None:
            result['Level'] = self.level

        if self.network is not None:
            result['Network'] = self.network.to_map()

        if self.pool is not None:
            result['Pool'] = self.pool

        if self.priority is not None:
            result['Priority'] = self.priority

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllocationSpec') is not None:
            self.allocation_spec = m.get('AllocationSpec')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Network') is not None:
            temp_model = main_models.GetJobResponseBodyJobInfoDeploymentPolicyNetwork()
            self.network = temp_model.from_map(m.get('Network'))

        if m.get('Pool') is not None:
            self.pool = m.get('Pool')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.GetJobResponseBodyJobInfoDeploymentPolicyTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class GetJobResponseBodyJobInfoDeploymentPolicyTags(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The job tag key.
        self.tag_key = tag_key
        # The job tag value.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['TagKey'] = self.tag_key

        if self.tag_value is not None:
            result['TagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagKey') is not None:
            self.tag_key = m.get('TagKey')

        if m.get('TagValue') is not None:
            self.tag_value = m.get('TagValue')

        return self

class GetJobResponseBodyJobInfoDeploymentPolicyNetwork(DaraModel):
    def __init__(
        self,
        enable_enimapping: bool = None,
        enable_external_ip_address: bool = None,
        vpc_connection_id: str = None,
        vswitch: List[str] = None,
    ):
        # Specifies whether to create the resource in the zone corresponding to the passed vSwitch parameter. Valid values:
        # 
        # - true: The resource is created in the zone corresponding to the passed vSwitch parameter.
        # 
        # - false: The resource is created in any zone with available resources.
        self.enable_enimapping = enable_enimapping
        # Specifies whether to create a public IP address.
        self.enable_external_ip_address = enable_external_ip_address
        # The VPC connection ID.
        self.vpc_connection_id = vpc_connection_id
        # The vSwitch array.
        self.vswitch = vswitch

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_enimapping is not None:
            result['EnableENIMapping'] = self.enable_enimapping

        if self.enable_external_ip_address is not None:
            result['EnableExternalIpAddress'] = self.enable_external_ip_address

        if self.vpc_connection_id is not None:
            result['VpcConnectionId'] = self.vpc_connection_id

        if self.vswitch is not None:
            result['Vswitch'] = self.vswitch

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableENIMapping') is not None:
            self.enable_enimapping = m.get('EnableENIMapping')

        if m.get('EnableExternalIpAddress') is not None:
            self.enable_external_ip_address = m.get('EnableExternalIpAddress')

        if m.get('VpcConnectionId') is not None:
            self.vpc_connection_id = m.get('VpcConnectionId')

        if m.get('Vswitch') is not None:
            self.vswitch = m.get('Vswitch')

        return self

class GetJobResponseBodyJobInfoDependencyPolicy(DaraModel):
    def __init__(
        self,
        job_dependency: List[main_models.GetJobResponseBodyJobInfoDependencyPolicyJobDependency] = None,
    ):
        # The job dependencies. A maximum of 10 dependencies are supported.
        self.job_dependency = job_dependency

    def validate(self):
        if self.job_dependency:
            for v1 in self.job_dependency:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['JobDependency'] = []
        if self.job_dependency is not None:
            for k1 in self.job_dependency:
                result['JobDependency'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.job_dependency = []
        if m.get('JobDependency') is not None:
            for k1 in m.get('JobDependency'):
                temp_model = main_models.GetJobResponseBodyJobInfoDependencyPolicyJobDependency()
                self.job_dependency.append(temp_model.from_map(k1))

        return self

class GetJobResponseBodyJobInfoDependencyPolicyJobDependency(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        type: str = None,
    ):
        # The job ID.
        self.job_id = job_id
        # The dependency type. Valid values:
        # - AfterSucceeded: All subtasks of the dependent job or array job run successfully (the exit code is 0).
        # - AfterFailed: Any subtask of the dependent job or array job fails (the exit code is not 0).
        # - AfterAny: The dependent job finishes running, regardless of success or failure.
        # - AfterCorresponding: The corresponding subtask of the dependent array job runs successfully (the exit code is 0).
        # Default value: AfterSucceeded.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

