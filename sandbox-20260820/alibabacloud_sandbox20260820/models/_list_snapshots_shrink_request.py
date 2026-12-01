# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSnapshotsShrinkRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        name: str = None,
        next_token: str = None,
        resource_group_id: str = None,
        resource_tags_shrink: str = None,
        sandbox_id: str = None,
        team_id: str = None,
    ):
        # The maximum number of entries to return per page. Default value: 20. Maximum value: 100.
        self.max_results = max_results
        # The snapshot name filter. The matching rules are the same as the name parameter of the E2B list API, which is applied as a post-query filter.
        self.name = name
        # The pagination cursor. Omit this parameter for the first query. For subsequent queries, use the nextToken returned from the previous page.
        self.next_token = next_token
        # The resource group ID. This parameter is active only when teamID is also specified. It performs an exact match on the resource group projection written during creation.
        self.resource_group_id = resource_group_id
        # The resource tag filter conditions. Pass a single JSON array string to match user tag keys and values.
        self.resource_tags_shrink = resource_tags_shrink
        # The source sandbox ID. Performs an exact match on the source sandbox from which the snapshot was created.
        self.sandbox_id = sandbox_id
        # The team ID. If specified, only snapshots under this team are returned. If omitted, snapshots are listed within the account scope.
        self.team_id = team_id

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

        if self.resource_group_id is not None:
            result['resourceGroupID'] = self.resource_group_id

        if self.resource_tags_shrink is not None:
            result['resourceTags'] = self.resource_tags_shrink

        if self.sandbox_id is not None:
            result['sandboxID'] = self.sandbox_id

        if self.team_id is not None:
            result['teamID'] = self.team_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('resourceGroupID') is not None:
            self.resource_group_id = m.get('resourceGroupID')

        if m.get('resourceTags') is not None:
            self.resource_tags_shrink = m.get('resourceTags')

        if m.get('sandboxID') is not None:
            self.sandbox_id = m.get('sandboxID')

        if m.get('teamID') is not None:
            self.team_id = m.get('teamID')

        return self

