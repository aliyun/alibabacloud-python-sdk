# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateBaselineCheckWhiteRecordRequest(DaraModel):
    def __init__(
        self,
        check_id: int = None,
        lang: str = None,
        reason: str = None,
        record_id: int = None,
        remove_container_uuids: List[str] = None,
        resource_directory_account_id: int = None,
        source: str = None,
        target_type: str = None,
    ):
        # The ID of the check item.
        # 
        # > You can call the [ListCheckItemWarningSummary](~~ListCheckItemWarningSummary~~) operation to obtain the check item ID.
        self.check_id = check_id
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The reason for adding the item to the whitelist.
        self.reason = reason
        # The ID of the whitelist record.
        self.record_id = record_id
        # The UUIDs of the assets whose container names need to be removed from the whitelist.
        self.remove_container_uuids = remove_container_uuids
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The data source. Valid values:
        # - **default**: Server
        # - **agentless**: agentless
        self.source = source
        # The type of the target to which the whitelist applies. Valid values:
        # - **all_instance**: All servers
        # - **instance**: Specified servers
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_id is not None:
            result['CheckId'] = self.check_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.reason is not None:
            result['Reason'] = self.reason

        if self.record_id is not None:
            result['RecordId'] = self.record_id

        if self.remove_container_uuids is not None:
            result['RemoveContainerUuids'] = self.remove_container_uuids

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source is not None:
            result['Source'] = self.source

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckId') is not None:
            self.check_id = m.get('CheckId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('RecordId') is not None:
            self.record_id = m.get('RecordId')

        if m.get('RemoveContainerUuids') is not None:
            self.remove_container_uuids = m.get('RemoveContainerUuids')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

