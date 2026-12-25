# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFileDetectReportRequest(DaraModel):
    def __init__(
        self,
        event_id: int = None,
        field: str = None,
        file_hash: str = None,
        lang: str = None,
        resource_directory_account_id: int = None,
        source_type: str = None,
    ):
        # The ID of the event associated with the detected file. You must specify at least one of the EventId and FileHash parameters.
        self.event_id = event_id
        # The fields to query. You can specify multiple values separated by commas.
        # 
        # Valid values:
        # 
        # - **ThreatTypes**: the type of the threat intelligence event.
        # 
        # - **Intelligences**: the threat intelligence event.
        # 
        # - **ThreatLevel**: the threat intelligence level.
        # 
        # - **Basic**: the basic information of the report, such as the scan result.
        # 
        # - **Sandbox**: the detailed detection report of the cloud sandbox.
        # 
        # Note: The preceding values may not be accepted when SourceType is set to object_scan. Verify the available values by calling the operation without the Field parameter, or contact the product team to confirm the valid values.
        self.field = field
        # The hash value of the file to be detected. You must specify at least one of the EventId and FileHash parameters.
        self.file_hash = file_hash
        # The language of the request and response. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        self.resource_directory_account_id = resource_directory_account_id
        # The type of the data source. Valid values:
        # - **machine**: alerts for hosts.
        # - **object_scan**: alerts for file detection.
        self.source_type = source_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.field is not None:
            result['Field'] = self.field

        if self.file_hash is not None:
            result['FileHash'] = self.file_hash

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('FileHash') is not None:
            self.file_hash = m.get('FileHash')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        return self

