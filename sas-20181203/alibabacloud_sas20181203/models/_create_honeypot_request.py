# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateHoneypotRequest(DaraModel):
    def __init__(
        self,
        honeypot_image_id: str = None,
        honeypot_image_name: str = None,
        honeypot_name: str = None,
        meta: str = None,
        node_id: str = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the honeypot image.
        # > You can obtain this value from the **HoneypotImageId** field returned by the [ListAvailableHoneypot](~~ListAvailableHoneypot~~) operation.
        # 
        # This parameter is required.
        self.honeypot_image_id = honeypot_image_id
        # The name of the honeypot image.
        # > You can obtain this value from the **HoneypotImageName** field returned by the [ListAvailableHoneypot](~~ListAvailableHoneypot~~) operation.
        # 
        # This parameter is required.
        self.honeypot_image_name = honeypot_image_name
        # The custom name of the honeypot.
        # 
        # This parameter is required.
        self.honeypot_name = honeypot_name
        # The custom configurations of the honeypot. The value is in JSON format and includes the following fields:
        # 
        # - **trojan_git**: the Git countermeasure. Valid values:
        #     -   **zip**: Git source code package
        #     -  **web**: .git folder leak
        #     -  **close**: shutdown
        # - **trojan_git_addr**: the endpoint for the Git countermeasure
        # - **trojan_git.zip**: the trojan package for the Git countermeasure
        # - **burp**: the Burp countermeasure. Valid values:
        #      - **open**: enabled
        #     - **close**: shutdown
        # - **portrait_option**: the tracing configuration. Valid values:
        #     - **false**: disabled
        #     - **true**: enabled
        self.meta = meta
        # The ID of the honeypot management node.
        # > You can call the [ListHoneypotNode](~~ListHoneypotNode~~) operation to obtain this value.
        # 
        # This parameter is required.
        self.node_id = node_id
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.honeypot_image_id is not None:
            result['HoneypotImageId'] = self.honeypot_image_id

        if self.honeypot_image_name is not None:
            result['HoneypotImageName'] = self.honeypot_image_name

        if self.honeypot_name is not None:
            result['HoneypotName'] = self.honeypot_name

        if self.meta is not None:
            result['Meta'] = self.meta

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HoneypotImageId') is not None:
            self.honeypot_image_id = m.get('HoneypotImageId')

        if m.get('HoneypotImageName') is not None:
            self.honeypot_image_name = m.get('HoneypotImageName')

        if m.get('HoneypotName') is not None:
            self.honeypot_name = m.get('HoneypotName')

        if m.get('Meta') is not None:
            self.meta = m.get('Meta')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

