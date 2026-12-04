# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetKnowledgeBaseConfigurationResponseBody(DaraModel):
    def __init__(
        self,
        change_record_enabled: bool = None,
        code: str = None,
        directory_id: str = None,
        message: str = None,
        oo_visibility_mode: str = None,
        operating_object_names: List[str] = None,
        request_id: str = None,
    ):
        # Specifies whether to enable the AI version summary for subsequent content updates. If this parameter was not configured historically, false is returned.
        self.change_record_enabled = change_record_enabled
        # The business status code. A value of 200 indicates success. If the call fails, a specific business error code is returned.
        self.code = code
        # The business ID of the root directory for the enterprise knowledge base. Subsequent configuration operations use this ID.
        self.directory_id = directory_id
        # The response message. The value is success if the call is successful. If the call fails, this parameter describes the cause of the error.
        self.message = message
        # The digital employee association mode. A value of ALL indicates that the knowledge base is visible to all digital employees. A value of SPECIFIED indicates that the knowledge base is associated based on an explicit list. If ALL was not explicitly configured historically, SPECIFIED is returned. You cannot infer the mode solely based on whether the list is empty.
        self.oo_visibility_mode = oo_visibility_mode
        # The internal names of the explicitly associated digital employees. The names are deduplicated and sorted. If the mode is ALL, an empty array is returned. If the mode is SPECIFIED, an empty array indicates that no employees are associated.
        self.operating_object_names = operating_object_names
        # The request tracking ID. You can use this ID to troubleshoot issues related to this call.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.change_record_enabled is not None:
            result['changeRecordEnabled'] = self.change_record_enabled

        if self.code is not None:
            result['code'] = self.code

        if self.directory_id is not None:
            result['directoryId'] = self.directory_id

        if self.message is not None:
            result['message'] = self.message

        if self.oo_visibility_mode is not None:
            result['ooVisibilityMode'] = self.oo_visibility_mode

        if self.operating_object_names is not None:
            result['operatingObjectNames'] = self.operating_object_names

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('changeRecordEnabled') is not None:
            self.change_record_enabled = m.get('changeRecordEnabled')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('directoryId') is not None:
            self.directory_id = m.get('directoryId')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('ooVisibilityMode') is not None:
            self.oo_visibility_mode = m.get('ooVisibilityMode')

        if m.get('operatingObjectNames') is not None:
            self.operating_object_names = m.get('operatingObjectNames')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

