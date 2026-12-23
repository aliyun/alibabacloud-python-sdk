# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class RunPipelineRequest(DaraModel):
    def __init__(
        self,
        backfill: main_models.RunPipelineRequestBackfill = None,
        from_time: int = None,
        output: main_models.RunPipelineRequestOutput = None,
        to_time: int = None,
    ):
        # The backfill configuration. If provided, you must specify a start time and an end time, with a maximum span of 30 days. If omitted, the standard run semantics apply.
        self.backfill = backfill
        # The start time of the data processing window in UNIX seconds. This parameter is required for SQL pipelines and time window-based WorkItem sources. It can be omitted for checkpoint-based WorkItem sources such as Dataset and Logstore Pull.
        self.from_time = from_time
        # The output control settings. SQL pipelines support overriding these settings. WorkItem pipelines use the saved sink configurations and must keep the default values.
        self.output = output
        # The end time of the data processing window in UNIX seconds. This parameter must be provided together with fromTime and must be greater than fromTime when a time window is applicable. It can be omitted for checkpoint-based WorkItem sources.
        self.to_time = to_time

    def validate(self):
        if self.backfill:
            self.backfill.validate()
        if self.output:
            self.output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backfill is not None:
            result['backfill'] = self.backfill.to_map()

        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.output is not None:
            result['output'] = self.output.to_map()

        if self.to_time is not None:
            result['toTime'] = self.to_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backfill') is not None:
            temp_model = main_models.RunPipelineRequestBackfill()
            self.backfill = temp_model.from_map(m.get('backfill'))

        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('output') is not None:
            temp_model = main_models.RunPipelineRequestOutput()
            self.output = temp_model.from_map(m.get('output'))

        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')

        return self

class RunPipelineRequestOutput(DaraModel):
    def __init__(
        self,
        dataset: bool = None,
        inline: bool = None,
    ):
        # Specifies whether to write data to the destination dataset. Default value: true.
        self.dataset = dataset
        # Specifies whether to return inline results in the response. Default value: false.
        self.inline = inline

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset is not None:
            result['dataset'] = self.dataset

        if self.inline is not None:
            result['inline'] = self.inline

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataset') is not None:
            self.dataset = m.get('dataset')

        if m.get('inline') is not None:
            self.inline = m.get('inline')

        return self

class RunPipelineRequestBackfill(DaraModel):
    def __init__(
        self,
        backfill_id: str = None,
        client_token: str = None,
        expected_version: int = None,
        key_columns: List[str] = None,
        on_conflict: str = None,
    ):
        # The UUID v4 for this confirmation, shared across all windows.
        self.backfill_id = backfill_id
        # The UUID v4 for single-window submission, which remains unchanged during network retries.
        self.client_token = client_token
        # The saved pipeline version confirmed by the user.
        self.expected_version = expected_version
        # The business key columns used to match the original table. You must select at least one column. Records are considered identical only if the values of all selected columns are the same.
        self.key_columns = key_columns
        # The conflict resolution policy for business keys. Valid values:
        # - SkipExisting: Skips existing records.
        # - UpdateExisting: Updates only the changed writable columns when the business key uniquely matches.
        # Both policies insert missing records. Default value: SkipExisting. When overwriting, you must retain at least one updatable non-business key field.
        self.on_conflict = on_conflict

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backfill_id is not None:
            result['backfillId'] = self.backfill_id

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.expected_version is not None:
            result['expectedVersion'] = self.expected_version

        if self.key_columns is not None:
            result['keyColumns'] = self.key_columns

        if self.on_conflict is not None:
            result['onConflict'] = self.on_conflict

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backfillId') is not None:
            self.backfill_id = m.get('backfillId')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('expectedVersion') is not None:
            self.expected_version = m.get('expectedVersion')

        if m.get('keyColumns') is not None:
            self.key_columns = m.get('keyColumns')

        if m.get('onConflict') is not None:
            self.on_conflict = m.get('onConflict')

        return self

