# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeImageRequest(DaraModel):
    def __init__(
        self,
        image_instance_id: str = None,
        image_region_id: str = None,
        image_repo_id: str = None,
        image_tag: str = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the Container Registry Enterprise Edition instance. The ID is in the cri-xxx format.
        # > You can obtain the instance ID by calling the ListInstance operation of Container Registry. The SAS asset ID returned by DescribeImageInstances is not applicable to this parameter.
        # 
        # This parameter is required.
        self.image_instance_id = image_instance_id
        # The region ID of the Container Registry Enterprise Enterprise instance.
        # > The region ID must be the same as the region where the Enterprise Enterprise instance specified by ImageInstanceId is deployed, such as cn-hangzhou.
        # 
        # This parameter is required.
        self.image_region_id = image_region_id
        # The ID of the Container Registry Enterprise Edition repository. The ID is in the crr-xxx format.
        # > You can obtain the repository ID by calling the ListRepository operation of Container Registry. The repository ID returned by DescribeImageInstances is not applicable to this parameter.
        # 
        # This parameter is required.
        self.image_repo_id = image_repo_id
        # The tag of the image in the Container Registry Enterprise Edition repository.
        # > You can obtain the image tag by calling the ListRepoTag operation of Container Registry. The server verifies that the tag exists in the specified repository.
        # 
        # This parameter is required.
        self.image_tag = image_tag
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_instance_id is not None:
            result['ImageInstanceId'] = self.image_instance_id

        if self.image_region_id is not None:
            result['ImageRegionId'] = self.image_region_id

        if self.image_repo_id is not None:
            result['ImageRepoId'] = self.image_repo_id

        if self.image_tag is not None:
            result['ImageTag'] = self.image_tag

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageInstanceId') is not None:
            self.image_instance_id = m.get('ImageInstanceId')

        if m.get('ImageRegionId') is not None:
            self.image_region_id = m.get('ImageRegionId')

        if m.get('ImageRepoId') is not None:
            self.image_repo_id = m.get('ImageRepoId')

        if m.get('ImageTag') is not None:
            self.image_tag = m.get('ImageTag')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

