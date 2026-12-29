# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BatchGetMediasRequest(DaraModel):
    def __init__(
        self,
        auth_timeout: int = None,
        biz_config: str = None,
        is_public_asset: bool = None,
        media_ids: str = None,
        project_id: str = None,
        reference_ids: str = None,
        return_dynamic_meta: bool = None,
    ):
        # The validity period of the authenticated file access URL. Unit: seconds.
        self.auth_timeout = auth_timeout
        # The business configurations in JSON string format.
        self.biz_config = biz_config
        # Specifies whether to query public media assets.
        self.is_public_asset = is_public_asset
        # The IDs of all media assets to be queried, separated by commas.
        self.media_ids = media_ids
        # The project ID, used to filter media assets under a specified project. If both ProjectId and ProductionId in BizConfig are specified, ProjectId takes precedence.
        self.project_id = project_id
        # The custom unique identifiers defined by the customer.
        self.reference_ids = reference_ids
        # Specifies whether to return dynamic metadata.
        self.return_dynamic_meta = return_dynamic_meta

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

        if self.is_public_asset is not None:
            result['IsPublicAsset'] = self.is_public_asset

        if self.media_ids is not None:
            result['MediaIds'] = self.media_ids

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.reference_ids is not None:
            result['ReferenceIds'] = self.reference_ids

        if self.return_dynamic_meta is not None:
            result['ReturnDynamicMeta'] = self.return_dynamic_meta

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthTimeout') is not None:
            self.auth_timeout = m.get('AuthTimeout')

        if m.get('BizConfig') is not None:
            self.biz_config = m.get('BizConfig')

        if m.get('IsPublicAsset') is not None:
            self.is_public_asset = m.get('IsPublicAsset')

        if m.get('MediaIds') is not None:
            self.media_ids = m.get('MediaIds')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ReferenceIds') is not None:
            self.reference_ids = m.get('ReferenceIds')

        if m.get('ReturnDynamicMeta') is not None:
            self.return_dynamic_meta = m.get('ReturnDynamicMeta')

        return self

