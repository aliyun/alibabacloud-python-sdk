# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIncidentEventsRequest(DaraModel):
    def __init__(
        self,
        array_index: str = None,
        dimension: str = None,
        end_time: int = None,
        group_by: str = None,
        incident_uuid: str = None,
        labels: str = None,
        max_results: int = None,
        next_token: str = None,
        resource_domain: str = None,
        resource_entity_id: str = None,
        resource_entity_type: str = None,
        resource_props: str = None,
        resource_tags: str = None,
        severity: str = None,
        start_time: int = None,
        status: int = None,
        text_index: str = None,
        title: str = None,
        workspace: str = None,
    ):
        # The array index used for filtering.
        self.array_index = array_index
        # The dimension. Valid values: 1 (bill ID), 2 (order number), 3 (approval ticket), and 4 (invoice title).
        self.dimension = dimension
        # The end time of the query time range, inclusive. Use a UNIX timestamp in milliseconds. The maximum time span between the start time and end time is 30 days.
        self.end_time = end_time
        # The field path.
        self.group_by = group_by
        # The UUID of the associated incident used for filtering.
        self.incident_uuid = incident_uuid
        # Filters resources by labels. The available labels are described as follows:
        # - metricCategory: the description of the metric category.
        # - alertEnable: specifies whether to enable alerting.
        # - alertUnit: the recommended alert unit.
        # - unitFactor: the unit conversion factor.
        # - minAlertPeriod: the minimum alert period.
        # - productCategory: the product category.
        self.labels = labels
        # The maximum number of results to return. The maximum value is 200.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The resource domain name.
        self.resource_domain = resource_domain
        # The resource entity ID.
        self.resource_entity_id = resource_entity_id
        # The resource entity type.
        self.resource_entity_type = resource_entity_type
        # The resource property conditions.
        self.resource_props = resource_props
        # The resource tags.
        self.resource_tags = resource_tags
        # The severity level.
        self.severity = severity
        # The start time of the query time range, inclusive. Use a UNIX timestamp in milliseconds.
        self.start_time = start_time
        # Filters events by status. Valid values: `1` (alert event), `2` (one-time event), and `100` (alert recovery event).
        self.status = status
        # The text index used for filtering.
        self.text_index = text_index
        # The session title.
        self.title = title
        # The workspace ID.
        # 
        # This parameter is required.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.array_index is not None:
            result['arrayIndex'] = self.array_index

        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.group_by is not None:
            result['groupBy'] = self.group_by

        if self.incident_uuid is not None:
            result['incidentUuid'] = self.incident_uuid

        if self.labels is not None:
            result['labels'] = self.labels

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.resource_domain is not None:
            result['resourceDomain'] = self.resource_domain

        if self.resource_entity_id is not None:
            result['resourceEntityId'] = self.resource_entity_id

        if self.resource_entity_type is not None:
            result['resourceEntityType'] = self.resource_entity_type

        if self.resource_props is not None:
            result['resourceProps'] = self.resource_props

        if self.resource_tags is not None:
            result['resourceTags'] = self.resource_tags

        if self.severity is not None:
            result['severity'] = self.severity

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.status is not None:
            result['status'] = self.status

        if self.text_index is not None:
            result['textIndex'] = self.text_index

        if self.title is not None:
            result['title'] = self.title

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('arrayIndex') is not None:
            self.array_index = m.get('arrayIndex')

        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('groupBy') is not None:
            self.group_by = m.get('groupBy')

        if m.get('incidentUuid') is not None:
            self.incident_uuid = m.get('incidentUuid')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('resourceDomain') is not None:
            self.resource_domain = m.get('resourceDomain')

        if m.get('resourceEntityId') is not None:
            self.resource_entity_id = m.get('resourceEntityId')

        if m.get('resourceEntityType') is not None:
            self.resource_entity_type = m.get('resourceEntityType')

        if m.get('resourceProps') is not None:
            self.resource_props = m.get('resourceProps')

        if m.get('resourceTags') is not None:
            self.resource_tags = m.get('resourceTags')

        if m.get('severity') is not None:
            self.severity = m.get('severity')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('textIndex') is not None:
            self.text_index = m.get('textIndex')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

