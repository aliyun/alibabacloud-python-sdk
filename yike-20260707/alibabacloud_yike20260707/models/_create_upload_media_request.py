# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUploadMediaRequest(DaraModel):
    def __init__(
        self,
        biz_config: str = None,
        credential_type: str = None,
        entity_id: str = None,
        file_info: str = None,
        media_id: str = None,
        media_meta_data: str = None,
        overwrite: bool = None,
        project_id: str = None,
        storage_location: str = None,
        user_data: str = None,
    ):
        # The **business configuration JSON**, which includes ProductionId and FolderId.
        self.biz_config = biz_config
        # The upload credential type. Valid values:
        # - STS_TOKEN: Default value. Used for direct upload by using the OSS SDK.
        # - POST_POLICY: Used for form-based upload.
        # - PRESIGNED_URL: Used for pre-signed PUT upload.
        # - UPLOAD_TICKET: Ticket mode. The actual credential is issued only when the ticket is exchanged.
        self.credential_type = credential_type
        # The entity ID. Default value: AiSaasMediaAsset. You can ignore this parameter for general calls.
        self.entity_id = entity_id
        # The file information, formatted as a JSON string. This parameter is required when creating a new media asset. The Type field is required and valid values are video, audio, and image. Optional fields include Name (file name), Ext (file name extension without the dot), and Size (file size in bytes). This parameter can be omitted when overwriting an existing media asset (Overwrite=true). If omitted, the original media asset type and source file name extension are used.
        self.file_info = file_info
        # The ID of the existing media asset. This parameter is required when Overwrite is set to true for overwriting an existing media asset. When CredentialType is set to UPLOAD_TICKET, this parameter indicates a ticket exchange. Do not specify this parameter in other credential modes.
        self.media_id = media_id
        # The media metadata, formatted as a JSON string. This parameter is required when creating a new media asset. It can include the following fields: Title (title, defaults to FileInfo.Name if not specified), Description, CateId (category ID), Tags (comma-separated), BusinessType (falls back to general for invalid values), CoverURL, DynamicMetaData (JSON string, such as ProductionId), ReferenceId (external reference ID), and RegisterConfig (object containing SearchLibName to specify the search library). This parameter can be omitted when overwriting an existing media asset.
        self.media_meta_data = media_meta_data
        # Specifies whether to overwrite the existing media asset. Default value: false. If this parameter is set to true, MediaId is required. The original media asset is reset by clearing old files, snapshots, and analysis artifacts, and its status is set to uploading. Then, credentials are reissued as if it were the first upload.
        self.overwrite = overwrite
        # The project ID. This parameter has the highest priority and is written to dynamicMetaData.ProductionId, overwriting the value with the same name in DynamicMetaData. It is automatically paired with the default folder fd__default. Only the default entity is supported. If a non-default entity is specified, an InvalidParameter error is returned. If this parameter is not specified, the system falls back to retrieving ProductionId from the existing data.
        self.project_id = project_id
        # The specified storage location in the bucket.endpoint format. If this parameter is not specified, the default bucket selection policy is used.
        self.storage_location = storage_location
        # The custom user data, formatted as a JSON string.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_config is not None:
            result['BizConfig'] = self.biz_config

        if self.credential_type is not None:
            result['CredentialType'] = self.credential_type

        if self.entity_id is not None:
            result['EntityId'] = self.entity_id

        if self.file_info is not None:
            result['FileInfo'] = self.file_info

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.media_meta_data is not None:
            result['MediaMetaData'] = self.media_meta_data

        if self.overwrite is not None:
            result['Overwrite'] = self.overwrite

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.storage_location is not None:
            result['StorageLocation'] = self.storage_location

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizConfig') is not None:
            self.biz_config = m.get('BizConfig')

        if m.get('CredentialType') is not None:
            self.credential_type = m.get('CredentialType')

        if m.get('EntityId') is not None:
            self.entity_id = m.get('EntityId')

        if m.get('FileInfo') is not None:
            self.file_info = m.get('FileInfo')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('MediaMetaData') is not None:
            self.media_meta_data = m.get('MediaMetaData')

        if m.get('Overwrite') is not None:
            self.overwrite = m.get('Overwrite')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('StorageLocation') is not None:
            self.storage_location = m.get('StorageLocation')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

