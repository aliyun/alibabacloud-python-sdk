# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIncidentInvestigationsRequest(DaraModel):
    def __init__(
        self,
        incident_uuid: str = None,
        lang: str = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        role_for: int = None,
    ):
        # The unique identifier of the incident. You can obtain this value from the response of the ListIncidents operation.
        self.incident_uuid = incident_uuid
        # The language of the returned message. Valid values: zh: Chinese. en: English. Explicitly specify this parameter.
        self.lang = lang
        # The reserved maximum number of records to return in a single query. The current query returns a maximum of 100 records. You can omit this parameter.
        self.max_results = max_results
        # The reserved pagination token. The current query does not support using this token to retrieve the next page. You can omit this parameter.
        self.next_token = next_token
        # The reserved page number parameter. Default value: 1. The current query does not paginate by page number. You can omit this parameter.
        self.page_number = page_number
        # The reserved number of records per page. Default value: 100. Maximum value: 100. The current query does not adjust the number of returned records based on this parameter. You can omit this parameter.
        self.page_size = page_size
        # The region where the data management center of Cloud Threat Detection and Response (CTDR) is located. Use cn-hangzhou for the Chinese mainland and ap-southeast-1 for regions outside the Chinese mainland.
        self.region_id = region_id
        # The UID of the member accounts specified when the administrator switches to the member accounts view.
        self.role_for = role_for

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.incident_uuid is not None:
            result['IncidentUuid'] = self.incident_uuid

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IncidentUuid') is not None:
            self.incident_uuid = m.get('IncidentUuid')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        return self

