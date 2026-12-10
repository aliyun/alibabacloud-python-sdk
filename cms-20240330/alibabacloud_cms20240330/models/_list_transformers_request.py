# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTransformersRequest(DaraModel):
    def __init__(
        self,
        direction: str = None,
        enable: bool = None,
        max_results: int = None,
        next_token: str = None,
        order_by: str = None,
        transformer_id: str = None,
        transformer_name: str = None,
        workspace: str = None,
    ):
        # The sort order of the returned versions. Valid values:
        # asc: Ascending order. 
        # desc: Descending order.
        self.direction = direction
        # Specifies whether the event transformer is enabled.
        self.enable = enable
        # The maximum number of results per page.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The field by which to sort the results.
        self.order_by = order_by
        # The ID of the event transformer.
        self.transformer_id = transformer_id
        # The name of the event transformer.
        self.transformer_name = transformer_name
        # The name of the workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['direction'] = self.direction

        if self.enable is not None:
            result['enable'] = self.enable

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.order_by is not None:
            result['orderBy'] = self.order_by

        if self.transformer_id is not None:
            result['transformerId'] = self.transformer_id

        if self.transformer_name is not None:
            result['transformerName'] = self.transformer_name

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('direction') is not None:
            self.direction = m.get('direction')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')

        if m.get('transformerId') is not None:
            self.transformer_id = m.get('transformerId')

        if m.get('transformerName') is not None:
            self.transformer_name = m.get('transformerName')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

