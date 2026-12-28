# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEndpointConnectorsRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        name: str = None,
        next_token: str = None,
        type: str = None,
        workspace: str = None,
    ):
        # The maximum number of endpoint connectors to return per page.
        self.max_results = max_results
        # The configuration name used to filter endpoint connectors.
        self.name = name
        # The pagination token used to retrieve the next page of results. The value is a string. To retrieve the next page, pass the nextToken returned in the previous response.
        self.next_token = next_token
        # The connector type used for filtering. Valid values: `model_service` (model service) and `agent_app` (agent application).
        self.type = type
        # The name of the workspace where the endpoint connectors are queried.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.name is not None:
            result['name'] = self.name

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.type is not None:
            result['type'] = self.type

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

