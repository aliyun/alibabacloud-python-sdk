# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_adbai20250812 import models as main_models
from darabonba.model import DaraModel

class DescribeEmbodiedAIPlatformsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        platforms: List[main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatforms] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # For paging query parameters, use PageSize, PageNumber, and TotalCount.
        self.max_results = max_results
        # For paging query parameters, use PageSize, PageNumber, and TotalCount.
        self.next_token = next_token
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The list of embodied AI multimodal data platforms.
        self.platforms = platforms
        # The request ID.
        self.request_id = request_id
        # The total number of platforms.
        self.total_count = total_count

    def validate(self):
        if self.platforms:
            for v1 in self.platforms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        result['Platforms'] = []
        if self.platforms is not None:
            for k1 in self.platforms:
                result['Platforms'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        self.platforms = []
        if m.get('Platforms') is not None:
            for k1 in m.get('Platforms'):
                temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatforms()
                self.platforms.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatforms(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        eap_config: main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsEapConfig = None,
        lake_cache_cluster_name: str = None,
        oss_bucket_name: str = None,
        platform_name: str = None,
        ray_config: main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayConfig = None,
        ray_train_config: main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfig = None,
        state: str = None,
    ):
        # The creation time.
        self.create_time = create_time
        # The web server configuration of the platform.
        self.eap_config = eap_config
        # The name of the bound LakeCache cluster.
        self.lake_cache_cluster_name = lake_cache_cluster_name
        # The name of the lake storage.
        self.oss_bucket_name = oss_bucket_name
        # The name of the platform.
        self.platform_name = platform_name
        # The Ray specification information of the platform.
        self.ray_config = ray_config
        # The development and training resource configuration.
        self.ray_train_config = ray_train_config
        # The running status.
        self.state = state

    def validate(self):
        if self.eap_config:
            self.eap_config.validate()
        if self.ray_config:
            self.ray_config.validate()
        if self.ray_train_config:
            self.ray_train_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.eap_config is not None:
            result['EapConfig'] = self.eap_config.to_map()

        if self.lake_cache_cluster_name is not None:
            result['LakeCacheClusterName'] = self.lake_cache_cluster_name

        if self.oss_bucket_name is not None:
            result['OssBucketName'] = self.oss_bucket_name

        if self.platform_name is not None:
            result['PlatformName'] = self.platform_name

        if self.ray_config is not None:
            result['RayConfig'] = self.ray_config.to_map()

        if self.ray_train_config is not None:
            result['RayTrainConfig'] = self.ray_train_config.to_map()

        if self.state is not None:
            result['State'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('EapConfig') is not None:
            temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsEapConfig()
            self.eap_config = temp_model.from_map(m.get('EapConfig'))

        if m.get('LakeCacheClusterName') is not None:
            self.lake_cache_cluster_name = m.get('LakeCacheClusterName')

        if m.get('OssBucketName') is not None:
            self.oss_bucket_name = m.get('OssBucketName')

        if m.get('PlatformName') is not None:
            self.platform_name = m.get('PlatformName')

        if m.get('RayConfig') is not None:
            temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayConfig()
            self.ray_config = temp_model.from_map(m.get('RayConfig'))

        if m.get('RayTrainConfig') is not None:
            temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfig()
            self.ray_train_config = temp_model.from_map(m.get('RayTrainConfig'))

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfig(DaraModel):
    def __init__(
        self,
        cpu_acu: int = None,
        gpu_specs: List[main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigGpuSpecs] = None,
        terminal_config: main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigTerminalConfig = None,
    ):
        # The number of CPU ACUs.
        self.cpu_acu = cpu_acu
        # The list of purchased GPU types.
        self.gpu_specs = gpu_specs
        # The development machine configuration.
        self.terminal_config = terminal_config

    def validate(self):
        if self.gpu_specs:
            for v1 in self.gpu_specs:
                 if v1:
                    v1.validate()
        if self.terminal_config:
            self.terminal_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu_acu is not None:
            result['CpuAcu'] = self.cpu_acu

        result['GpuSpecs'] = []
        if self.gpu_specs is not None:
            for k1 in self.gpu_specs:
                result['GpuSpecs'].append(k1.to_map() if k1 else None)

        if self.terminal_config is not None:
            result['TerminalConfig'] = self.terminal_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CpuAcu') is not None:
            self.cpu_acu = m.get('CpuAcu')

        self.gpu_specs = []
        if m.get('GpuSpecs') is not None:
            for k1 in m.get('GpuSpecs'):
                temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigGpuSpecs()
                self.gpu_specs.append(temp_model.from_map(k1))

        if m.get('TerminalConfig') is not None:
            temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigTerminalConfig()
            self.terminal_config = temp_model.from_map(m.get('TerminalConfig'))

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigTerminalConfig(DaraModel):
    def __init__(
        self,
        acr_config: main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigTerminalConfigAcrConfig = None,
    ):
        # The image repository configuration.
        self.acr_config = acr_config

    def validate(self):
        if self.acr_config:
            self.acr_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acr_config is not None:
            result['AcrConfig'] = self.acr_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcrConfig') is not None:
            temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigTerminalConfigAcrConfig()
            self.acr_config = temp_model.from_map(m.get('AcrConfig'))

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigTerminalConfigAcrConfig(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        namespaces: List[str] = None,
        registry: str = None,
    ):
        # The instance ID of the image repository.
        self.instance_id = instance_id
        # The address of the image repository instance.
        self.namespaces = namespaces
        # The namespace.
        self.registry = registry

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.namespaces is not None:
            result['Namespaces'] = self.namespaces

        if self.registry is not None:
            result['Registry'] = self.registry

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Namespaces') is not None:
            self.namespaces = m.get('Namespaces')

        if m.get('Registry') is not None:
            self.registry = m.get('Registry')

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayTrainConfigGpuSpecs(DaraModel):
    def __init__(
        self,
        allocate_unit: str = None,
        count: int = None,
        spec_name: str = None,
    ):
        # The allocation unit.
        self.allocate_unit = allocate_unit
        # The number of GPUs.
        self.count = count
        # The GPU model.
        self.spec_name = spec_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allocate_unit is not None:
            result['AllocateUnit'] = self.allocate_unit

        if self.count is not None:
            result['Count'] = self.count

        if self.spec_name is not None:
            result['SpecName'] = self.spec_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllocateUnit') is not None:
            self.allocate_unit = m.get('AllocateUnit')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('SpecName') is not None:
            self.spec_name = m.get('SpecName')

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayConfig(DaraModel):
    def __init__(
        self,
        category: str = None,
        head_disk_capacity: str = None,
        head_spec: str = None,
        head_spec_type: str = None,
        ray_cluster_address: str = None,
        ray_dashboard_address: str = None,
        ray_grafana_address: str = None,
        worker_groups: List[main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayConfigWorkerGroups] = None,
    ):
        # The type of the Ray cluster. Valid values:
        # 
        # - BASIC: Basic type, not highly available.
        # - HIGH_AVAILABILITY: High-availability type.
        self.category = category
        # The disk capacity of the head node.
        self.head_disk_capacity = head_disk_capacity
        # The head node specifications.
        self.head_spec = head_spec
        # The resource type of the head node.
        self.head_spec_type = head_spec_type
        # The address of the Ray cluster.
        self.ray_cluster_address = ray_cluster_address
        # The address of the Ray dashboard.
        self.ray_dashboard_address = ray_dashboard_address
        # The address of Ray Grafana.
        self.ray_grafana_address = ray_grafana_address
        # The list of Ray worker group configurations.
        self.worker_groups = worker_groups

    def validate(self):
        if self.worker_groups:
            for v1 in self.worker_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.head_disk_capacity is not None:
            result['HeadDiskCapacity'] = self.head_disk_capacity

        if self.head_spec is not None:
            result['HeadSpec'] = self.head_spec

        if self.head_spec_type is not None:
            result['HeadSpecType'] = self.head_spec_type

        if self.ray_cluster_address is not None:
            result['RayClusterAddress'] = self.ray_cluster_address

        if self.ray_dashboard_address is not None:
            result['RayDashboardAddress'] = self.ray_dashboard_address

        if self.ray_grafana_address is not None:
            result['RayGrafanaAddress'] = self.ray_grafana_address

        result['WorkerGroups'] = []
        if self.worker_groups is not None:
            for k1 in self.worker_groups:
                result['WorkerGroups'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('HeadDiskCapacity') is not None:
            self.head_disk_capacity = m.get('HeadDiskCapacity')

        if m.get('HeadSpec') is not None:
            self.head_spec = m.get('HeadSpec')

        if m.get('HeadSpecType') is not None:
            self.head_spec_type = m.get('HeadSpecType')

        if m.get('RayClusterAddress') is not None:
            self.ray_cluster_address = m.get('RayClusterAddress')

        if m.get('RayDashboardAddress') is not None:
            self.ray_dashboard_address = m.get('RayDashboardAddress')

        if m.get('RayGrafanaAddress') is not None:
            self.ray_grafana_address = m.get('RayGrafanaAddress')

        self.worker_groups = []
        if m.get('WorkerGroups') is not None:
            for k1 in m.get('WorkerGroups'):
                temp_model = main_models.DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayConfigWorkerGroups()
                self.worker_groups.append(temp_model.from_map(k1))

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatformsRayConfigWorkerGroups(DaraModel):
    def __init__(
        self,
        allocate_unit: str = None,
        group_name: str = None,
        max_worker_quantity: int = None,
        min_worker_quantity: int = None,
        worker_disk_capacity: str = None,
        worker_spec_name: str = None,
        worker_spec_type: str = None,
    ):
        # The allocation unit.
        self.allocate_unit = allocate_unit
        # The name of the worker group.
        self.group_name = group_name
        # The maximum number of workers.
        self.max_worker_quantity = max_worker_quantity
        # The minimum number of workers.
        self.min_worker_quantity = min_worker_quantity
        # The disk capacity per worker.
        self.worker_disk_capacity = worker_disk_capacity
        # The resource specification of the worker.
        self.worker_spec_name = worker_spec_name
        # The resource type of the Ray worker.
        self.worker_spec_type = worker_spec_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allocate_unit is not None:
            result['AllocateUnit'] = self.allocate_unit

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.max_worker_quantity is not None:
            result['MaxWorkerQuantity'] = self.max_worker_quantity

        if self.min_worker_quantity is not None:
            result['MinWorkerQuantity'] = self.min_worker_quantity

        if self.worker_disk_capacity is not None:
            result['WorkerDiskCapacity'] = self.worker_disk_capacity

        if self.worker_spec_name is not None:
            result['WorkerSpecName'] = self.worker_spec_name

        if self.worker_spec_type is not None:
            result['WorkerSpecType'] = self.worker_spec_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllocateUnit') is not None:
            self.allocate_unit = m.get('AllocateUnit')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('MaxWorkerQuantity') is not None:
            self.max_worker_quantity = m.get('MaxWorkerQuantity')

        if m.get('MinWorkerQuantity') is not None:
            self.min_worker_quantity = m.get('MinWorkerQuantity')

        if m.get('WorkerDiskCapacity') is not None:
            self.worker_disk_capacity = m.get('WorkerDiskCapacity')

        if m.get('WorkerSpecName') is not None:
            self.worker_spec_name = m.get('WorkerSpecName')

        if m.get('WorkerSpecType') is not None:
            self.worker_spec_type = m.get('WorkerSpecType')

        return self

class DescribeEmbodiedAIPlatformsResponseBodyPlatformsEapConfig(DaraModel):
    def __init__(
        self,
        webserver_address: str = None,
        webserver_spec_name: str = None,
    ):
        # The public network access address of the web server of the platform.
        self.webserver_address = webserver_address
        # The specification of the web server.
        self.webserver_spec_name = webserver_spec_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.webserver_address is not None:
            result['WebserverAddress'] = self.webserver_address

        if self.webserver_spec_name is not None:
            result['WebserverSpecName'] = self.webserver_spec_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('WebserverAddress') is not None:
            self.webserver_address = m.get('WebserverAddress')

        if m.get('WebserverSpecName') is not None:
            self.webserver_spec_name = m.get('WebserverSpecName')

        return self

