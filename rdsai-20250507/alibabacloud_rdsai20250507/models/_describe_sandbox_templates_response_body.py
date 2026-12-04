# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class DescribeSandboxTemplatesResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        sandbox_templates: List[main_models.DescribeSandboxTemplatesResponseBodySandboxTemplates] = None,
        total_count: int = None,
    ):
        # The backup parameter. You can ignore this parameter.
        self.max_results = max_results
        # The position from which the current read starts. An empty value indicates that the read starts from the beginning.
        self.next_token = next_token
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # The list of sandbox templates.
        self.sandbox_templates = sandbox_templates
        # The total count of data under the current request conditions.
        self.total_count = total_count

    def validate(self):
        if self.sandbox_templates:
            for v1 in self.sandbox_templates:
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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['SandboxTemplates'] = []
        if self.sandbox_templates is not None:
            for k1 in self.sandbox_templates:
                result['SandboxTemplates'].append(k1.to_map() if k1 else None)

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

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.sandbox_templates = []
        if m.get('SandboxTemplates') is not None:
            for k1 in m.get('SandboxTemplates'):
                temp_model = main_models.DescribeSandboxTemplatesResponseBodySandboxTemplates()
                self.sandbox_templates.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeSandboxTemplatesResponseBodySandboxTemplates(DaraModel):
    def __init__(
        self,
        created_by: str = None,
        default_cpu: str = None,
        default_disk: str = None,
        default_memory: str = None,
        description: str = None,
        enable_vpc_access: str = None,
        image: str = None,
        name: str = None,
        replicas: int = None,
        tags: Dict[str, str] = None,
        template_id: str = None,
    ):
        # The creation source of the sandbox template. Valid values:
        # - user: Created by a user.
        # - system: Created by the system.
        self.created_by = created_by
        # The number of CPUs for the sandbox created by using this template.
        self.default_cpu = default_cpu
        # The default disk space size of the sandbox created by using this template.
        self.default_disk = default_disk
        # The memory size of the sandbox created by using this template.
        self.default_memory = default_memory
        # The description of the sandbox template.
        self.description = description
        # Specifies whether the sandbox created by using this template can access resources in the VPC where Supabase resides.
        self.enable_vpc_access = enable_vpc_access
        # The container image used by the sandbox template.
        self.image = image
        # The name of the sandbox template.
        self.name = name
        # The number of replicas for the sandbox template.
        self.replicas = replicas
        # The custom tags of the sandbox template. The key is the tag name, and the value is the tag value.
        self.tags = tags
        # The ID of the sandbox template. Specify this ID when you use the template to create a sandbox.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_by is not None:
            result['CreatedBy'] = self.created_by

        if self.default_cpu is not None:
            result['DefaultCpu'] = self.default_cpu

        if self.default_disk is not None:
            result['DefaultDisk'] = self.default_disk

        if self.default_memory is not None:
            result['DefaultMemory'] = self.default_memory

        if self.description is not None:
            result['Description'] = self.description

        if self.enable_vpc_access is not None:
            result['EnableVpcAccess'] = self.enable_vpc_access

        if self.image is not None:
            result['Image'] = self.image

        if self.name is not None:
            result['Name'] = self.name

        if self.replicas is not None:
            result['Replicas'] = self.replicas

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedBy') is not None:
            self.created_by = m.get('CreatedBy')

        if m.get('DefaultCpu') is not None:
            self.default_cpu = m.get('DefaultCpu')

        if m.get('DefaultDisk') is not None:
            self.default_disk = m.get('DefaultDisk')

        if m.get('DefaultMemory') is not None:
            self.default_memory = m.get('DefaultMemory')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EnableVpcAccess') is not None:
            self.enable_vpc_access = m.get('EnableVpcAccess')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Replicas') is not None:
            self.replicas = m.get('Replicas')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

