# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class JobSettings(DaraModel):
    def __init__(
        self,
        advanced_settings: Dict[str, Any] = None,
        allocate_all_rdmadevices: bool = None,
        allow_unschedulable_nodes: bool = None,
        business_user_id: str = None,
        caller: str = None,
        cross_account_vpcs: List[main_models.UserVpc] = None,
        data_juicer_config: main_models.DataJuicerConfig = None,
        disable_ecs_stock_check: bool = None,
        driver: str = None,
        elastic_spot_job_max_restart_times: int = None,
        enable_cpuaffinity: bool = None,
        enable_dswdev: bool = None,
        enable_error_monitoring_in_aimaster: bool = None,
        enable_intra_job_ssh: bool = None,
        enable_oss_append: bool = None,
        enable_rdma: bool = None,
        enable_sanity_check: bool = None,
        enable_tide_resource: bool = None,
        error_monitoring_args: str = None,
        job_reserved_minutes: int = None,
        job_reserved_policy: str = None,
        model_config: main_models.ModelConfig = None,
        oversold_type: str = None,
        perf_tracker: main_models.JobSettingsPerfTracker = None,
        pipeline_id: str = None,
        sanity_check_args: str = None,
        shell: str = None,
        tags: Dict[str, str] = None,
        termination_grace_period_seconds: int = None,
    ):
        # The additional advanced parameter settings.
        self.advanced_settings = advanced_settings
        # Specifies whether to mount all RDMA network interface controllers (NICs).
        self.allocate_all_rdmadevices = allocate_all_rdmadevices
        # Specifies whether to allow the job to be scheduled to nodes that are marked as unschedulable or included in the workspace blacklist. When enabled, node status checks are skipped and the corresponding bypass configurations are applied.
        self.allow_unschedulable_nodes = allow_unschedulable_nodes
        # The ID of the business user associated with the job.
        self.business_user_id = business_user_id
        # The caller.
        self.caller = caller
        # The cross-account VPC configuration. Currently, only one VPC is allowed.
        self.cross_account_vpcs = cross_account_vpcs
        # The DataJuicer job configuration.
        self.data_juicer_config = data_juicer_config
        # Specifies whether to skip the ECS inventory check. Valid values:
        # - true
        # - false
        self.disable_ecs_stock_check = disable_ecs_stock_check
        # The NVIDIA driver configuration.
        self.driver = driver
        # The maximum number of restarts for an elastic spot job.
        self.elastic_spot_job_max_restart_times = elastic_spot_job_max_restart_times
        # The CPU affinity settings. This setting takes effect only when general-purpose computing subscription resources are used.
        self.enable_cpuaffinity = enable_cpuaffinity
        # Specifies whether to enable the DSW development mode for the job. When enabled, a sidecar container is injected into the pod.
        self.enable_dswdev = enable_dswdev
        # Specifies whether to enable fault tolerance monitoring for the job. Valid values:
        # - true
        # - false
        self.enable_error_monitoring_in_aimaster = enable_error_monitoring_in_aimaster
        # Specifies whether to allow job nodes to communicate with each other over SSH. The image must have SSHD built in. This parameter takes effect only for PyTorch jobs that use self-managed computing resources. Valid values:
        # - true
        # - false
        self.enable_intra_job_ssh = enable_intra_job_ssh
        # Specifies whether to allow OSS append writes. Valid values:
        # - true
        # - false
        self.enable_oss_append = enable_oss_append
        # Specifies whether to allow the job to use RDMA. Valid values:
        # - true
        # - false
        self.enable_rdma = enable_rdma
        # Specifies whether to enable the computing power health check for the job. Valid values:
        # - true
        # - false
        self.enable_sanity_check = enable_sanity_check
        # Specifies whether to allow the job to use tide resources. Valid values:
        # - true
        # - false
        self.enable_tide_resource = enable_tide_resource
        # The configuration parameters for fault tolerance monitoring after it is enabled, such as specifying whether to enable log hang-based detection.
        self.error_monitoring_args = error_monitoring_args
        # The retention duration after the job is completed, in minutes.
        self.job_reserved_minutes = job_reserved_minutes
        # The retention policy after the job is completed.
        self.job_reserved_policy = job_reserved_policy
        # The output model configuration. This parameter takes effect only in joint training scenarios.
        self.model_config = model_config
        # The oversold resource usage mode for the job (not accepted, accepted, or only accepted).
        self.oversold_type = oversold_type
        # The performance collection configuration for training jobs, which is used to control whether to enable PerfTracker and configure the collection step range and other collection parameters. Only PyTorchJob-type jobs are supported.
        self.perf_tracker = perf_tracker
        # The pipeline ID.
        self.pipeline_id = pipeline_id
        # The configuration parameters for the computing power health check.
        self.sanity_check_args = sanity_check_args
        # The shell used to execute job commands, which can be /bin/sh or /bin/bash.
        self.shell = shell
        # The custom tags.
        self.tags = tags
        # The grace period to wait for the pod to exit when the job is terminated, in seconds.
        self.termination_grace_period_seconds = termination_grace_period_seconds

    def validate(self):
        if self.cross_account_vpcs:
            for v1 in self.cross_account_vpcs:
                 if v1:
                    v1.validate()
        if self.data_juicer_config:
            self.data_juicer_config.validate()
        if self.model_config:
            self.model_config.validate()
        if self.perf_tracker:
            self.perf_tracker.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.advanced_settings is not None:
            result['AdvancedSettings'] = self.advanced_settings

        if self.allocate_all_rdmadevices is not None:
            result['AllocateAllRDMADevices'] = self.allocate_all_rdmadevices

        if self.allow_unschedulable_nodes is not None:
            result['AllowUnschedulableNodes'] = self.allow_unschedulable_nodes

        if self.business_user_id is not None:
            result['BusinessUserId'] = self.business_user_id

        if self.caller is not None:
            result['Caller'] = self.caller

        result['CrossAccountVpcs'] = []
        if self.cross_account_vpcs is not None:
            for k1 in self.cross_account_vpcs:
                result['CrossAccountVpcs'].append(k1.to_map() if k1 else None)

        if self.data_juicer_config is not None:
            result['DataJuicerConfig'] = self.data_juicer_config.to_map()

        if self.disable_ecs_stock_check is not None:
            result['DisableEcsStockCheck'] = self.disable_ecs_stock_check

        if self.driver is not None:
            result['Driver'] = self.driver

        if self.elastic_spot_job_max_restart_times is not None:
            result['ElasticSpotJobMaxRestartTimes'] = self.elastic_spot_job_max_restart_times

        if self.enable_cpuaffinity is not None:
            result['EnableCPUAffinity'] = self.enable_cpuaffinity

        if self.enable_dswdev is not None:
            result['EnableDSWDev'] = self.enable_dswdev

        if self.enable_error_monitoring_in_aimaster is not None:
            result['EnableErrorMonitoringInAIMaster'] = self.enable_error_monitoring_in_aimaster

        if self.enable_intra_job_ssh is not None:
            result['EnableIntraJobSSH'] = self.enable_intra_job_ssh

        if self.enable_oss_append is not None:
            result['EnableOssAppend'] = self.enable_oss_append

        if self.enable_rdma is not None:
            result['EnableRDMA'] = self.enable_rdma

        if self.enable_sanity_check is not None:
            result['EnableSanityCheck'] = self.enable_sanity_check

        if self.enable_tide_resource is not None:
            result['EnableTideResource'] = self.enable_tide_resource

        if self.error_monitoring_args is not None:
            result['ErrorMonitoringArgs'] = self.error_monitoring_args

        if self.job_reserved_minutes is not None:
            result['JobReservedMinutes'] = self.job_reserved_minutes

        if self.job_reserved_policy is not None:
            result['JobReservedPolicy'] = self.job_reserved_policy

        if self.model_config is not None:
            result['ModelConfig'] = self.model_config.to_map()

        if self.oversold_type is not None:
            result['OversoldType'] = self.oversold_type

        if self.perf_tracker is not None:
            result['PerfTracker'] = self.perf_tracker.to_map()

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.sanity_check_args is not None:
            result['SanityCheckArgs'] = self.sanity_check_args

        if self.shell is not None:
            result['Shell'] = self.shell

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.termination_grace_period_seconds is not None:
            result['TerminationGracePeriodSeconds'] = self.termination_grace_period_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdvancedSettings') is not None:
            self.advanced_settings = m.get('AdvancedSettings')

        if m.get('AllocateAllRDMADevices') is not None:
            self.allocate_all_rdmadevices = m.get('AllocateAllRDMADevices')

        if m.get('AllowUnschedulableNodes') is not None:
            self.allow_unschedulable_nodes = m.get('AllowUnschedulableNodes')

        if m.get('BusinessUserId') is not None:
            self.business_user_id = m.get('BusinessUserId')

        if m.get('Caller') is not None:
            self.caller = m.get('Caller')

        self.cross_account_vpcs = []
        if m.get('CrossAccountVpcs') is not None:
            for k1 in m.get('CrossAccountVpcs'):
                temp_model = main_models.UserVpc()
                self.cross_account_vpcs.append(temp_model.from_map(k1))

        if m.get('DataJuicerConfig') is not None:
            temp_model = main_models.DataJuicerConfig()
            self.data_juicer_config = temp_model.from_map(m.get('DataJuicerConfig'))

        if m.get('DisableEcsStockCheck') is not None:
            self.disable_ecs_stock_check = m.get('DisableEcsStockCheck')

        if m.get('Driver') is not None:
            self.driver = m.get('Driver')

        if m.get('ElasticSpotJobMaxRestartTimes') is not None:
            self.elastic_spot_job_max_restart_times = m.get('ElasticSpotJobMaxRestartTimes')

        if m.get('EnableCPUAffinity') is not None:
            self.enable_cpuaffinity = m.get('EnableCPUAffinity')

        if m.get('EnableDSWDev') is not None:
            self.enable_dswdev = m.get('EnableDSWDev')

        if m.get('EnableErrorMonitoringInAIMaster') is not None:
            self.enable_error_monitoring_in_aimaster = m.get('EnableErrorMonitoringInAIMaster')

        if m.get('EnableIntraJobSSH') is not None:
            self.enable_intra_job_ssh = m.get('EnableIntraJobSSH')

        if m.get('EnableOssAppend') is not None:
            self.enable_oss_append = m.get('EnableOssAppend')

        if m.get('EnableRDMA') is not None:
            self.enable_rdma = m.get('EnableRDMA')

        if m.get('EnableSanityCheck') is not None:
            self.enable_sanity_check = m.get('EnableSanityCheck')

        if m.get('EnableTideResource') is not None:
            self.enable_tide_resource = m.get('EnableTideResource')

        if m.get('ErrorMonitoringArgs') is not None:
            self.error_monitoring_args = m.get('ErrorMonitoringArgs')

        if m.get('JobReservedMinutes') is not None:
            self.job_reserved_minutes = m.get('JobReservedMinutes')

        if m.get('JobReservedPolicy') is not None:
            self.job_reserved_policy = m.get('JobReservedPolicy')

        if m.get('ModelConfig') is not None:
            temp_model = main_models.ModelConfig()
            self.model_config = temp_model.from_map(m.get('ModelConfig'))

        if m.get('OversoldType') is not None:
            self.oversold_type = m.get('OversoldType')

        if m.get('PerfTracker') is not None:
            temp_model = main_models.JobSettingsPerfTracker()
            self.perf_tracker = temp_model.from_map(m.get('PerfTracker'))

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('SanityCheckArgs') is not None:
            self.sanity_check_args = m.get('SanityCheckArgs')

        if m.get('Shell') is not None:
            self.shell = m.get('Shell')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('TerminationGracePeriodSeconds') is not None:
            self.termination_grace_period_seconds = m.get('TerminationGracePeriodSeconds')

        return self

class JobSettingsPerfTracker(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        end_step: int = None,
        params: str = None,
        start_step: int = None,
    ):
        # Specifies whether to enable PerfTracker performance collection. A value of true indicates that the collection is enabled, and a value of false indicates that the collection is disabled. Default value: false. If the collection is enabled but no collection policy is configured, you can manually trigger the collection during job execution.
        self.enabled = enabled
        # The training step at which performance collection ends, excluding this step. The value must be greater than the actual start step of the collection. This parameter is not required in continuous collection mode.
        self.end_step = end_step
        # The additional startup parameters for PerfTracker. Separate multiple parameters with spaces. You can use this parameter to specify the rank for collection, continuous collection mode, and more. You cannot use this parameter to repeatedly specify the start and end steps for collection.
        self.params = params
        # The training step at which performance collection starts, including this step. The value must be an integer greater than or equal to 1. If this parameter is set to 1, the collection actually starts from step 2.
        self.start_step = start_step

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.end_step is not None:
            result['EndStep'] = self.end_step

        if self.params is not None:
            result['Params'] = self.params

        if self.start_step is not None:
            result['StartStep'] = self.start_step

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('EndStep') is not None:
            self.end_step = m.get('EndStep')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('StartStep') is not None:
            self.start_step = m.get('StartStep')

        return self

