# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIncidentTimelinesRequest(DaraModel):
    def __init__(
        self,
        change_type: str = None,
        end_time: int = None,
        incident_uuid: str = None,
        max_results: int = None,
        next_token: str = None,
        operator: str = None,
        start_time: int = None,
        title: str = None,
        type: str = None,
        workspace: str = None,
    ):
        # Filters the timeline by the change type. Valid values:
        # 
        # - IncidentCreation: Creates an incident.
        # - EventAssociation: Associates an event.
        # - IncidentAcknowledgement: Acknowledges an incident.
        # - IncidentResolution: Resolves an incident.
        # - IncidentEscalation: Escalates an incident.
        # - NotificationSuppression: Suppresses notifications.
        # - IncidentReassignment: Reassigns the handler of an incident.
        # - NoteCreation: Adds a note.
        # - SeverityChange: Changes the severity level.
        # - IncidentReopen: Reopens an incident.
        # - IncidentClosure: Closes an incident.
        self.change_type = change_type
        # The end time of the query time range. The time is a UNIX timestamp in milliseconds and is inclusive. If you omit this parameter, the current server time is used. The maximum query time span is 30 days.
        self.end_time = end_time
        # The unique UUID of the incident.
        self.incident_uuid = incident_uuid
        # The maximum number of results to return.
        self.max_results = max_results
        # The pagination token. You can omit this parameter when you query the first page. To query the next page, pass the nextToken value from the previous response.
        self.next_token = next_token
        # Filters the timeline by the contact ID of the operator.
        self.operator = operator
        # The start time of the query time range. The time is a UNIX timestamp in milliseconds and is inclusive. If you omit this parameter, the start time is 30 days before the end time.
        self.start_time = start_time
        # Filters the timeline by the title of the record. Specify the text included in the title.
        self.title = title
        # Filters the timeline by the operation source. A value of sys indicates a system operation, and a value of user indicates a user operation.
        self.type = type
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
        if self.change_type is not None:
            result['changeType'] = self.change_type

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.incident_uuid is not None:
            result['incidentUuid'] = self.incident_uuid

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.operator is not None:
            result['operator'] = self.operator

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.title is not None:
            result['title'] = self.title

        if self.type is not None:
            result['type'] = self.type

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('changeType') is not None:
            self.change_type = m.get('changeType')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('incidentUuid') is not None:
            self.incident_uuid = m.get('incidentUuid')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('operator') is not None:
            self.operator = m.get('operator')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

