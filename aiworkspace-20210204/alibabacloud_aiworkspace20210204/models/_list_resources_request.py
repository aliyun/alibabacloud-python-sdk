# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListResourcesRequest(DaraModel):
    def __init__(
        self,
        group_name: str = None,
        labels: str = None,
        option: str = None,
        page_number: int = None,
        page_size: int = None,
        product_types: str = None,
        quota_ids: str = None,
        resource_name: str = None,
        resource_types: str = None,
        verbose: bool = None,
        verbose_fields: str = None,
        workspace_id: str = None,
    ):
        # The name of the resource group. For more information about how to obtain the name of a resource group, see [ListResources](https://help.aliyun.com/document_detail/449143.html).
        self.group_name = group_name
        # The collection of label filter conditions, separated by commas. Only resources that meet all these label conditions are returned.
        # 
        # Currently, only resources whose ProductType is set to ACS support filtering by this parameter.
        self.labels = labels
        # The option. Valid values:
        # 
        # - ListResourceByWorkspace (default): Retrieves the list of resources in a workspace.
        # - ListResource: Retrieves the list of resources of a user.
        self.option = option
        # The page number of the resources. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries to return on each page in a paged query. Default value: 20.
        self.page_size = page_size
        # **[Deprecated]** This field is deprecated and will be removed. Use the ResourceType field instead.
        self.product_types = product_types
        # The collection of quota IDs, separated by commas. Only resources that have all these quota IDs are returned.
        # 
        # 
        # > Currently, only resources whose ResourceTypes is set to ACS support filtering by this parameter.
        # >
        self.quota_ids = quota_ids
        # The name of the resource. The name must meet the following requirements:
        # - The name must be 3 to 28 characters in length.
        # - The name must be unique within the same region.
        self.resource_name = resource_name
        # The list of resource types. Valid values:
        # 
        # - MaxCompute: MaxCompute resources
        # - ECS: general computing resources
        # - Lingjun: Lingjun AI computing resources
        # - ACS: ACS compute resources
        # - FLINK: Flink resources
        # - SelfManagedAckPro: ACK Pro unified management cluster resources
        # - SelfManagedAckLingjun: ACK Lingjun unified management cluster resources
        # 
        # - SelfManagedASI: ASI unified management cluster resources (third-party cloud)
        self.resource_types = resource_types
        # Specifies whether to display detailed information. Currently, the detailed information includes the Quotas field. Valid values:
        # - true (default): Displays detailed information.
        # - false: Does not display detailed information.
        self.verbose = verbose
        # The collection of fields to return, separated by commas. Valid values:
        # - Quota
        # - Label
        # - IsDefault
        self.verbose_fields = verbose_fields
        # The workspace ID. For more information about how to obtain a workspace ID, see [ListWorkspaces](https://help.aliyun.com/document_detail/449124.html).
        # - If the Option parameter is set to ListResourceByWorkspace, this parameter is required.
        # - If the Option parameter is set to ListResource, you do not need to specify this parameter.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.labels is not None:
            result['Labels'] = self.labels

        if self.option is not None:
            result['Option'] = self.option

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.product_types is not None:
            result['ProductTypes'] = self.product_types

        if self.quota_ids is not None:
            result['QuotaIds'] = self.quota_ids

        if self.resource_name is not None:
            result['ResourceName'] = self.resource_name

        if self.resource_types is not None:
            result['ResourceTypes'] = self.resource_types

        if self.verbose is not None:
            result['Verbose'] = self.verbose

        if self.verbose_fields is not None:
            result['VerboseFields'] = self.verbose_fields

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('Labels') is not None:
            self.labels = m.get('Labels')

        if m.get('Option') is not None:
            self.option = m.get('Option')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProductTypes') is not None:
            self.product_types = m.get('ProductTypes')

        if m.get('QuotaIds') is not None:
            self.quota_ids = m.get('QuotaIds')

        if m.get('ResourceName') is not None:
            self.resource_name = m.get('ResourceName')

        if m.get('ResourceTypes') is not None:
            self.resource_types = m.get('ResourceTypes')

        if m.get('Verbose') is not None:
            self.verbose = m.get('Verbose')

        if m.get('VerboseFields') is not None:
            self.verbose_fields = m.get('VerboseFields')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

