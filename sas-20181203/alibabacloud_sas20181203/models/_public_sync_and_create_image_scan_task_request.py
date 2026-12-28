# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PublicSyncAndCreateImageScanTaskRequest(DaraModel):
    def __init__(
        self,
        images: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
    ):
        # The information about the image to be imported to the asset center. This parameter is in JSON format and contains the following fields:
        # 
        # - **RegistryType**: The type of the image repository. Valid values:
        #     - acr: ACR Enterprise Edition
        #     - defaultAcr: default ACR
        #     - acrInner: internal ACR
        #     - harbor: Harbor
        #     - quay: Quay
        #     - gitlab: GitLab
        #     - dockerhub: Docker Hub
        # - **RepoId**: The ID of the image repository.
        # - **InstanceId**: The ID of the ACR image repository instance, which is the ID of the ACR Enterprise instance (in the cri-xxx format). The server uses this ID to invoke the ACR Enterprise Edition GetRepository operation to verify the image repository. If the verification failed, IllegalParameter (HTTP 400, error code -101) is returned. Numeric IDs of other image repository types cannot pass this verification.
        # - **RepoNamespace**: The namespace of the image repository.
        # - **RegionId**: The region ID of the image.
        # - **RepoName**: The name of the image repository.
        # - **Digest**: The summary of the image.
        # - **Tag**: The label of the image.
        # - **CreateTime**: The UNIX timestamp when the image was created. Unit: milliseconds.
        # - **UpdateTime**: The UNIX timestamp when the image was updated. Unit: milliseconds.
        # 
        # This parameter is required.
        self.images = images
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The IP address of the access source.
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.images is not None:
            result['Images'] = self.images

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Images') is not None:
            self.images = m.get('Images')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

