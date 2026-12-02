# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cs20151215 import models as main_models
from darabonba.model import DaraModel

class AttachInstancesRequest(DaraModel):
    def __init__(
        self,
        cpu_policy: str = None,
        format_disk: bool = None,
        format_disk_option: str = None,
        image_id: str = None,
        instances: List[str] = None,
        is_edge_worker: bool = None,
        keep_instance_name: bool = None,
        key_pair: str = None,
        nodepool_id: str = None,
        password: str = None,
        rds_instances: List[str] = None,
        runtime: main_models.Runtime = None,
        tags: List[main_models.Tag] = None,
        user_data: str = None,
    ):
        # The CPU management policy for the node. The following two policies are supported when the cluster version is 1.12.6 or later:
        # 
        # - `static`: Allows you to enhance CPU affinity and exclusivity for pods with specific resource characteristics on the node.
        # - `none`: Enables the existing default CPU affinity scheme.
        # 
        # Default value: `none`.
        # 
        # > This parameter is not supported if `nodepool_id` is specified.
        self.cpu_policy = cpu_policy
        # **[Deprecated]** Use `format_disk_option` instead.
        # 
        # - `true`: Equivalent to setting `format_disk_option` to `DataDisk`.
        # - `false`: Equivalent to setting `format_disk_option` to `SystemDisk`.
        self.format_disk = format_disk
        # The disk formatting method. This parameter is mutually exclusive with `format_disk` set to `true`. Valid values:
        # 
        # - `SystemDisk`: No additional initialization is performed. Container runtime data is stored on the system cloud disk or any disk that is already mounted to the relevant directory during import.
        # - `DataDisk`: If a data cloud disk or local disk is mounted, the last disk is formatted and mounted to store container runtime data.
        # - `NodePoolDiskConfig`: Initializes data cloud disks based on the configuration of the imported node pool. Cloud disks and elastic ephemeral disks are matched based on the `disk_name` field of the node pool and the `DiskName` field of the block storage. Local disks are matched sequentially based on the PCI address order. Node pool configurations that do not match any disk are ignored. You must specify `nodepool_id` when you use this option.
        # 
        # >Warning: The `DataDisk` option is retained only for historical compatibility and is strongly discouraged.
        # This option uses the last disk in lexicographical order of device names under `/dev` (NVMe is preferred). Note that nvme9 takes precedence over nvme10. Operating systems with newer kernels such as Alinux 4 cannot guarantee a stable device order.
        # 
        # 
        # Disks with recognizable file systems during import skip the formatting step and are directly mounted.
        self.format_disk_option = format_disk_option
        # The custom image ID.
        # 
        # - If you specify a custom image ID, the system cloud disk image of the instance is replaced with the custom image.
        # 
        # - If you do not specify this parameter, the default system image is used.
        # 
        # > This parameter is not supported if `nodepool_id` is specified.
        self.image_id = image_id
        # The list of ECS instances to be added.
        # 
        # This parameter is required.
        self.instances = instances
        # Specifies whether the node to be added is an edge node, which is an ENS node. Valid values:
        # 
        # - `true`: The node to be added is an edge node.
        # 
        # - `false`: The node to be added is not an edge node.
        # 
        # Default value: `false`.
        # 
        # > If the node is an edge node, you must set this parameter to `true` to identify the node type as an ENS node.
        self.is_edge_worker = is_edge_worker
        # Specifies whether to retain the original instance name. Valid values:
        # 
        # - `true`: Retains the instance name.
        # 
        # - `false`: Does not retain the instance name.
        # 
        # Default value: `false`.
        self.keep_instance_name = keep_instance_name
        # The name of the key pair for the instances to be added. You can specify either the key_pair or password parameter, or leave both empty.
        # > This parameter is not supported if `nodepool_id` is specified.
        self.key_pair = key_pair
        # The node pool ID. If you do not specify this parameter, the node is added to the default node pool.
        self.nodepool_id = nodepool_id
        # The SSH logon password for the instances to be added. You can specify either the key_pair or password parameter, or leave both empty.
        # 
        # The password must meet the following requirements:
        # - The password is 8 to 30 characters in length.
        # - The password contains uppercase letters, lowercase letters, digits, and special characters.
        # - The password does not contain backslashes (\) or double quotation marks (").
        # 
        # For security purposes, the password is encrypted during transmission.
        self.password = password
        # The list of RDS instances.
        self.rds_instances = rds_instances
        # The container runtime.
        # > This parameter is not supported if `nodepool_id` is specified.
        # 
        # name: The name of the container runtime. ACK supports the following three container runtimes:
        # 
        # - containerd: Recommended. Supported by all cluster versions.
        # - Sandboxed-Container.runv: Sandboxed containers that provide higher isolation. Supported by clusters runtime version 1.24 and earlier.
        # - docker: Supported by clusters runtime version 1.22 and earlier.
        # 
        # Default value: containerd.
        # 
        # version: The version of the container runtime. The default value is the latest version.
        # 
        # For more information about the changes to the sandboxed container runtime, see [Sandboxed container runtime release notes](https://help.aliyun.com/document_detail/160312.html).
        self.runtime = runtime
        # The node labels. Label definition rules:
        # 
        # - A label is a case-sensitive key-value pair. You can configure up to 20 labels.
        # - Label keys must be unique and can be up to 64 characters in length.
        # - Label values can be empty and can be up to 128 characters in length.
        # - Label keys and values cannot start with `aliyun`, `acs:`, `https://`, or `http://`.
        # 
        # For more information, see [Labels and Selectors](https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/#syntax-and-character-set).
        # > This parameter is not supported if `nodepool_id` is specified.
        self.tags = tags
        # The custom data for the node. For more information, see [Generate instance user data](https://help.aliyun.com/document_detail/49121.html).
        # 
        # > This parameter is not supported if `nodepool_id` is specified.
        self.user_data = user_data

    def validate(self):
        if self.runtime:
            self.runtime.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu_policy is not None:
            result['cpu_policy'] = self.cpu_policy

        if self.format_disk is not None:
            result['format_disk'] = self.format_disk

        if self.format_disk_option is not None:
            result['format_disk_option'] = self.format_disk_option

        if self.image_id is not None:
            result['image_id'] = self.image_id

        if self.instances is not None:
            result['instances'] = self.instances

        if self.is_edge_worker is not None:
            result['is_edge_worker'] = self.is_edge_worker

        if self.keep_instance_name is not None:
            result['keep_instance_name'] = self.keep_instance_name

        if self.key_pair is not None:
            result['key_pair'] = self.key_pair

        if self.nodepool_id is not None:
            result['nodepool_id'] = self.nodepool_id

        if self.password is not None:
            result['password'] = self.password

        if self.rds_instances is not None:
            result['rds_instances'] = self.rds_instances

        if self.runtime is not None:
            result['runtime'] = self.runtime.to_map()

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.user_data is not None:
            result['user_data'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cpu_policy') is not None:
            self.cpu_policy = m.get('cpu_policy')

        if m.get('format_disk') is not None:
            self.format_disk = m.get('format_disk')

        if m.get('format_disk_option') is not None:
            self.format_disk_option = m.get('format_disk_option')

        if m.get('image_id') is not None:
            self.image_id = m.get('image_id')

        if m.get('instances') is not None:
            self.instances = m.get('instances')

        if m.get('is_edge_worker') is not None:
            self.is_edge_worker = m.get('is_edge_worker')

        if m.get('keep_instance_name') is not None:
            self.keep_instance_name = m.get('keep_instance_name')

        if m.get('key_pair') is not None:
            self.key_pair = m.get('key_pair')

        if m.get('nodepool_id') is not None:
            self.nodepool_id = m.get('nodepool_id')

        if m.get('password') is not None:
            self.password = m.get('password')

        if m.get('rds_instances') is not None:
            self.rds_instances = m.get('rds_instances')

        if m.get('runtime') is not None:
            temp_model = main_models.Runtime()
            self.runtime = temp_model.from_map(m.get('runtime'))

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.Tag()
                self.tags.append(temp_model.from_map(k1))

        if m.get('user_data') is not None:
            self.user_data = m.get('user_data')

        return self

