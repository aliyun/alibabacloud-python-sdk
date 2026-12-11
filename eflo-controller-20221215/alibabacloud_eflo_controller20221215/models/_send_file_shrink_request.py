# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendFileShrinkRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        content_type: str = None,
        description: str = None,
        file_group: str = None,
        file_mode: str = None,
        file_owner: str = None,
        name: str = None,
        node_id_list_shrink: str = None,
        overwrite: bool = None,
        target_dir: str = None,
        timeout: int = None,
    ):
        # The file content. The size of the file content cannot exceed 32 KB after Base64 encoding.
        # - If the ContentType parameter is set to PlainText, this field contains plain text.
        # - If the ContentType parameter is set to Base64, this field contains Base64-encoded text.
        # 
        # This parameter is required.
        self.content = content
        # The content type of the file. Valid values:
        # - PlainText: plain text.
        # - Base64: Base64-encoded text.
        # Default value: PlainText.
        self.content_type = content_type
        # The description. The description supports all character sets and can be up to 512 characters in length.
        self.description = description
        # The file group. This parameter takes effect only on Linux instances. Default value: root. The value can be up to 64 characters in length.
        # Note
        # When you use a different group, make sure that the group exists on the instance.
        self.file_group = file_group
        # The file permissions. This parameter takes effect only on Linux instances. The setting method is the same as that of the chmod command.
        # Default value: 0644, which indicates that the owner has read and write permissions, and the group and others have read-only permissions.
        self.file_mode = file_mode
        # The file owner. This parameter takes effect only on Linux instances. Default value: root.
        self.file_owner = file_owner
        # The file name. The name supports all character sets and can be up to 255 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The list of node IDs. The node IDs must belong to created Lingjun nodes. You can call the ListClusterNodes or ListFreeNodes operation to query the node IDs.
        # 
        # This parameter is required.
        self.node_id_list_shrink = node_id_list_shrink
        # Specifies whether to overwrite the file if a file with the same name already exists in the target directory. Valid values:
        # - true: Overwrites the file.
        # - false: Does not overwrite the file.
        # Default value: false.
        self.overwrite = overwrite
        # The target folder on the Lingjun nodes to which the file is delivered. If the folder does not exist, automatic creation is performed.
        # 
        # This parameter is required.
        self.target_dir = target_dir
        # The timeout period for delivering the file. Unit: seconds.
        # - A timeout occurs if the file cannot be delivered due to process issues, missing modules, or a missing Cloud Assistant Agent.
        # - If the specified timeout period is less than 10 seconds, the system automatically sets it to 10 seconds to ensure successful delivery.
        # Default value: 60.
        self.timeout = timeout

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.content_type is not None:
            result['ContentType'] = self.content_type

        if self.description is not None:
            result['Description'] = self.description

        if self.file_group is not None:
            result['FileGroup'] = self.file_group

        if self.file_mode is not None:
            result['FileMode'] = self.file_mode

        if self.file_owner is not None:
            result['FileOwner'] = self.file_owner

        if self.name is not None:
            result['Name'] = self.name

        if self.node_id_list_shrink is not None:
            result['NodeIdList'] = self.node_id_list_shrink

        if self.overwrite is not None:
            result['Overwrite'] = self.overwrite

        if self.target_dir is not None:
            result['TargetDir'] = self.target_dir

        if self.timeout is not None:
            result['Timeout'] = self.timeout

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('ContentType') is not None:
            self.content_type = m.get('ContentType')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FileGroup') is not None:
            self.file_group = m.get('FileGroup')

        if m.get('FileMode') is not None:
            self.file_mode = m.get('FileMode')

        if m.get('FileOwner') is not None:
            self.file_owner = m.get('FileOwner')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NodeIdList') is not None:
            self.node_id_list_shrink = m.get('NodeIdList')

        if m.get('Overwrite') is not None:
            self.overwrite = m.get('Overwrite')

        if m.get('TargetDir') is not None:
            self.target_dir = m.get('TargetDir')

        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')

        return self

