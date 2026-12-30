# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAssumableCloudAccountRolesRequest(DaraModel):
    def __init__(
        self,
        include_permission_template_roles: bool = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Specifies whether to also query roles authorized through permission templates. Default value: false, which means only directly authorized roles are queried. If set to true, the results of both authorization methods are merged, deduplicated by role ID, and paginated. The same setting must be used for each page turn.
        self.include_permission_template_roles = include_permission_template_roles
        # The maximum number of roles to return per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The pagination token. Do not pass this parameter in the first query. For subsequent requests, pass the nextToken returned from the previous page as is. Do not pass this parameter when switching the query mode.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.include_permission_template_roles is not None:
            result['includePermissionTemplateRoles'] = self.include_permission_template_roles

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('includePermissionTemplateRoles') is not None:
            self.include_permission_template_roles = m.get('includePermissionTemplateRoles')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

