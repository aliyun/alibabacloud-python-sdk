# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIncidentsRequest(DaraModel):
    def __init__(
        self,
        array_index: str = None,
        end_time: int = None,
        max_results: int = None,
        next_token: str = None,
        operator: str = None,
        owner: str = None,
        participant: str = None,
        plan_id: str = None,
        related_incident_uuid: str = None,
        resource_domain: str = None,
        resource_entity_id: str = None,
        resource_entity_type: str = None,
        resource_props: str = None,
        resource_tags: str = None,
        root_cause_category: str = None,
        severity: str = None,
        solution: str = None,
        start_time: int = None,
        state: str = None,
        tags: str = None,
        text_index: str = None,
        title: str = None,
        workspace: str = None,
    ):
        # The array node index.
        self.array_index = array_index
        # The effective end time.
        self.end_time = end_time
        # The maximum number of results to return for the current request.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The comparison operator that determines how to match tag values.
        self.operator = operator
        # The memory owner.
        self.owner = owner
        # The account ID of the participant.
        self.participant = participant
        # The ID of the backup plan.
        self.plan_id = plan_id
        # The UUID of the associated incident.
        self.related_incident_uuid = related_incident_uuid
        # The resource product, such as ECS.
        self.resource_domain = resource_domain
        # The ID of the resource entity.
        self.resource_entity_id = resource_entity_id
        # The resource entity type.
        self.resource_entity_type = resource_entity_type
        # The list of resource properties.
        self.resource_props = resource_props
        # The resource tags.
        self.resource_tags = resource_tags
        # The root cause category.
        self.root_cause_category = root_cause_category
        # The severity level.
        self.severity = severity
        # The Solutions description.
        self.solution = solution
        # The effective start time.
        self.start_time = start_time
        # The collector state.
        self.state = state
        # The array of tags.
        self.tags = tags
        # The text node index.
        self.text_index = text_index
        # The session title.
        self.title = title
        # The name of the workspace.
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

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.operator is not None:
            result['operator'] = self.operator

        if self.owner is not None:
            result['owner'] = self.owner

        if self.participant is not None:
            result['participant'] = self.participant

        if self.plan_id is not None:
            result['planId'] = self.plan_id

        if self.related_incident_uuid is not None:
            result['relatedIncidentUuid'] = self.related_incident_uuid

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

        if self.root_cause_category is not None:
            result['rootCauseCategory'] = self.root_cause_category

        if self.severity is not None:
            result['severity'] = self.severity

        if self.solution is not None:
            result['solution'] = self.solution

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.state is not None:
            result['state'] = self.state

        if self.tags is not None:
            result['tags'] = self.tags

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

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('operator') is not None:
            self.operator = m.get('operator')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('participant') is not None:
            self.participant = m.get('participant')

        if m.get('planId') is not None:
            self.plan_id = m.get('planId')

        if m.get('relatedIncidentUuid') is not None:
            self.related_incident_uuid = m.get('relatedIncidentUuid')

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

        if m.get('rootCauseCategory') is not None:
            self.root_cause_category = m.get('rootCauseCategory')

        if m.get('severity') is not None:
            self.severity = m.get('severity')

        if m.get('solution') is not None:
            self.solution = m.get('solution')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('textIndex') is not None:
            self.text_index = m.get('textIndex')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

