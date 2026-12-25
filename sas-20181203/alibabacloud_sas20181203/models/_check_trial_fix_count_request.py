# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CheckTrialFixCountRequest(DaraModel):
    def __init__(
        self,
        info: str = None,
        resource_directory_account_id: int = None,
        type: str = None,
        uuids: List[str] = None,
        vul_names: List[str] = None,
    ):
        # The information about the vulnerability to be handled. This parameter is in JSON format and includes the following fields:
        # 
        # - **name**: The name of the vulnerability.
        # - **uuid**: The UUID of the server where the vulnerability exists.
        # - **tag**: The tag of the vulnerability. Valid values:
        #     - **oval**: Linux software vulnerability
        #     - **system**: Windows system vulnerability
        #     - **cms**: Web-CMS vulnerability
        # 
        # > Pass this parameter by using Info or by using a combination of VulNames and Uuids.
        self.info = info
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The type of the vulnerability to be fixed. Valid values:
        # 
        # - **cve**: Linux vulnerability
        # - **sys**: Windows vulnerability
        # - **cms**: Web-CMS vulnerability
        # 
        # This parameter is required.
        self.type = type
        # The list of server UUIDs.
        self.uuids = uuids
        # The collection of vulnerability names.
        self.vul_names = vul_names

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.info is not None:
            result['Info'] = self.info

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        if self.vul_names is not None:
            result['VulNames'] = self.vul_names

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Info') is not None:
            self.info = m.get('Info')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        if m.get('VulNames') is not None:
            self.vul_names = m.get('VulNames')

        return self

