# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMediaRequest(DaraModel):
    def __init__(
        self,
        auth_timeout: int = None,
        biz_config: str = None,
        input_url: str = None,
        is_public_asset: bool = None,
        media_id: str = None,
        project_id: str = None,
        reference_id: str = None,
    ):
        # Specifies the validity period, in seconds, of the file URL that requires authentication for access.
        self.auth_timeout = auth_timeout
        # The business configuration, which is a JSON string.
        self.biz_config = biz_config
        # This parameter is currently unavailable.
        self.input_url = input_url
        # Specifies whether to query public media assets.
        self.is_public_asset = is_public_asset
        # The media asset ID. If specified, the system queries based on this ID and verifies whether it is a valid MediaId.
        self.media_id = media_id
        # The project ID, used to filter media assets under a specified project. If both this parameter and ProductionId in BizConfig are specified, ProjectId takes precedence.
        self.project_id = project_id
        # The custom unique identifier.
        self.reference_id = reference_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_timeout is not None:
            result['AuthTimeout'] = self.auth_timeout

        if self.biz_config is not None:
            result['BizConfig'] = self.biz_config

        if self.input_url is not None:
            result['InputURL'] = self.input_url

        if self.is_public_asset is not None:
            result['IsPublicAsset'] = self.is_public_asset

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.reference_id is not None:
            result['ReferenceId'] = self.reference_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthTimeout') is not None:
            self.auth_timeout = m.get('AuthTimeout')

        if m.get('BizConfig') is not None:
            self.biz_config = m.get('BizConfig')

        if m.get('InputURL') is not None:
            self.input_url = m.get('InputURL')

        if m.get('IsPublicAsset') is not None:
            self.is_public_asset = m.get('IsPublicAsset')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ReferenceId') is not None:
            self.reference_id = m.get('ReferenceId')

        return self

