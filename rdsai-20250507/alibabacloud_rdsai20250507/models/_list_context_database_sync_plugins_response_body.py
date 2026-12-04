# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class ListContextDatabaseSyncPluginsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.ListContextDatabaseSyncPluginsResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code.
        self.code = code
        # The query results.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The returned message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListContextDatabaseSyncPluginsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListContextDatabaseSyncPluginsResponseBodyData(DaraModel):
    def __init__(
        self,
        authorization: str = None,
        display_name: str = None,
        icon: str = None,
        id: str = None,
        kind: str = None,
        source_config: str = None,
        user_egress_allowlist: bool = None,
        user_source_domain: bool = None,
        version: str = None,
    ):
        # The authorization method.
        self.authorization = authorization
        # The display name.
        self.display_name = display_name
        # The icon.
        self.icon = icon
        # The plugin ID.
        self.id = id
        # The plugin type. This operation returns only source plugins.
        self.kind = kind
        # The datasource config template. It is a JSON string and its structure varies depending on the plugin.
        self.source_config = source_config
        # Specifies whether the plugin allows users to append an egress allowlist (EgressAllowlist) for the connection. If this parameter is set to true, you can submit this field when creating or updating a connection. If this parameter is set to false or not returned, submitting this field returns a 400 egress_allowlist_not_supported error.
        self.user_egress_allowlist = user_egress_allowlist
        # Specifies whether the plugin requires users to specify an instance address (SourceDomain) for the connection. If this parameter is set to true, you must provide SourceDomain when creating a connection. If this parameter is set to false or not returned, submitting this field returns a 400 source_domain_not_supported error.
        self.user_source_domain = user_source_domain
        # The version.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization is not None:
            result['Authorization'] = self.authorization

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.icon is not None:
            result['Icon'] = self.icon

        if self.id is not None:
            result['Id'] = self.id

        if self.kind is not None:
            result['Kind'] = self.kind

        if self.source_config is not None:
            result['SourceConfig'] = self.source_config

        if self.user_egress_allowlist is not None:
            result['UserEgressAllowlist'] = self.user_egress_allowlist

        if self.user_source_domain is not None:
            result['UserSourceDomain'] = self.user_source_domain

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Authorization') is not None:
            self.authorization = m.get('Authorization')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Icon') is not None:
            self.icon = m.get('Icon')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Kind') is not None:
            self.kind = m.get('Kind')

        if m.get('SourceConfig') is not None:
            self.source_config = m.get('SourceConfig')

        if m.get('UserEgressAllowlist') is not None:
            self.user_egress_allowlist = m.get('UserEgressAllowlist')

        if m.get('UserSourceDomain') is not None:
            self.user_source_domain = m.get('UserSourceDomain')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

