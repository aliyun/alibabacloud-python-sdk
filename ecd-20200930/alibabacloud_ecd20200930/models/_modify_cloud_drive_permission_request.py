# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyCloudDrivePermissionRequest(DaraModel):
    def __init__(
        self,
        cds_id: str = None,
        download_end_user_ids: List[str] = None,
        download_upload_end_user_ids: List[str] = None,
        no_download_no_upload_end_user_ids: List[str] = None,
        region_id: str = None,
    ):
        # The ID of the enterprise cloud disk.
        # 
        # This parameter is required.
        self.cds_id = cds_id
        # The IDs of the terminal users who have only download permissions. These users can only download files from the enterprise cloud disk to on-premises devices and cannot upload files from on-premises devices to the enterprise cloud disk.
        self.download_end_user_ids = download_end_user_ids
        # The IDs of the terminal users who have both upload and download permissions. These users can download files from the enterprise cloud disk to on-premises devices and upload files from on-premises devices to the enterprise cloud disk.
        self.download_upload_end_user_ids = download_upload_end_user_ids
        # The IDs of the terminal users who have neither upload nor download permissions. These users cannot download files from the enterprise cloud disk to on-premises devices or upload files from on-premises devices to the enterprise cloud disk.
        self.no_download_no_upload_end_user_ids = no_download_no_upload_end_user_ids
        # The region ID. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/196646.html) operation to query the regions supported by Elastic Desktop Service.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cds_id is not None:
            result['CdsId'] = self.cds_id

        if self.download_end_user_ids is not None:
            result['DownloadEndUserIds'] = self.download_end_user_ids

        if self.download_upload_end_user_ids is not None:
            result['DownloadUploadEndUserIds'] = self.download_upload_end_user_ids

        if self.no_download_no_upload_end_user_ids is not None:
            result['NoDownloadNoUploadEndUserIds'] = self.no_download_no_upload_end_user_ids

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CdsId') is not None:
            self.cds_id = m.get('CdsId')

        if m.get('DownloadEndUserIds') is not None:
            self.download_end_user_ids = m.get('DownloadEndUserIds')

        if m.get('DownloadUploadEndUserIds') is not None:
            self.download_upload_end_user_ids = m.get('DownloadUploadEndUserIds')

        if m.get('NoDownloadNoUploadEndUserIds') is not None:
            self.no_download_no_upload_end_user_ids = m.get('NoDownloadNoUploadEndUserIds')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

