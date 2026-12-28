# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UploadedHoneyPotFileRequest(DaraModel):
    def __init__(
        self,
        file_key: str = None,
        file_name: str = None,
        file_type: str = None,
        honeypot_image_name: str = None,
        lang: str = None,
        node_id: str = None,
        resource_directory_account_id: int = None,
        template_extra: str = None,
    ):
        # The FileKey used to upload the file.
        # > Format: HONEYPOT_FILE/{timestamp}_{custom file name}
        # 
        # You must obtain this value from GetHoneyPotUploadPolicyInfo by using the returned Data.Key. Do not construct this value based on the format. Obtain the upload policy first, use the policy to upload the file, and then call this operation to register the upload result.
        # 
        # This parameter is required.
        self.file_key = file_key
        # The name of the uploaded file.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The type of the file.
        # 
        # This parameter is required.
        self.file_type = file_type
        # The name of the honeypot image.
        # 
        # To obtain a valid value, call ListAvailableHoneypot and use the HoneypotImageName field in the response.
        # 
        # This parameter is required.
        self.honeypot_image_name = honeypot_image_name
        # The language type for sending requests and receiving messages. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The ID of the honeypot management node.
        # > Call the [ListHoneypotNode](~~ListHoneypotNode~~) operation to obtain this value.
        # Note: This parameter is actually required. If you do not specify this parameter, the API returns InvalidParam(400). Call ListHoneypotNode to obtain a valid NodeId.
        self.node_id = node_id
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The template prompt for the uploaded file.
        # 
        # This parameter is required.
        self.template_extra = template_extra

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_key is not None:
            result['FileKey'] = self.file_key

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.honeypot_image_name is not None:
            result['HoneypotImageName'] = self.honeypot_image_name

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.template_extra is not None:
            result['TemplateExtra'] = self.template_extra

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileKey') is not None:
            self.file_key = m.get('FileKey')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('HoneypotImageName') is not None:
            self.honeypot_image_name = m.get('HoneypotImageName')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TemplateExtra') is not None:
            self.template_extra = m.get('TemplateExtra')

        return self

