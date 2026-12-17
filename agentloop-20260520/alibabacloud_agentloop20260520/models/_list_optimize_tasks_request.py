# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListOptimizeTasksRequest(DaraModel):
    def __init__(
        self,
        has_active_run: bool = None,
        max_results: int = None,
        name_prefix: str = None,
        next_token: str = None,
        status: str = None,
        type: str = None,
    ):
        # Specifies whether to query only tasks with active runs. If you set this parameter to true, only optimization tasks with queued or running instances are returned, including instances that are being published or automatically applied. If this parameter is omitted, tasks are not filtered by run status. The value false is not supported.
        self.has_active_run = has_active_run
        # The maximum number of entries to return. Default value: 20. Maximum value: 100.
        self.max_results = max_results
        # The prefix of the task name used for exact match. The match is case-sensitive and supports up to 128 characters. Underscores and percent signs are matched as literal characters. If this parameter is omitted, no filtering is applied.
        self.name_prefix = name_prefix
        # The pagination token.
        self.next_token = next_token
        # The task status used to filter results.
        self.status = status
        # The task type used to filter results.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_active_run is not None:
            result['hasActiveRun'] = self.has_active_run

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.name_prefix is not None:
            result['namePrefix'] = self.name_prefix

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasActiveRun') is not None:
            self.has_active_run = m.get('hasActiveRun')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('namePrefix') is not None:
            self.name_prefix = m.get('namePrefix')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

