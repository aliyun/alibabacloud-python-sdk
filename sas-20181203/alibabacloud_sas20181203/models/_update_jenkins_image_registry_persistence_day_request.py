# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateJenkinsImageRegistryPersistenceDayRequest(DaraModel):
    def __init__(
        self,
        persistence_day: int = None,
        registry_id: int = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
    ):
        # The retention period. Unit: days.
        self.persistence_day = persistence_day
        # The ID of the image repository.
        # >You can call the [PageImageRegistry](~~PageImageRegistry~~) operation to obtain this parameter.
        self.registry_id = registry_id
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address.
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.persistence_day is not None:
            result['PersistenceDay'] = self.persistence_day

        if self.registry_id is not None:
            result['RegistryId'] = self.registry_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PersistenceDay') is not None:
            self.persistence_day = m.get('PersistenceDay')

        if m.get('RegistryId') is not None:
            self.registry_id = m.get('RegistryId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

