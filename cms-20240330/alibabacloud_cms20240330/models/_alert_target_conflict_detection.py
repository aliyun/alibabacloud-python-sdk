# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictDetection(DaraModel):
    def __init__(
        self,
        completed_at: str = None,
        detection_id: str = None,
        evaluated_count: int = None,
        failure: main_models.AlertTargetConflictFailure = None,
        phase: str = None,
        processed_rows: int = None,
        queued_at: str = None,
        read_completed_at: str = None,
        read_started_at: str = None,
        started_at: str = None,
        state: str = None,
    ):
        # The time when the detection succeeded or failed, in ISO 8601 format with time zone. This field is empty while the detection is running.
        self.completed_at = completed_at
        # The opaque identifier of the most recent detection. This is not a credential for querying arbitrary historical tasks.
        self.detection_id = detection_id
        # The number of evaluations. The same identity can be evaluated multiple times, so this value does not equal the final number of deduplicated objects.
        self.evaluated_count = evaluated_count
        # The sanitized failure description. When a failure occurs, a security code and a general description are returned. This does not include SQL statements, raw configurations, credentials, or parsed causes. This field can be empty for other states.
        self.failure = failure
        # The detection phase. Valid values:
        # - READ_AND_COMPARE: Read and compare.
        # - FINALIZE: Freeze results and summarize.
        # - PUBLISH: Atomic publishing.
        # This field can be empty when the detection is queued.
        self.phase = phase
        # The progress count of processed source rows. This is not the total number of independent objects and cannot be used to calculate an exact percentage.
        self.processed_rows = processed_rows
        # The time when the detection was persistently accepted, in ISO 8601 format with time zone. This does not indicate that reading has started.
        self.queued_at = queued_at
        # The time when reading was completed, in ISO 8601 format with time zone. This field is empty if reading is not completed.
        self.read_completed_at = read_completed_at
        # The time when reading started, in ISO 8601 format with time zone. This is not the account-wide consistency snapshot time.
        self.read_started_at = read_started_at
        # The time when the detection started, in ISO 8601 format with time zone. This field is empty if the detection has not started.
        self.started_at = started_at
        # The detection status. Valid values:
        # - QUEUED: Persistently accepted.
        # - RUNNING: Detection in progress.
        # - SUCCESS: Full detection and successful publishing. This does not indicate the absence of conflicts.
        # - FAILED: Detection failed. The previous successful result remains unchanged.
        self.state = state

    def validate(self):
        if self.failure:
            self.failure.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.completed_at is not None:
            result['completedAt'] = self.completed_at

        if self.detection_id is not None:
            result['detectionId'] = self.detection_id

        if self.evaluated_count is not None:
            result['evaluatedCount'] = self.evaluated_count

        if self.failure is not None:
            result['failure'] = self.failure.to_map()

        if self.phase is not None:
            result['phase'] = self.phase

        if self.processed_rows is not None:
            result['processedRows'] = self.processed_rows

        if self.queued_at is not None:
            result['queuedAt'] = self.queued_at

        if self.read_completed_at is not None:
            result['readCompletedAt'] = self.read_completed_at

        if self.read_started_at is not None:
            result['readStartedAt'] = self.read_started_at

        if self.started_at is not None:
            result['startedAt'] = self.started_at

        if self.state is not None:
            result['state'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('completedAt') is not None:
            self.completed_at = m.get('completedAt')

        if m.get('detectionId') is not None:
            self.detection_id = m.get('detectionId')

        if m.get('evaluatedCount') is not None:
            self.evaluated_count = m.get('evaluatedCount')

        if m.get('failure') is not None:
            temp_model = main_models.AlertTargetConflictFailure()
            self.failure = temp_model.from_map(m.get('failure'))

        if m.get('phase') is not None:
            self.phase = m.get('phase')

        if m.get('processedRows') is not None:
            self.processed_rows = m.get('processedRows')

        if m.get('queuedAt') is not None:
            self.queued_at = m.get('queuedAt')

        if m.get('readCompletedAt') is not None:
            self.read_completed_at = m.get('readCompletedAt')

        if m.get('readStartedAt') is not None:
            self.read_started_at = m.get('readStartedAt')

        if m.get('startedAt') is not None:
            self.started_at = m.get('startedAt')

        if m.get('state') is not None:
            self.state = m.get('state')

        return self

