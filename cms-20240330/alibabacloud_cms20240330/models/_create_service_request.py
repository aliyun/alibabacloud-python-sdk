# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CreateServiceRequest(DaraModel):
    def __init__(
        self,
        attributes: str = None,
        description: str = None,
        display_name: str = None,
        pid: str = None,
        resource_group_id: str = None,
        service_name: str = None,
        service_status: str = None,
        service_type: str = None,
        tags: List[main_models.CreateServiceRequestTags] = None,
        dry_run: bool = None,
    ):
        # The extended attributes.
        self.attributes = attributes
        # The service description. This parameter is valid only when serviceType is set to RUM.
        self.description = description
        # The display name. This parameter is valid only when serviceType is set to RUM.
        self.display_name = display_name
        # The application ID. Generally, you do not need to specify this parameter.
        self.pid = pid
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The service name.
        # 
        # This parameter is required.
        self.service_name = service_name
        # The service status. You do not need to specify this parameter when creating a service.
        self.service_status = service_status
        # The service type.
        # 
        # This parameter is required.
        self.service_type = service_type
        # The tag array.
        self.tags = tags
        # Specifies whether to perform a dry run. Valid values: true: performs a dry run. The system checks the request but does not perform actual operations. false: sends a normal request. Default value: false.
        self.dry_run = dry_run

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.pid is not None:
            result['pid'] = self.pid

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.service_name is not None:
            result['serviceName'] = self.service_name

        if self.service_status is not None:
            result['serviceStatus'] = self.service_status

        if self.service_type is not None:
            result['serviceType'] = self.service_type

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('pid') is not None:
            self.pid = m.get('pid')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('serviceName') is not None:
            self.service_name = m.get('serviceName')

        if m.get('serviceStatus') is not None:
            self.service_status = m.get('serviceStatus')

        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.CreateServiceRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        return self

class CreateServiceRequestTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

