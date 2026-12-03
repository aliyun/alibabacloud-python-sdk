# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class DescribeSourceServersResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        source_servers: main_models.DescribeSourceServersResponseBodySourceServers = None,
        total_count: int = None,
    ):
        # The page number of the migration source list.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        self.source_servers = source_servers
        # The total number of migration sources.
        self.total_count = total_count

    def validate(self):
        if self.source_servers:
            self.source_servers.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.source_servers is not None:
            result['SourceServers'] = self.source_servers.to_map()

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SourceServers') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServers()
            self.source_servers = temp_model.from_map(m.get('SourceServers'))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeSourceServersResponseBodySourceServers(DaraModel):
    def __init__(
        self,
        source_server: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServer] = None,
    ):
        self.source_server = source_server

    def validate(self):
        if self.source_server:
            for v1 in self.source_server:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['SourceServer'] = []
        if self.source_server is not None:
            for k1 in self.source_server:
                result['SourceServer'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.source_server = []
        if m.get('SourceServer') is not None:
            for k1 in m.get('SourceServer'):
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServer()
                self.source_server.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServer(DaraModel):
    def __init__(
        self,
        agent_version: str = None,
        architecture: str = None,
        creation_time: str = None,
        data_disks: main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisks = None,
        description: str = None,
        disks: main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisks = None,
        error_code: str = None,
        heartbeat_rate: int = None,
        job_id: str = None,
        kernel_level: int = None,
        name: str = None,
        platform: str = None,
        replication_driver: str = None,
        resource_group_id: str = None,
        source_id: str = None,
        state: str = None,
        status_info: str = None,
        system_disk_parts: main_models.DescribeSourceServersResponseBodySourceServersSourceServerSystemDiskParts = None,
        system_disk_size: int = None,
        system_info: str = None,
        tags: main_models.DescribeSourceServersResponseBodySourceServersSourceServerTags = None,
        workgroup_id: str = None,
    ):
        self.agent_version = agent_version
        self.architecture = architecture
        self.creation_time = creation_time
        self.data_disks = data_disks
        self.description = description
        self.disks = disks
        self.error_code = error_code
        self.heartbeat_rate = heartbeat_rate
        self.job_id = job_id
        self.kernel_level = kernel_level
        self.name = name
        self.platform = platform
        self.replication_driver = replication_driver
        self.resource_group_id = resource_group_id
        self.source_id = source_id
        self.state = state
        self.status_info = status_info
        self.system_disk_parts = system_disk_parts
        self.system_disk_size = system_disk_size
        self.system_info = system_info
        self.tags = tags
        self.workgroup_id = workgroup_id

    def validate(self):
        if self.data_disks:
            self.data_disks.validate()
        if self.disks:
            self.disks.validate()
        if self.system_disk_parts:
            self.system_disk_parts.validate()
        if self.tags:
            self.tags.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version

        if self.architecture is not None:
            result['Architecture'] = self.architecture

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.data_disks is not None:
            result['DataDisks'] = self.data_disks.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.disks is not None:
            result['Disks'] = self.disks.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.heartbeat_rate is not None:
            result['HeartbeatRate'] = self.heartbeat_rate

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.kernel_level is not None:
            result['KernelLevel'] = self.kernel_level

        if self.name is not None:
            result['Name'] = self.name

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.replication_driver is not None:
            result['ReplicationDriver'] = self.replication_driver

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.state is not None:
            result['State'] = self.state

        if self.status_info is not None:
            result['StatusInfo'] = self.status_info

        if self.system_disk_parts is not None:
            result['SystemDiskParts'] = self.system_disk_parts.to_map()

        if self.system_disk_size is not None:
            result['SystemDiskSize'] = self.system_disk_size

        if self.system_info is not None:
            result['SystemInfo'] = self.system_info

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.workgroup_id is not None:
            result['WorkgroupId'] = self.workgroup_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentVersion') is not None:
            self.agent_version = m.get('AgentVersion')

        if m.get('Architecture') is not None:
            self.architecture = m.get('Architecture')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('DataDisks') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisks()
            self.data_disks = temp_model.from_map(m.get('DataDisks'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Disks') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisks()
            self.disks = temp_model.from_map(m.get('Disks'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('HeartbeatRate') is not None:
            self.heartbeat_rate = m.get('HeartbeatRate')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('KernelLevel') is not None:
            self.kernel_level = m.get('KernelLevel')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('ReplicationDriver') is not None:
            self.replication_driver = m.get('ReplicationDriver')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('StatusInfo') is not None:
            self.status_info = m.get('StatusInfo')

        if m.get('SystemDiskParts') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerSystemDiskParts()
            self.system_disk_parts = temp_model.from_map(m.get('SystemDiskParts'))

        if m.get('SystemDiskSize') is not None:
            self.system_disk_size = m.get('SystemDiskSize')

        if m.get('SystemInfo') is not None:
            self.system_info = m.get('SystemInfo')

        if m.get('Tags') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('WorkgroupId') is not None:
            self.workgroup_id = m.get('WorkgroupId')

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerTags(DaraModel):
    def __init__(
        self,
        tag: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServerTagsTag] = None,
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
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerTagsTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerTagsTag(DaraModel):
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

class DescribeSourceServersResponseBodySourceServersSourceServerSystemDiskParts(DaraModel):
    def __init__(
        self,
        system_disk_part: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServerSystemDiskPartsSystemDiskPart] = None,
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
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerSystemDiskPartsSystemDiskPart()
                self.system_disk_part.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerSystemDiskPartsSystemDiskPart(DaraModel):
    def __init__(
        self,
        can_block: bool = None,
        device: str = None,
        need: bool = None,
        path: str = None,
        size_bytes: int = None,
    ):
        self.can_block = can_block
        self.device = device
        self.need = need
        self.path = path
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.can_block is not None:
            result['CanBlock'] = self.can_block

        if self.device is not None:
            result['Device'] = self.device

        if self.need is not None:
            result['Need'] = self.need

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CanBlock') is not None:
            self.can_block = m.get('CanBlock')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('Need') is not None:
            self.need = m.get('Need')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisks(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksData = None,
        system: main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksSystem = None,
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
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('System') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksSystem()
            self.system = temp_model.from_map(m.get('System'))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisksSystem(DaraModel):
    def __init__(
        self,
        offset: int = None,
        parts: main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksSystemParts = None,
        size: int = None,
    ):
        self.offset = offset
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
        if self.offset is not None:
            result['Offset'] = self.offset

        if self.parts is not None:
            result['Parts'] = self.parts.to_map()

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('Parts') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksSystemParts()
            self.parts = temp_model.from_map(m.get('Parts'))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisksSystemParts(DaraModel):
    def __init__(
        self,
        part: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksSystemPartsPart] = None,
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
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksSystemPartsPart()
                self.part.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisksSystemPartsPart(DaraModel):
    def __init__(
        self,
        can_block: bool = None,
        path: str = None,
        size_bytes: int = None,
        type: str = None,
    ):
        self.can_block = can_block
        self.path = path
        self.size_bytes = size_bytes
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.can_block is not None:
            result['CanBlock'] = self.can_block

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CanBlock') is not None:
            self.can_block = m.get('CanBlock')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisksData(DaraModel):
    def __init__(
        self,
        data: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksDataData] = None,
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
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksDataData()
                self.data.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisksDataData(DaraModel):
    def __init__(
        self,
        offset: int = None,
        parts: main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksDataDataParts = None,
        size: int = None,
    ):
        self.offset = offset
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
        if self.offset is not None:
            result['Offset'] = self.offset

        if self.parts is not None:
            result['Parts'] = self.parts.to_map()

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('Parts') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksDataDataParts()
            self.parts = temp_model.from_map(m.get('Parts'))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisksDataDataParts(DaraModel):
    def __init__(
        self,
        part: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksDataDataPartsPart] = None,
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
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDisksDataDataPartsPart()
                self.part.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDisksDataDataPartsPart(DaraModel):
    def __init__(
        self,
        can_block: bool = None,
        path: str = None,
        size_bytes: int = None,
        type: str = None,
    ):
        self.can_block = can_block
        self.path = path
        self.size_bytes = size_bytes
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.can_block is not None:
            result['CanBlock'] = self.can_block

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CanBlock') is not None:
            self.can_block = m.get('CanBlock')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDataDisks(DaraModel):
    def __init__(
        self,
        data_disk: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDisk] = None,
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
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDisk(DaraModel):
    def __init__(
        self,
        index: int = None,
        parts: main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDiskParts = None,
        path: str = None,
        size: int = None,
    ):
        self.index = index
        self.parts = parts
        self.path = path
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

        if self.path is not None:
            result['Path'] = self.path

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Index') is not None:
            self.index = m.get('Index')

        if m.get('Parts') is not None:
            temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDiskParts()
            self.parts = temp_model.from_map(m.get('Parts'))

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDiskParts(DaraModel):
    def __init__(
        self,
        part: List[main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDiskPartsPart] = None,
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
                temp_model = main_models.DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDiskPartsPart()
                self.part.append(temp_model.from_map(k1))

        return self

class DescribeSourceServersResponseBodySourceServersSourceServerDataDisksDataDiskPartsPart(DaraModel):
    def __init__(
        self,
        can_block: bool = None,
        device: str = None,
        need: bool = None,
        path: str = None,
        size_bytes: int = None,
    ):
        self.can_block = can_block
        self.device = device
        self.need = need
        self.path = path
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.can_block is not None:
            result['CanBlock'] = self.can_block

        if self.device is not None:
            result['Device'] = self.device

        if self.need is not None:
            result['Need'] = self.need

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CanBlock') is not None:
            self.can_block = m.get('CanBlock')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('Need') is not None:
            self.need = m.get('Need')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

