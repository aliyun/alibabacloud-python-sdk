# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class DescribeAuditDataFreshnessResponseBody(DaraModel):
    def __init__(
        self,
        data_completeness: main_models.DescribeAuditDataFreshnessResponseBodyDataCompleteness = None,
        last_checked_time: str = None,
        last_successful_ingestion_time: str = None,
        request_id: str = None,
    ):
        # The data integrity information.
        self.data_completeness = data_completeness
        # The time of the last check.
        self.last_checked_time = last_checked_time
        # The time of the last successful data lake ingestion.
        self.last_successful_ingestion_time = last_successful_ingestion_time
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data_completeness:
            self.data_completeness.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_completeness is not None:
            result['DataCompleteness'] = self.data_completeness.to_map()

        if self.last_checked_time is not None:
            result['LastCheckedTime'] = self.last_checked_time

        if self.last_successful_ingestion_time is not None:
            result['LastSuccessfulIngestionTime'] = self.last_successful_ingestion_time

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataCompleteness') is not None:
            temp_model = main_models.DescribeAuditDataFreshnessResponseBodyDataCompleteness()
            self.data_completeness = temp_model.from_map(m.get('DataCompleteness'))

        if m.get('LastCheckedTime') is not None:
            self.last_checked_time = m.get('LastCheckedTime')

        if m.get('LastSuccessfulIngestionTime') is not None:
            self.last_successful_ingestion_time = m.get('LastSuccessfulIngestionTime')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeAuditDataFreshnessResponseBodyDataCompleteness(DaraModel):
    def __init__(
        self,
        complete_through: str = None,
        ingestion_lag_seconds: int = None,
        latest_event_time: str = None,
        status: str = None,
    ):
        # The data completeness end time.
        self.complete_through = complete_through
        # The data lake ingestion latency, in seconds.
        self.ingestion_lag_seconds = ingestion_lag_seconds
        # The latest event time.
        self.latest_event_time = latest_event_time
        # The completeness status.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.complete_through is not None:
            result['CompleteThrough'] = self.complete_through

        if self.ingestion_lag_seconds is not None:
            result['IngestionLagSeconds'] = self.ingestion_lag_seconds

        if self.latest_event_time is not None:
            result['LatestEventTime'] = self.latest_event_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompleteThrough') is not None:
            self.complete_through = m.get('CompleteThrough')

        if m.get('IngestionLagSeconds') is not None:
            self.ingestion_lag_seconds = m.get('IngestionLagSeconds')

        if m.get('LatestEventTime') is not None:
            self.latest_event_time = m.get('LatestEventTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

