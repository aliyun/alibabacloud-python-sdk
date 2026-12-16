# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class JobSpec(DaraModel):
    def __init__(
        self,
        assign_node_spec: main_models.AssignNodeSpec = None,
        auto_scaling_spec: main_models.AutoScalingSpec = None,
        consider_in_success_policy: bool = None,
        driver: str = None,
        ecs_spec: str = None,
        elastic_spot_specs: List[main_models.ElasticSpotSpec] = None,
        extra_pod_spec: main_models.ExtraPodSpec = None,
        hyper_node_scheduling_config: main_models.HyperNodeSchedulingConfig = None,
        image: str = None,
        image_config: main_models.ImageConfig = None,
        is_cheif: bool = None,
        is_chief: bool = None,
        local_mount_specs: List[main_models.LocalMountSpec] = None,
        oversold_type: str = None,
        pod_count: int = None,
        quota_id: str = None,
        resource_config: main_models.ResourceConfig = None,
        restart_policy: str = None,
        restart_scope: str = None,
        service_spec: main_models.ServiceSpec = None,
        spot_spec: main_models.SpotSpec = None,
        startup_dependencies: List[main_models.StartupDependency] = None,
        system_disk: main_models.SystemDisk = None,
        type: str = None,
        use_spot_instance: bool = None,
        user_command: str = None,
    ):
        # The designated node scheduling configuration.
        self.assign_node_spec = assign_node_spec
        # The automatic scaling configuration.
        self.auto_scaling_spec = auto_scaling_spec
        # Specifies whether to consider this role when determining job success. This parameter takes effect only when the success policy is set to Partial.
        self.consider_in_success_policy = consider_in_success_policy
        # The GPU driver version used by the job.
        self.driver = driver
        # The hardware specifications of the worker. For a detailed list of specifications, refer to [PAI-DLC billing](https://help.aliyun.com/document_detail/171758.html).>Notice: Prices vary by specification.
        self.ecs_spec = ecs_spec
        # The list of candidate instance specifications for elastic spot bidding for this role.
        self.elastic_spot_specs = elastic_spot_specs
        # The additional pod configuration.
        self.extra_pod_spec = extra_pod_spec
        # The hypernode scheduling configuration for this role.
        self.hyper_node_scheduling_config = hyper_node_scheduling_config
        # The runtime image URL for this type of worker. You can call [ListImages](https://help.aliyun.com/document_detail/449118.html) to obtain images provided by the PAI platform. You can also specify a third-party public image.
        self.image = image
        # The private image configuration.
        self.image_config = image_config
        # **[Deprecated]** This field is deprecated due to a spelling error.
        self.is_cheif = is_cheif
        # Specifies whether this role is the Chief role. Only one Chief role is allowed.
        self.is_chief = is_chief
        # The list of local mount configurations.
        self.local_mount_specs = local_mount_specs
        # The usage type of idle resources.
        self.oversold_type = oversold_type
        # The number of replicas.
        self.pod_count = pod_count
        # The ID of the resource quota used by the job.
        self.quota_id = quota_id
        # The resource configuration.
        self.resource_config = resource_config
        # The restart policy. Valid values: Always, Never, OnFailure, and ExitCode.
        self.restart_policy = restart_policy
        # Applies only to asynchronous CustomJobs. Valid values:
        # - Pod: Rebuilds only the failed pod.
        # - Role: Rebuilds all pods of the failed role.
        # - Job: Rebuilds the entire job.
        # If you do not specify this parameter, the job-level recovery behavior is used.
        self.restart_scope = restart_scope
        # The service configuration.
        self.service_spec = service_spec
        # The spot instance configuration.
        self.spot_spec = spot_spec
        # The dependencies required before this role starts.
        self.startup_dependencies = startup_dependencies
        # The system cloud disk configuration for the job replicas.
        self.system_disk = system_disk
        # The type. The type is closely related to the job type. Different job types support different worker types.
        # 
        # - **TFJob**: Supports Chief, PS, Worker, Evaluator, and GraphLearn.
        # 
        # - **PyTorchJob**: Supports Worker and Master.
        # 
        # - **XGBoostJob**: Supports Worker and Master.
        # - **OneFlowJob**: Supports Worker and Master.
        # - **ElasticBatch**: Supports Worker and Master.
        # - **RayJob**: Supports Head, Worker, and Worker[-xxx].
        # 
        # The Master role in PyTorchJob, XGBoostJob, OneFlowJob, and ElasticBatch is optional. If it is not specified, the system automatically assigns the first Worker node as the Master.
        self.type = type
        # Specifies whether to use spot instances.
        self.use_spot_instance = use_spot_instance
        # The role-level startup command.
        self.user_command = user_command

    def validate(self):
        if self.assign_node_spec:
            self.assign_node_spec.validate()
        if self.auto_scaling_spec:
            self.auto_scaling_spec.validate()
        if self.elastic_spot_specs:
            for v1 in self.elastic_spot_specs:
                 if v1:
                    v1.validate()
        if self.extra_pod_spec:
            self.extra_pod_spec.validate()
        if self.hyper_node_scheduling_config:
            self.hyper_node_scheduling_config.validate()
        if self.image_config:
            self.image_config.validate()
        if self.local_mount_specs:
            for v1 in self.local_mount_specs:
                 if v1:
                    v1.validate()
        if self.resource_config:
            self.resource_config.validate()
        if self.service_spec:
            self.service_spec.validate()
        if self.spot_spec:
            self.spot_spec.validate()
        if self.startup_dependencies:
            for v1 in self.startup_dependencies:
                 if v1:
                    v1.validate()
        if self.system_disk:
            self.system_disk.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assign_node_spec is not None:
            result['AssignNodeSpec'] = self.assign_node_spec.to_map()

        if self.auto_scaling_spec is not None:
            result['AutoScalingSpec'] = self.auto_scaling_spec.to_map()

        if self.consider_in_success_policy is not None:
            result['ConsiderInSuccessPolicy'] = self.consider_in_success_policy

        if self.driver is not None:
            result['Driver'] = self.driver

        if self.ecs_spec is not None:
            result['EcsSpec'] = self.ecs_spec

        result['ElasticSpotSpecs'] = []
        if self.elastic_spot_specs is not None:
            for k1 in self.elastic_spot_specs:
                result['ElasticSpotSpecs'].append(k1.to_map() if k1 else None)

        if self.extra_pod_spec is not None:
            result['ExtraPodSpec'] = self.extra_pod_spec.to_map()

        if self.hyper_node_scheduling_config is not None:
            result['HyperNodeSchedulingConfig'] = self.hyper_node_scheduling_config.to_map()

        if self.image is not None:
            result['Image'] = self.image

        if self.image_config is not None:
            result['ImageConfig'] = self.image_config.to_map()

        if self.is_cheif is not None:
            result['IsCheif'] = self.is_cheif

        if self.is_chief is not None:
            result['IsChief'] = self.is_chief

        result['LocalMountSpecs'] = []
        if self.local_mount_specs is not None:
            for k1 in self.local_mount_specs:
                result['LocalMountSpecs'].append(k1.to_map() if k1 else None)

        if self.oversold_type is not None:
            result['OversoldType'] = self.oversold_type

        if self.pod_count is not None:
            result['PodCount'] = self.pod_count

        if self.quota_id is not None:
            result['QuotaId'] = self.quota_id

        if self.resource_config is not None:
            result['ResourceConfig'] = self.resource_config.to_map()

        if self.restart_policy is not None:
            result['RestartPolicy'] = self.restart_policy

        if self.restart_scope is not None:
            result['RestartScope'] = self.restart_scope

        if self.service_spec is not None:
            result['ServiceSpec'] = self.service_spec.to_map()

        if self.spot_spec is not None:
            result['SpotSpec'] = self.spot_spec.to_map()

        result['StartupDependencies'] = []
        if self.startup_dependencies is not None:
            for k1 in self.startup_dependencies:
                result['StartupDependencies'].append(k1.to_map() if k1 else None)

        if self.system_disk is not None:
            result['SystemDisk'] = self.system_disk.to_map()

        if self.type is not None:
            result['Type'] = self.type

        if self.use_spot_instance is not None:
            result['UseSpotInstance'] = self.use_spot_instance

        if self.user_command is not None:
            result['UserCommand'] = self.user_command

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssignNodeSpec') is not None:
            temp_model = main_models.AssignNodeSpec()
            self.assign_node_spec = temp_model.from_map(m.get('AssignNodeSpec'))

        if m.get('AutoScalingSpec') is not None:
            temp_model = main_models.AutoScalingSpec()
            self.auto_scaling_spec = temp_model.from_map(m.get('AutoScalingSpec'))

        if m.get('ConsiderInSuccessPolicy') is not None:
            self.consider_in_success_policy = m.get('ConsiderInSuccessPolicy')

        if m.get('Driver') is not None:
            self.driver = m.get('Driver')

        if m.get('EcsSpec') is not None:
            self.ecs_spec = m.get('EcsSpec')

        self.elastic_spot_specs = []
        if m.get('ElasticSpotSpecs') is not None:
            for k1 in m.get('ElasticSpotSpecs'):
                temp_model = main_models.ElasticSpotSpec()
                self.elastic_spot_specs.append(temp_model.from_map(k1))

        if m.get('ExtraPodSpec') is not None:
            temp_model = main_models.ExtraPodSpec()
            self.extra_pod_spec = temp_model.from_map(m.get('ExtraPodSpec'))

        if m.get('HyperNodeSchedulingConfig') is not None:
            temp_model = main_models.HyperNodeSchedulingConfig()
            self.hyper_node_scheduling_config = temp_model.from_map(m.get('HyperNodeSchedulingConfig'))

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('ImageConfig') is not None:
            temp_model = main_models.ImageConfig()
            self.image_config = temp_model.from_map(m.get('ImageConfig'))

        if m.get('IsCheif') is not None:
            self.is_cheif = m.get('IsCheif')

        if m.get('IsChief') is not None:
            self.is_chief = m.get('IsChief')

        self.local_mount_specs = []
        if m.get('LocalMountSpecs') is not None:
            for k1 in m.get('LocalMountSpecs'):
                temp_model = main_models.LocalMountSpec()
                self.local_mount_specs.append(temp_model.from_map(k1))

        if m.get('OversoldType') is not None:
            self.oversold_type = m.get('OversoldType')

        if m.get('PodCount') is not None:
            self.pod_count = m.get('PodCount')

        if m.get('QuotaId') is not None:
            self.quota_id = m.get('QuotaId')

        if m.get('ResourceConfig') is not None:
            temp_model = main_models.ResourceConfig()
            self.resource_config = temp_model.from_map(m.get('ResourceConfig'))

        if m.get('RestartPolicy') is not None:
            self.restart_policy = m.get('RestartPolicy')

        if m.get('RestartScope') is not None:
            self.restart_scope = m.get('RestartScope')

        if m.get('ServiceSpec') is not None:
            temp_model = main_models.ServiceSpec()
            self.service_spec = temp_model.from_map(m.get('ServiceSpec'))

        if m.get('SpotSpec') is not None:
            temp_model = main_models.SpotSpec()
            self.spot_spec = temp_model.from_map(m.get('SpotSpec'))

        self.startup_dependencies = []
        if m.get('StartupDependencies') is not None:
            for k1 in m.get('StartupDependencies'):
                temp_model = main_models.StartupDependency()
                self.startup_dependencies.append(temp_model.from_map(k1))

        if m.get('SystemDisk') is not None:
            temp_model = main_models.SystemDisk()
            self.system_disk = temp_model.from_map(m.get('SystemDisk'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UseSpotInstance') is not None:
            self.use_spot_instance = m.get('UseSpotInstance')

        if m.get('UserCommand') is not None:
            self.user_command = m.get('UserCommand')

        return self

