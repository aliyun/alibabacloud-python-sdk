# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeResourcesShrinkRequest(DaraModel):
    def __init__(
        self,
        data_redundancy_type: str = None,
        failed_rule_template: str = None,
        max_results: int = None,
        next_token: str = None,
        resource_arn: str = None,
        resource_category_id: str = None,
        resource_id: str = None,
        resource_owner_ids_shrink: str = None,
        resource_region_id: str = None,
        resource_type: str = None,
        sort_by: str = None,
        sort_order: str = None,
        storage_class: str = None,
    ):
        # The data redundancy type.
        self.data_redundancy_type = data_redundancy_type
        # The filter for rules with failed scores.
        self.failed_rule_template = failed_rule_template
        # The number of entries per page for a paged query. Maximum value: 100. Default value: If the value is not set or is less than 10, the default value is 10. If the value is greater than 100, the default value is 100.
        self.max_results = max_results
        # The pagination token. If there is a next page, this field has a return value. If this parameter returns data, a next page exists. Use the returned NextToken as a request parameter to obtain the next page of data. Repeat until the return value is Null, which indicates that all data has been retrieved.
        self.next_token = next_token
        # The resource ARN. You can specify multiple resource ARNs separated by commas (,).
        self.resource_arn = resource_arn
        # The resource category ID. You can specify multiple resource category IDs separated by commas (,).
        self.resource_category_id = resource_category_id
        # The resource ID. For example, if the resource to query is an instance, this parameter can be understood as the InstanceId.
        self.resource_id = resource_id
        # The list of resource owner IDs. This parameter is used in cross-account scenarios. If left empty, data of the current account is retrieved by default.
        self.resource_owner_ids_shrink = resource_owner_ids_shrink
        # The resource region ID.
        self.resource_region_id = resource_region_id
        # The resource type.
        self.resource_type = resource_type
        # The sort field.
        self.sort_by = sort_by
        # The sort order. Valid values: ASC (ascending) and DESC (descending).
        self.sort_order = sort_order
        # The storage class.
        self.storage_class = storage_class

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_redundancy_type is not None:
            result['DataRedundancyType'] = self.data_redundancy_type

        if self.failed_rule_template is not None:
            result['FailedRuleTemplate'] = self.failed_rule_template

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        if self.resource_category_id is not None:
            result['ResourceCategoryId'] = self.resource_category_id

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_owner_ids_shrink is not None:
            result['ResourceOwnerIds'] = self.resource_owner_ids_shrink

        if self.resource_region_id is not None:
            result['ResourceRegionId'] = self.resource_region_id

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        if self.storage_class is not None:
            result['StorageClass'] = self.storage_class

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataRedundancyType') is not None:
            self.data_redundancy_type = m.get('DataRedundancyType')

        if m.get('FailedRuleTemplate') is not None:
            self.failed_rule_template = m.get('FailedRuleTemplate')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        if m.get('ResourceCategoryId') is not None:
            self.resource_category_id = m.get('ResourceCategoryId')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceOwnerIds') is not None:
            self.resource_owner_ids_shrink = m.get('ResourceOwnerIds')

        if m.get('ResourceRegionId') is not None:
            self.resource_region_id = m.get('ResourceRegionId')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        if m.get('StorageClass') is not None:
            self.storage_class = m.get('StorageClass')

        return self

