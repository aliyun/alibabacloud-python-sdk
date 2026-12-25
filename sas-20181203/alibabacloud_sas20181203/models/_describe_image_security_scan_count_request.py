# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeImageSecurityScanCountRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        dealed: str = None,
        image_digest: str = None,
        image_tag: str = None,
        image_uuid: str = None,
        repo_id: str = None,
        repo_instance_id: str = None,
        repo_region_id: str = None,
        resource_directory_account_id: int = None,
        scan_range: List[str] = None,
        uuids: List[str] = None,
    ):
        # The ID of the cluster for image security scanning.
        self.cluster_id = cluster_id
        # Specifies whether the event is handled. Valid values:
        # - **Y**: Handled. 
        # - **N**: Unhandled. 
        # - **A**: All.
        self.dealed = dealed
        # The SHA-256 value of the image digest.
        self.image_digest = image_digest
        # The image tag.
        self.image_tag = image_tag
        # The UUID of the image.
        self.image_uuid = image_uuid
        # The ID of the container image repository.
        self.repo_id = repo_id
        # The container image instance ID.
        # 
        # > Invoke the [DescribeImageInstances](~~DescribeImageInstances~~) operation to obtain this parameter.
        self.repo_instance_id = repo_instance_id
        # The region ID of the container image repository.
        self.repo_region_id = repo_region_id
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The scan range.
        self.scan_range = scan_range
        # The instance ID for image security scanning.
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.dealed is not None:
            result['Dealed'] = self.dealed

        if self.image_digest is not None:
            result['ImageDigest'] = self.image_digest

        if self.image_tag is not None:
            result['ImageTag'] = self.image_tag

        if self.image_uuid is not None:
            result['ImageUuid'] = self.image_uuid

        if self.repo_id is not None:
            result['RepoId'] = self.repo_id

        if self.repo_instance_id is not None:
            result['RepoInstanceId'] = self.repo_instance_id

        if self.repo_region_id is not None:
            result['RepoRegionId'] = self.repo_region_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.scan_range is not None:
            result['ScanRange'] = self.scan_range

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('Dealed') is not None:
            self.dealed = m.get('Dealed')

        if m.get('ImageDigest') is not None:
            self.image_digest = m.get('ImageDigest')

        if m.get('ImageTag') is not None:
            self.image_tag = m.get('ImageTag')

        if m.get('ImageUuid') is not None:
            self.image_uuid = m.get('ImageUuid')

        if m.get('RepoId') is not None:
            self.repo_id = m.get('RepoId')

        if m.get('RepoInstanceId') is not None:
            self.repo_instance_id = m.get('RepoInstanceId')

        if m.get('RepoRegionId') is not None:
            self.repo_region_id = m.get('RepoRegionId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('ScanRange') is not None:
            self.scan_range = m.get('ScanRange')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

