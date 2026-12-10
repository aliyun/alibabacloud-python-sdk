# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RegisterAIDBClusterCustomModelResponseBody(DaraModel):
    def __init__(
        self,
        created: bool = None,
        display_model_name: str = None,
        image_import_status: str = None,
        model_id: int = None,
        model_name: str = None,
        model_type: str = None,
        oss_path: str = None,
        pfs_instance_id: str = None,
        pfs_path: str = None,
        public_weight_id: str = None,
        request_id: str = None,
        source: str = None,
    ):
        # Indicates whether a new registration is created. A value of false indicates that an existing registration is updated.
        self.created = created
        # The display name and the initial name for client invocation.
        self.display_model_name = display_model_name
        # The image import status. The initial value is Importing after registration with an image.
        self.image_import_status = image_import_status
        # The model registration ID.
        self.model_id = model_id
        # The custom model registration key.
        self.model_name = model_name
        # The model type.
        self.model_type = model_type
        # The normalized OSS path.
        self.oss_path = oss_path
        # The ID of the AI cache instance for the PFS source.
        self.pfs_instance_id = pfs_instance_id
        # The absolute weight directory for the PFS source.
        self.pfs_path = pfs_path
        # The model name in the public weight directory.
        self.public_weight_id = public_weight_id
        # The request ID.
        self.request_id = request_id
        # The effective weight source.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created is not None:
            result['Created'] = self.created

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.image_import_status is not None:
            result['ImageImportStatus'] = self.image_import_status

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.oss_path is not None:
            result['OssPath'] = self.oss_path

        if self.pfs_instance_id is not None:
            result['PfsInstanceId'] = self.pfs_instance_id

        if self.pfs_path is not None:
            result['PfsPath'] = self.pfs_path

        if self.public_weight_id is not None:
            result['PublicWeightId'] = self.public_weight_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Created') is not None:
            self.created = m.get('Created')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('ImageImportStatus') is not None:
            self.image_import_status = m.get('ImageImportStatus')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('OssPath') is not None:
            self.oss_path = m.get('OssPath')

        if m.get('PfsInstanceId') is not None:
            self.pfs_instance_id = m.get('PfsInstanceId')

        if m.get('PfsPath') is not None:
            self.pfs_path = m.get('PfsPath')

        if m.get('PublicWeightId') is not None:
            self.public_weight_id = m.get('PublicWeightId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

