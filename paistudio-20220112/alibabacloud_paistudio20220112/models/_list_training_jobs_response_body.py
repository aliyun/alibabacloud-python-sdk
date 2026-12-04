# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_paistudio20220112 import models as main_models
from darabonba.model import DaraModel

class ListTrainingJobsResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        total_count: int = None,
        training_jobs: List[main_models.ListTrainingJobsResponseBodyTrainingJobs] = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The total number of training jobs.
        self.total_count = total_count
        # The list of training job details.
        self.training_jobs = training_jobs

    def validate(self):
        if self.training_jobs:
            for v1 in self.training_jobs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        result['TrainingJobs'] = []
        if self.training_jobs is not None:
            for k1 in self.training_jobs:
                result['TrainingJobs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        self.training_jobs = []
        if m.get('TrainingJobs') is not None:
            for k1 in m.get('TrainingJobs'):
                temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobs()
                self.training_jobs.append(temp_model.from_map(k1))

        return self

class ListTrainingJobsResponseBodyTrainingJobs(DaraModel):
    def __init__(
        self,
        algorithm_name: str = None,
        algorithm_provider: str = None,
        algorithm_version: str = None,
        assign_node_spec: main_models.AssignNodeSpec = None,
        compute_resource: main_models.ListTrainingJobsResponseBodyTrainingJobsComputeResource = None,
        credential_config: main_models.CredentialConfig = None,
        dlc_job_id: str = None,
        environments: Dict[str, str] = None,
        experiment_config: main_models.ListTrainingJobsResponseBodyTrainingJobsExperimentConfig = None,
        gmt_create_time: str = None,
        gmt_modified_time: str = None,
        hyper_parameters: List[main_models.ListTrainingJobsResponseBodyTrainingJobsHyperParameters] = None,
        input_channels: List[main_models.ListTrainingJobsResponseBodyTrainingJobsInputChannels] = None,
        is_temp_algo: bool = None,
        labels: List[main_models.ListTrainingJobsResponseBodyTrainingJobsLabels] = None,
        output_channels: List[main_models.ListTrainingJobsResponseBodyTrainingJobsOutputChannels] = None,
        python_requirements: List[str] = None,
        reason_code: str = None,
        reason_message: str = None,
        role_arn: str = None,
        scheduler: main_models.ListTrainingJobsResponseBodyTrainingJobsScheduler = None,
        status: str = None,
        status_transitions: List[main_models.ListTrainingJobsResponseBodyTrainingJobsStatusTransitions] = None,
        training_job_description: str = None,
        training_job_id: str = None,
        training_job_name: str = None,
        user_id: str = None,
        user_vpc: main_models.ListTrainingJobsResponseBodyTrainingJobsUserVpc = None,
        workspace_id: str = None,
    ):
        # The name of the algorithm.
        self.algorithm_name = algorithm_name
        # The provider of the algorithm.
        self.algorithm_provider = algorithm_provider
        # The algorithm version.
        self.algorithm_version = algorithm_version
        # The specified node configuration.
        self.assign_node_spec = assign_node_spec
        # The compute resource configuration.
        self.compute_resource = compute_resource
        # The credential configuration.
        self.credential_config = credential_config
        # The DLC job ID.
        self.dlc_job_id = dlc_job_id
        # The list of environment variables.
        self.environments = environments
        # The experiment configuration associated with the training job.
        self.experiment_config = experiment_config
        # The time when the training job was created, in ISO 8601 format and UTC.
        self.gmt_create_time = gmt_create_time
        # The time when the training job status was updated, in ISO 8601 format and UTC.
        self.gmt_modified_time = gmt_modified_time
        # The hyperparameter settings for training.
        self.hyper_parameters = hyper_parameters
        # The input data configuration for training.
        self.input_channels = input_channels
        # Indicates whether a temporary algorithm is used.
        self.is_temp_algo = is_temp_algo
        # The labels of the training job.
        self.labels = labels
        # The output data configuration for training.
        self.output_channels = output_channels
        # The Python package configuration for the training job.
        self.python_requirements = python_requirements
        # The status code of the training job.
        self.reason_code = reason_code
        # The error message for the training job.
        self.reason_message = reason_message
        # The ARN of the role used for authorization.
        self.role_arn = role_arn
        # The scheduling configuration for the training job.
        self.scheduler = scheduler
        # The job status.
        self.status = status
        # The list of status transitions for the training job.
        self.status_transitions = status_transitions
        # The description of the training job.
        self.training_job_description = training_job_description
        # The ID of the training job.
        self.training_job_id = training_job_id
        # The name of the training job.
        self.training_job_name = training_job_name
        # The user ID.
        self.user_id = user_id
        # The user VPC configuration.
        self.user_vpc = user_vpc
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        if self.assign_node_spec:
            self.assign_node_spec.validate()
        if self.compute_resource:
            self.compute_resource.validate()
        if self.credential_config:
            self.credential_config.validate()
        if self.experiment_config:
            self.experiment_config.validate()
        if self.hyper_parameters:
            for v1 in self.hyper_parameters:
                 if v1:
                    v1.validate()
        if self.input_channels:
            for v1 in self.input_channels:
                 if v1:
                    v1.validate()
        if self.labels:
            for v1 in self.labels:
                 if v1:
                    v1.validate()
        if self.output_channels:
            for v1 in self.output_channels:
                 if v1:
                    v1.validate()
        if self.scheduler:
            self.scheduler.validate()
        if self.status_transitions:
            for v1 in self.status_transitions:
                 if v1:
                    v1.validate()
        if self.user_vpc:
            self.user_vpc.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm_name is not None:
            result['AlgorithmName'] = self.algorithm_name

        if self.algorithm_provider is not None:
            result['AlgorithmProvider'] = self.algorithm_provider

        if self.algorithm_version is not None:
            result['AlgorithmVersion'] = self.algorithm_version

        if self.assign_node_spec is not None:
            result['AssignNodeSpec'] = self.assign_node_spec.to_map()

        if self.compute_resource is not None:
            result['ComputeResource'] = self.compute_resource.to_map()

        if self.credential_config is not None:
            result['CredentialConfig'] = self.credential_config.to_map()

        if self.dlc_job_id is not None:
            result['DlcJobId'] = self.dlc_job_id

        if self.environments is not None:
            result['Environments'] = self.environments

        if self.experiment_config is not None:
            result['ExperimentConfig'] = self.experiment_config.to_map()

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        if self.gmt_modified_time is not None:
            result['GmtModifiedTime'] = self.gmt_modified_time

        result['HyperParameters'] = []
        if self.hyper_parameters is not None:
            for k1 in self.hyper_parameters:
                result['HyperParameters'].append(k1.to_map() if k1 else None)

        result['InputChannels'] = []
        if self.input_channels is not None:
            for k1 in self.input_channels:
                result['InputChannels'].append(k1.to_map() if k1 else None)

        if self.is_temp_algo is not None:
            result['IsTempAlgo'] = self.is_temp_algo

        result['Labels'] = []
        if self.labels is not None:
            for k1 in self.labels:
                result['Labels'].append(k1.to_map() if k1 else None)

        result['OutputChannels'] = []
        if self.output_channels is not None:
            for k1 in self.output_channels:
                result['OutputChannels'].append(k1.to_map() if k1 else None)

        if self.python_requirements is not None:
            result['PythonRequirements'] = self.python_requirements

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.reason_message is not None:
            result['ReasonMessage'] = self.reason_message

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler.to_map()

        if self.status is not None:
            result['Status'] = self.status

        result['StatusTransitions'] = []
        if self.status_transitions is not None:
            for k1 in self.status_transitions:
                result['StatusTransitions'].append(k1.to_map() if k1 else None)

        if self.training_job_description is not None:
            result['TrainingJobDescription'] = self.training_job_description

        if self.training_job_id is not None:
            result['TrainingJobId'] = self.training_job_id

        if self.training_job_name is not None:
            result['TrainingJobName'] = self.training_job_name

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.user_vpc is not None:
            result['UserVpc'] = self.user_vpc.to_map()

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlgorithmName') is not None:
            self.algorithm_name = m.get('AlgorithmName')

        if m.get('AlgorithmProvider') is not None:
            self.algorithm_provider = m.get('AlgorithmProvider')

        if m.get('AlgorithmVersion') is not None:
            self.algorithm_version = m.get('AlgorithmVersion')

        if m.get('AssignNodeSpec') is not None:
            temp_model = main_models.AssignNodeSpec()
            self.assign_node_spec = temp_model.from_map(m.get('AssignNodeSpec'))

        if m.get('ComputeResource') is not None:
            temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsComputeResource()
            self.compute_resource = temp_model.from_map(m.get('ComputeResource'))

        if m.get('CredentialConfig') is not None:
            temp_model = main_models.CredentialConfig()
            self.credential_config = temp_model.from_map(m.get('CredentialConfig'))

        if m.get('DlcJobId') is not None:
            self.dlc_job_id = m.get('DlcJobId')

        if m.get('Environments') is not None:
            self.environments = m.get('Environments')

        if m.get('ExperimentConfig') is not None:
            temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsExperimentConfig()
            self.experiment_config = temp_model.from_map(m.get('ExperimentConfig'))

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        if m.get('GmtModifiedTime') is not None:
            self.gmt_modified_time = m.get('GmtModifiedTime')

        self.hyper_parameters = []
        if m.get('HyperParameters') is not None:
            for k1 in m.get('HyperParameters'):
                temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsHyperParameters()
                self.hyper_parameters.append(temp_model.from_map(k1))

        self.input_channels = []
        if m.get('InputChannels') is not None:
            for k1 in m.get('InputChannels'):
                temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsInputChannels()
                self.input_channels.append(temp_model.from_map(k1))

        if m.get('IsTempAlgo') is not None:
            self.is_temp_algo = m.get('IsTempAlgo')

        self.labels = []
        if m.get('Labels') is not None:
            for k1 in m.get('Labels'):
                temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsLabels()
                self.labels.append(temp_model.from_map(k1))

        self.output_channels = []
        if m.get('OutputChannels') is not None:
            for k1 in m.get('OutputChannels'):
                temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsOutputChannels()
                self.output_channels.append(temp_model.from_map(k1))

        if m.get('PythonRequirements') is not None:
            self.python_requirements = m.get('PythonRequirements')

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('ReasonMessage') is not None:
            self.reason_message = m.get('ReasonMessage')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        if m.get('Scheduler') is not None:
            temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsScheduler()
            self.scheduler = temp_model.from_map(m.get('Scheduler'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.status_transitions = []
        if m.get('StatusTransitions') is not None:
            for k1 in m.get('StatusTransitions'):
                temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsStatusTransitions()
                self.status_transitions.append(temp_model.from_map(k1))

        if m.get('TrainingJobDescription') is not None:
            self.training_job_description = m.get('TrainingJobDescription')

        if m.get('TrainingJobId') is not None:
            self.training_job_id = m.get('TrainingJobId')

        if m.get('TrainingJobName') is not None:
            self.training_job_name = m.get('TrainingJobName')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('UserVpc') is not None:
            temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsUserVpc()
            self.user_vpc = temp_model.from_map(m.get('UserVpc'))

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class ListTrainingJobsResponseBodyTrainingJobsUserVpc(DaraModel):
    def __init__(
        self,
        default_route: str = None,
        extended_cidrs: List[str] = None,
        security_group_id: str = None,
        switch_id: str = None,
        vpc_id: str = None,
    ):
        # The default route.
        self.default_route = default_route
        # The extended CIDR block configuration.
        self.extended_cidrs = extended_cidrs
        # The security group ID.
        self.security_group_id = security_group_id
        # The vSwitch ID.
        self.switch_id = switch_id
        # The VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_route is not None:
            result['DefaultRoute'] = self.default_route

        if self.extended_cidrs is not None:
            result['ExtendedCIDRs'] = self.extended_cidrs

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.switch_id is not None:
            result['SwitchId'] = self.switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultRoute') is not None:
            self.default_route = m.get('DefaultRoute')

        if m.get('ExtendedCIDRs') is not None:
            self.extended_cidrs = m.get('ExtendedCIDRs')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('SwitchId') is not None:
            self.switch_id = m.get('SwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class ListTrainingJobsResponseBodyTrainingJobsStatusTransitions(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        reason_code: str = None,
        reason_message: str = None,
        start_time: str = None,
        status: str = None,
    ):
        # The end time of the status, in ISO 8601 format and UTC.
        self.end_time = end_time
        # The status code.
        self.reason_code = reason_code
        # The status update message.
        self.reason_message = reason_message
        # The start time of the status, in ISO 8601 format and UTC.
        self.start_time = start_time
        # The status of the training job.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.reason_message is not None:
            result['ReasonMessage'] = self.reason_message

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('ReasonMessage') is not None:
            self.reason_message = m.get('ReasonMessage')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class ListTrainingJobsResponseBodyTrainingJobsScheduler(DaraModel):
    def __init__(
        self,
        max_running_time_in_seconds: int = None,
    ):
        # The maximum training duration, in seconds. A value of 0 indicates that the maximum duration is not limited.
        self.max_running_time_in_seconds = max_running_time_in_seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_running_time_in_seconds is not None:
            result['MaxRunningTimeInSeconds'] = self.max_running_time_in_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxRunningTimeInSeconds') is not None:
            self.max_running_time_in_seconds = m.get('MaxRunningTimeInSeconds')

        return self

class ListTrainingJobsResponseBodyTrainingJobsOutputChannels(DaraModel):
    def __init__(
        self,
        dataset_id: str = None,
        name: str = None,
        output_uri: str = None,
        role_arn: str = None,
        version_name: str = None,
    ):
        # The dataset ID.
        self.dataset_id = dataset_id
        # The output data name.
        self.name = name
        # The URI of the output data.
        self.output_uri = output_uri
        # The ARN of the RAM role.
        self.role_arn = role_arn
        # The data version name.
        self.version_name = version_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset_id is not None:
            result['DatasetId'] = self.dataset_id

        if self.name is not None:
            result['Name'] = self.name

        if self.output_uri is not None:
            result['OutputUri'] = self.output_uri

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

        if self.version_name is not None:
            result['VersionName'] = self.version_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatasetId') is not None:
            self.dataset_id = m.get('DatasetId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OutputUri') is not None:
            self.output_uri = m.get('OutputUri')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        if m.get('VersionName') is not None:
            self.version_name = m.get('VersionName')

        return self

class ListTrainingJobsResponseBodyTrainingJobsLabels(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The label key.
        self.key = key
        # The label value.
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

class ListTrainingJobsResponseBodyTrainingJobsInputChannels(DaraModel):
    def __init__(
        self,
        dataset_id: str = None,
        input_uri: str = None,
        name: str = None,
        role_arn: str = None,
        version_name: str = None,
    ):
        # The dataset ID.
        self.dataset_id = dataset_id
        # The URI of the input data.
        self.input_uri = input_uri
        # The input data name.
        self.name = name
        # The ARN of the RAM role.
        self.role_arn = role_arn
        # The data version name.
        self.version_name = version_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset_id is not None:
            result['DatasetId'] = self.dataset_id

        if self.input_uri is not None:
            result['InputUri'] = self.input_uri

        if self.name is not None:
            result['Name'] = self.name

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

        if self.version_name is not None:
            result['VersionName'] = self.version_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatasetId') is not None:
            self.dataset_id = m.get('DatasetId')

        if m.get('InputUri') is not None:
            self.input_uri = m.get('InputUri')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        if m.get('VersionName') is not None:
            self.version_name = m.get('VersionName')

        return self

class ListTrainingJobsResponseBodyTrainingJobsHyperParameters(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: str = None,
    ):
        # The parameter name.
        self.name = name
        # The parameter value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class ListTrainingJobsResponseBodyTrainingJobsExperimentConfig(DaraModel):
    def __init__(
        self,
        experiment_id: str = None,
        experiment_name: str = None,
    ):
        # The ID of the experiment associated with the training job.
        self.experiment_id = experiment_id
        # The name of the experiment associated with the training job.
        self.experiment_name = experiment_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.experiment_id is not None:
            result['ExperimentId'] = self.experiment_id

        if self.experiment_name is not None:
            result['ExperimentName'] = self.experiment_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExperimentId') is not None:
            self.experiment_id = m.get('ExperimentId')

        if m.get('ExperimentName') is not None:
            self.experiment_name = m.get('ExperimentName')

        return self

class ListTrainingJobsResponseBodyTrainingJobsComputeResource(DaraModel):
    def __init__(
        self,
        ecs_count: int = None,
        ecs_spec: str = None,
        instance_count: int = None,
        instance_spec: main_models.ListTrainingJobsResponseBodyTrainingJobsComputeResourceInstanceSpec = None,
        resource_id: str = None,
        resource_name: str = None,
    ):
        # The number of ECS instances.
        self.ecs_count = ecs_count
        # The ECS instance type.
        self.ecs_spec = ecs_spec
        # The number of instances in the resource quota.
        self.instance_count = instance_count
        # The instance configuration for the resource quota.
        self.instance_spec = instance_spec
        # The resource quota ID.
        self.resource_id = resource_id
        # The resource quota name.
        self.resource_name = resource_name

    def validate(self):
        if self.instance_spec:
            self.instance_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ecs_count is not None:
            result['EcsCount'] = self.ecs_count

        if self.ecs_spec is not None:
            result['EcsSpec'] = self.ecs_spec

        if self.instance_count is not None:
            result['InstanceCount'] = self.instance_count

        if self.instance_spec is not None:
            result['InstanceSpec'] = self.instance_spec.to_map()

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_name is not None:
            result['ResourceName'] = self.resource_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EcsCount') is not None:
            self.ecs_count = m.get('EcsCount')

        if m.get('EcsSpec') is not None:
            self.ecs_spec = m.get('EcsSpec')

        if m.get('InstanceCount') is not None:
            self.instance_count = m.get('InstanceCount')

        if m.get('InstanceSpec') is not None:
            temp_model = main_models.ListTrainingJobsResponseBodyTrainingJobsComputeResourceInstanceSpec()
            self.instance_spec = temp_model.from_map(m.get('InstanceSpec'))

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceName') is not None:
            self.resource_name = m.get('ResourceName')

        return self

class ListTrainingJobsResponseBodyTrainingJobsComputeResourceInstanceSpec(DaraModel):
    def __init__(
        self,
        cpu: str = None,
        gpu: str = None,
        gputype: str = None,
        memory: str = None,
        shared_memory: str = None,
    ):
        # The number of CPU cores for the instance.
        self.cpu = cpu
        # The number of GPUs for the instance.
        self.gpu = gpu
        # The GPU type of the instance.
        self.gputype = gputype
        # The memory size of the instance, in GiB.
        self.memory = memory
        # The shared memory size of the instance, in GiB.
        self.shared_memory = shared_memory

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu is not None:
            result['CPU'] = self.cpu

        if self.gpu is not None:
            result['GPU'] = self.gpu

        if self.gputype is not None:
            result['GPUType'] = self.gputype

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.shared_memory is not None:
            result['SharedMemory'] = self.shared_memory

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CPU') is not None:
            self.cpu = m.get('CPU')

        if m.get('GPU') is not None:
            self.gpu = m.get('GPU')

        if m.get('GPUType') is not None:
            self.gputype = m.get('GPUType')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('SharedMemory') is not None:
            self.shared_memory = m.get('SharedMemory')

        return self

