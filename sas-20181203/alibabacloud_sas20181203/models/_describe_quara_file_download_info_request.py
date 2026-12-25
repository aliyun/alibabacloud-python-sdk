# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeQuaraFileDownloadInfoRequest(DaraModel):
    def __init__(
        self,
        from_: str = None,
        quara_file_id: int = None,
        resource_directory_account_id: int = None,
    ):
        # The source identifier of the request. Set the value to sas.
        self.from_ = from_
        # The ID of the quarantined file. If you do not specify this parameter, calling the RollbackSuspEventQuaraFile operation does not cancel the quarantine of the file in the quarantine box, which means the call does not take effect. You can call the [DescribeSuspEventQuaraFiles](~~DescribeSuspEventQuaraFiles~~) operation to obtain the ID of the quarantined file, which is the value of the Id parameter. The QuaraFileId parameter depends on the following prerequisites: (1) The Security Center agent is installed on the ECS instance and is online. (2) The agent detects a malicious file and generates a security alert. (3) The alert is quarantined by calling the HandleSecurityEvents operation with the OperationCode parameter set to quara. (4) The QuaraFileId is obtained by calling the DescribeSuspEventQuaraFiles operation. Note: This parameter is actually required. If it is not provided, the API returns error code -101 (400) with the message "The ID of the file to roll back is not provided."
        self.quara_file_id = quara_file_id
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['From'] = self.from_

        if self.quara_file_id is not None:
            result['QuaraFileId'] = self.quara_file_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('QuaraFileId') is not None:
            self.quara_file_id = m.get('QuaraFileId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

