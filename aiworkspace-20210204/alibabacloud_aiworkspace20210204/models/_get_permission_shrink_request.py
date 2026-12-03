# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetPermissionShrinkRequest(DaraModel):
    def __init__(
        self,
        accessibility: str = None,
        caller_access_key_id: str = None,
        caller_security_token: str = None,
        caller_type: str = None,
        caller_uid: str = None,
        creator: str = None,
        labels_shrink: str = None,
        option: str = None,
        resource: str = None,
        security_token: str = None,
    ):
        # The access type. Valid values:
        # 
        # - PUBLIC: All members of the current workspace can access the instance.
        # - PRIVATE: Only the creator can access the instance.
        self.accessibility = accessibility
        # The AccessKey ID of the caller.
        self.caller_access_key_id = caller_access_key_id
        # The security token of the caller.
        self.caller_security_token = caller_security_token
        # The type of the caller.
        self.caller_type = caller_type
        # The user ID of the caller.
        self.caller_uid = caller_uid
        # The Alibaba Cloud account UID of the creator of the workspace permission.
        self.creator = creator
        # The labels.
        self.labels_shrink = labels_shrink
        # The optional configurations. Separate multiple configurations with commas (,). Valid values:
        # - ResourceEmpty: The resource is empty. If Resource is not set, it is empty.
        # - DisableRam: RAM checks are not performed.
        self.option = option
        # The resource.
        self.resource = resource
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessibility is not None:
            result['Accessibility'] = self.accessibility

        if self.caller_access_key_id is not None:
            result['CallerAccessKeyId'] = self.caller_access_key_id

        if self.caller_security_token is not None:
            result['CallerSecurityToken'] = self.caller_security_token

        if self.caller_type is not None:
            result['CallerType'] = self.caller_type

        if self.caller_uid is not None:
            result['CallerUid'] = self.caller_uid

        if self.creator is not None:
            result['Creator'] = self.creator

        if self.labels_shrink is not None:
            result['Labels'] = self.labels_shrink

        if self.option is not None:
            result['Option'] = self.option

        if self.resource is not None:
            result['Resource'] = self.resource

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessibility') is not None:
            self.accessibility = m.get('Accessibility')

        if m.get('CallerAccessKeyId') is not None:
            self.caller_access_key_id = m.get('CallerAccessKeyId')

        if m.get('CallerSecurityToken') is not None:
            self.caller_security_token = m.get('CallerSecurityToken')

        if m.get('CallerType') is not None:
            self.caller_type = m.get('CallerType')

        if m.get('CallerUid') is not None:
            self.caller_uid = m.get('CallerUid')

        if m.get('Creator') is not None:
            self.creator = m.get('Creator')

        if m.get('Labels') is not None:
            self.labels_shrink = m.get('Labels')

        if m.get('Option') is not None:
            self.option = m.get('Option')

        if m.get('Resource') is not None:
            self.resource = m.get('Resource')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

