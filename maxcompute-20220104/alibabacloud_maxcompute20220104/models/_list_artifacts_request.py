# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListArtifactsRequest(DaraModel):
    def __init__(
        self,
        archived: bool = None,
        conversation_id: str = None,
        managed_only: bool = None,
        max_results: int = None,
        next_token: str = None,
        search: str = None,
        type: str = None,
    ):
        # The archive filter condition for managed dashboards. This parameter requires `managedOnly=true`. Set this parameter to `true` to query archived dashboards, or `false` to query unarchived dashboards. If you omit this parameter, dashboards in both states are returned.
        self.archived = archived
        # Filters the results by conversation ID. Only artifacts generated in the specified conversation are returned. If you leave this parameter empty, all artifacts for the current account are returned.
        self.conversation_id = conversation_id
        # Specifies whether to return only managed dashboards. Default value: `false`. If you set this parameter to `true`, you can use the `archived` parameter to filter dashboards by archive status.
        self.managed_only = managed_only
        # The maximum number of artifacts to return in the current request. Valid values: 1 to 200. Default value: 50.
        self.max_results = max_results
        # The pagination token. Leave this parameter empty for the first query. For subsequent queries, pass the nextToken value returned in the previous response. If the returned nextToken is empty, no more data is available.
        self.next_token = next_token
        # Queries records whose artifact titles contain the specified text. The text can be up to 200 characters in length. When you paginate through the results, use the same filter conditions as the first query.
        self.search = search
        # Filters the results by artifact type. Valid values: dataset, table, chart, dashboard, report, sql, python, maxframe, and udf. If you leave this parameter empty, artifacts of all types are returned.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.archived is not None:
            result['archived'] = self.archived

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.managed_only is not None:
            result['managedOnly'] = self.managed_only

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.search is not None:
            result['search'] = self.search

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('archived') is not None:
            self.archived = m.get('archived')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('managedOnly') is not None:
            self.managed_only = m.get('managedOnly')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('search') is not None:
            self.search = m.get('search')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

