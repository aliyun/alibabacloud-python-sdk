# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cloud_siem20241212 import models as main_models
from darabonba.model import DaraModel

class ListIncidentInvestigationsResponseBody(DaraModel):
    def __init__(
        self,
        incident_investigations: List[main_models.ListIncidentInvestigationsResponseBodyIncidentInvestigations] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of AI investigation records for the current incident.
        self.incident_investigations = incident_investigations
        # The reserved field for the number of entries per page. The current operation does not paginate based on this field, and the returned value may be empty.
        self.max_results = max_results
        # The reserved token for the next page. The current operation does not support pagination based on this token, and the returned value may be empty.
        self.next_token = next_token
        # The unique identifier of the request. You can use this ID to troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.incident_investigations:
            for v1 in self.incident_investigations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['IncidentInvestigations'] = []
        if self.incident_investigations is not None:
            for k1 in self.incident_investigations:
                result['IncidentInvestigations'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.incident_investigations = []
        if m.get('IncidentInvestigations') is not None:
            for k1 in m.get('IncidentInvestigations'):
                temp_model = main_models.ListIncidentInvestigationsResponseBodyIncidentInvestigations()
                self.incident_investigations.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListIncidentInvestigationsResponseBodyIncidentInvestigations(DaraModel):
    def __init__(
        self,
        incident_investigation_alert_name: str = None,
        incident_investigation_conclusion: str = None,
        incident_investigation_display_id: str = None,
        incident_investigation_end_time: int = None,
        incident_investigation_id: str = None,
        incident_investigation_start_time: int = None,
        incident_investigation_status: str = None,
        incident_investigation_summary: str = None,
        incident_uuid: str = None,
    ):
        # The name of the alert that triggered the current AI investigation.
        self.incident_investigation_alert_name = incident_investigation_alert_name
        # The evaluation conclusion provided by AI based on the investigation results.
        self.incident_investigation_conclusion = incident_investigation_conclusion
        # The display ID of the investigation report. You can pass this value as IncidentInvestigationDisplayId to the GetIncidentInvestigation operation to query the report details.
        self.incident_investigation_display_id = incident_investigation_display_id
        # The end time of the AI investigation. The value is a UNIX timestamp in seconds. If the execution end time is not recorded, the last update time of the investigation record is used. If neither is available, the value is empty.
        self.incident_investigation_end_time = incident_investigation_end_time
        # The unique identifier of the investigation report. You can pass this value as IncidentInvestigationId to the GetIncidentInvestigation operation to query the report details.
        self.incident_investigation_id = incident_investigation_id
        # The start time of the AI investigation. The value is a UNIX timestamp in seconds. If the execution start time is not recorded, the creation time of the investigation record is used. If neither is available, the value is empty.
        self.incident_investigation_start_time = incident_investigation_start_time
        # The evaluation category of the investigation report. Valid values: real_attack: real attack. blocked: blocked risk. false_positive: suspected false positive. insufficient_information_to_evaluate: insufficient information to evaluate.
        self.incident_investigation_status = incident_investigation_status
        # The summary of the investigation report, which outlines the incident clues and analysis results.
        self.incident_investigation_summary = incident_investigation_summary
        # The unique identifier of the incident to which the investigation record belongs.
        self.incident_uuid = incident_uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.incident_investigation_alert_name is not None:
            result['IncidentInvestigationAlertName'] = self.incident_investigation_alert_name

        if self.incident_investigation_conclusion is not None:
            result['IncidentInvestigationConclusion'] = self.incident_investigation_conclusion

        if self.incident_investigation_display_id is not None:
            result['IncidentInvestigationDisplayId'] = self.incident_investigation_display_id

        if self.incident_investigation_end_time is not None:
            result['IncidentInvestigationEndTime'] = self.incident_investigation_end_time

        if self.incident_investigation_id is not None:
            result['IncidentInvestigationId'] = self.incident_investigation_id

        if self.incident_investigation_start_time is not None:
            result['IncidentInvestigationStartTime'] = self.incident_investigation_start_time

        if self.incident_investigation_status is not None:
            result['IncidentInvestigationStatus'] = self.incident_investigation_status

        if self.incident_investigation_summary is not None:
            result['IncidentInvestigationSummary'] = self.incident_investigation_summary

        if self.incident_uuid is not None:
            result['IncidentUuid'] = self.incident_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IncidentInvestigationAlertName') is not None:
            self.incident_investigation_alert_name = m.get('IncidentInvestigationAlertName')

        if m.get('IncidentInvestigationConclusion') is not None:
            self.incident_investigation_conclusion = m.get('IncidentInvestigationConclusion')

        if m.get('IncidentInvestigationDisplayId') is not None:
            self.incident_investigation_display_id = m.get('IncidentInvestigationDisplayId')

        if m.get('IncidentInvestigationEndTime') is not None:
            self.incident_investigation_end_time = m.get('IncidentInvestigationEndTime')

        if m.get('IncidentInvestigationId') is not None:
            self.incident_investigation_id = m.get('IncidentInvestigationId')

        if m.get('IncidentInvestigationStartTime') is not None:
            self.incident_investigation_start_time = m.get('IncidentInvestigationStartTime')

        if m.get('IncidentInvestigationStatus') is not None:
            self.incident_investigation_status = m.get('IncidentInvestigationStatus')

        if m.get('IncidentInvestigationSummary') is not None:
            self.incident_investigation_summary = m.get('IncidentInvestigationSummary')

        if m.get('IncidentUuid') is not None:
            self.incident_uuid = m.get('IncidentUuid')

        return self

