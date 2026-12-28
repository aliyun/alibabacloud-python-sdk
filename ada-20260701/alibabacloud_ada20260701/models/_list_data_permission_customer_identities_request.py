# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDataPermissionCustomerIdentitiesRequest(DaraModel):
    def __init__(
        self,
        connector_id: str = None,
        group_id: str = None,
        integration_id: str = None,
        keyword: str = None,
        mapping_status: str = None,
        max_results: int = None,
        next_token: str = None,
        user_source_id: str = None,
    ):
        # Specify either this parameter or IntegrationId.
        self.connector_id = connector_id
        # Optional. Filters by department or custom group. A value of __ungrouped__ indicates ungrouped.
        self.group_id = group_id
        # Specify either this parameter or ConnectorId.
        self.integration_id = integration_id
        # Optional. Performs a full text search by ADA ID, member name, DPI engine account, or business system user ID.
        self.keyword = keyword
        # Optional. Valid values: all (all members), mapped (bound members), and unmapped (unbound members).
        self.mapping_status = mapping_status
        # Minimum value: 1. Default value: 100. If the value exceeds 100, it is processed as 100. Explicitly passing 0 results in a parameter error.
        self.max_results = max_results
        # Do not pass this parameter for the first request. For subsequent requests, pass the value returned from the previous page and keep the filter conditions consistent. An empty string indicates the last page.
        self.next_token = next_token
        # Optional. Specifies the business user table used to view the binding status.
        self.user_source_id = user_source_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connector_id is not None:
            result['ConnectorId'] = self.connector_id

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.integration_id is not None:
            result['IntegrationId'] = self.integration_id

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.mapping_status is not None:
            result['MappingStatus'] = self.mapping_status

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.user_source_id is not None:
            result['UserSourceId'] = self.user_source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectorId') is not None:
            self.connector_id = m.get('ConnectorId')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MappingStatus') is not None:
            self.mapping_status = m.get('MappingStatus')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('UserSourceId') is not None:
            self.user_source_id = m.get('UserSourceId')

        return self

