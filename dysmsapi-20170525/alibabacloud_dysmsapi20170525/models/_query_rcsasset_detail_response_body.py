# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dysmsapi20170525 import models as main_models
from darabonba.model import DaraModel

class QueryRCSAssetDetailResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.QueryRCSAssetDetailResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The detailed information returned when access is denied.
        self.access_denied_detail = access_denied_detail
        # The request status code. OK indicates that the request was successful.
        self.code = code
        # The returned data.
        self.data = data
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the call was successful.
        # 
        # - **true**: The call was successful.
        # - **false**: The call failed.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.QueryRCSAssetDetailResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QueryRCSAssetDetailResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_code: str = None,
        asset_file_size: int = None,
        asset_file_type: int = None,
        asset_file_url: str = None,
        audit_status_list: List[main_models.QueryRCSAssetDetailResponseBodyDataAuditStatusList] = None,
        expire_status: int = None,
        thumbnail_file_url: str = None,
    ):
        # The asset code.
        self.asset_code = asset_code
        # The asset file size, in kB.
        self.asset_file_size = asset_file_size
        # The asset file type. Valid values:
        # 
        # - **1**: Image.
        # - **2**: Audio.
        # - **3**: Video.
        self.asset_file_type = asset_file_type
        # The downloadable OSS URL of the asset file, which includes a signature and an expiration time.
        self.asset_file_url = asset_file_url
        # The list of review statuses aggregated by carrier and product type.
        self.audit_status_list = audit_status_list
        # The expiration status. Valid values:
        # 
        # - **0**: Not expired.
        # - **1**: Expired.
        self.expire_status = expire_status
        # The downloadable OSS URL of the thumbnail file, which includes a signature and an expiration time.
        self.thumbnail_file_url = thumbnail_file_url

    def validate(self):
        if self.audit_status_list:
            for v1 in self.audit_status_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_code is not None:
            result['AssetCode'] = self.asset_code

        if self.asset_file_size is not None:
            result['AssetFileSize'] = self.asset_file_size

        if self.asset_file_type is not None:
            result['AssetFileType'] = self.asset_file_type

        if self.asset_file_url is not None:
            result['AssetFileUrl'] = self.asset_file_url

        result['AuditStatusList'] = []
        if self.audit_status_list is not None:
            for k1 in self.audit_status_list:
                result['AuditStatusList'].append(k1.to_map() if k1 else None)

        if self.expire_status is not None:
            result['ExpireStatus'] = self.expire_status

        if self.thumbnail_file_url is not None:
            result['ThumbnailFileUrl'] = self.thumbnail_file_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetCode') is not None:
            self.asset_code = m.get('AssetCode')

        if m.get('AssetFileSize') is not None:
            self.asset_file_size = m.get('AssetFileSize')

        if m.get('AssetFileType') is not None:
            self.asset_file_type = m.get('AssetFileType')

        if m.get('AssetFileUrl') is not None:
            self.asset_file_url = m.get('AssetFileUrl')

        self.audit_status_list = []
        if m.get('AuditStatusList') is not None:
            for k1 in m.get('AuditStatusList'):
                temp_model = main_models.QueryRCSAssetDetailResponseBodyDataAuditStatusList()
                self.audit_status_list.append(temp_model.from_map(k1))

        if m.get('ExpireStatus') is not None:
            self.expire_status = m.get('ExpireStatus')

        if m.get('ThumbnailFileUrl') is not None:
            self.thumbnail_file_url = m.get('ThumbnailFileUrl')

        return self

class QueryRCSAssetDetailResponseBodyDataAuditStatusList(DaraModel):
    def __init__(
        self,
        audit_fail_info: main_models.QueryRCSAssetDetailResponseBodyDataAuditStatusListAuditFailInfo = None,
        audit_status: int = None,
        biz_product_type: int = None,
        carrier: int = None,
    ):
        # The review failure information. This parameter has a value only when auditStatus is 2.
        self.audit_fail_info = audit_fail_info
        # The aggregated review status. Valid values:
        # 
        # - **0**: Under review.
        # - **1**: Approved.
        # - **2**: Rejected.
        self.audit_status = audit_status
        # The product type. Valid values:
        # 
        # - **10**: 5G notification.
        # - **11**: 5G marketing.
        self.biz_product_type = biz_product_type
        # The carrier. Valid values:
        # 
        # - **1**: China Mobile.
        # - **2**: China Unicom.
        # - **3**: China Telecom.
        self.carrier = carrier

    def validate(self):
        if self.audit_fail_info:
            self.audit_fail_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_fail_info is not None:
            result['AuditFailInfo'] = self.audit_fail_info.to_map()

        if self.audit_status is not None:
            result['AuditStatus'] = self.audit_status

        if self.biz_product_type is not None:
            result['BizProductType'] = self.biz_product_type

        if self.carrier is not None:
            result['Carrier'] = self.carrier

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditFailInfo') is not None:
            temp_model = main_models.QueryRCSAssetDetailResponseBodyDataAuditStatusListAuditFailInfo()
            self.audit_fail_info = temp_model.from_map(m.get('AuditFailInfo'))

        if m.get('AuditStatus') is not None:
            self.audit_status = m.get('AuditStatus')

        if m.get('BizProductType') is not None:
            self.biz_product_type = m.get('BizProductType')

        if m.get('Carrier') is not None:
            self.carrier = m.get('Carrier')

        return self

class QueryRCSAssetDetailResponseBodyDataAuditStatusListAuditFailInfo(DaraModel):
    def __init__(
        self,
        asset_file_audit_fail_reason: str = None,
        thumbnail_file_audit_fail_reason: str = None,
    ):
        # The review failure reason for the asset file.
        self.asset_file_audit_fail_reason = asset_file_audit_fail_reason
        # The review failure reason for the thumbnail file.
        self.thumbnail_file_audit_fail_reason = thumbnail_file_audit_fail_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_file_audit_fail_reason is not None:
            result['AssetFileAuditFailReason'] = self.asset_file_audit_fail_reason

        if self.thumbnail_file_audit_fail_reason is not None:
            result['ThumbnailFileAuditFailReason'] = self.thumbnail_file_audit_fail_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetFileAuditFailReason') is not None:
            self.asset_file_audit_fail_reason = m.get('AssetFileAuditFailReason')

        if m.get('ThumbnailFileAuditFailReason') is not None:
            self.thumbnail_file_audit_fail_reason = m.get('ThumbnailFileAuditFailReason')

        return self

