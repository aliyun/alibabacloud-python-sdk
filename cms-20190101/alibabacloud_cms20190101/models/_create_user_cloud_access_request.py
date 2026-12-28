# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUserCloudAccessRequest(DaraModel):
    def __init__(
        self,
        cloud_access_desc: str = None,
        cloud_access_key: str = None,
        cloud_access_secret: str = None,
        cloud_type: str = None,
        cloud_user_id: str = None,
        kms_key_region: str = None,
        kms_main_key_id: str = None,
    ):
        # The description of the third-party cloud access record. The description must not contain an AccessKey ID or AccessKey Secret.
        self.cloud_access_desc = cloud_access_desc
        # The AccessKey ID issued by the third-party cloud, paired with CloudAccessSecret.
        # 
        # This parameter is required.
        self.cloud_access_key = cloud_access_key
        # The AccessKey Secret of the third-party cloud, paired with CloudAccessKey.
        # 
        # This parameter is required.
        self.cloud_access_secret = cloud_access_secret
        # The identifier of the third-party cloud vendor. `aws` indicates Amazon Web Services.
        # 
        # This parameter is required.
        self.cloud_type = cloud_type
        # The identifier of the third-party cloud user, used to distinguish different access identities.
        # 
        # This parameter is required.
        self.cloud_user_id = cloud_user_id
        # The region ID of the Alibaba Cloud KMS master key. The CloudMonitor monitoring service invokes KMS in this region to generate a data key (DK).
        # 
        # This parameter is required.
        self.kms_key_region = kms_key_region
        # The key ID of the Alibaba Cloud KMS master key used to protect the data key (DK). The data key (DK) is used to encrypt the third-party cloud access keys.
        self.kms_main_key_id = kms_main_key_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_access_desc is not None:
            result['CloudAccessDesc'] = self.cloud_access_desc

        if self.cloud_access_key is not None:
            result['CloudAccessKey'] = self.cloud_access_key

        if self.cloud_access_secret is not None:
            result['CloudAccessSecret'] = self.cloud_access_secret

        if self.cloud_type is not None:
            result['CloudType'] = self.cloud_type

        if self.cloud_user_id is not None:
            result['CloudUserId'] = self.cloud_user_id

        if self.kms_key_region is not None:
            result['KmsKeyRegion'] = self.kms_key_region

        if self.kms_main_key_id is not None:
            result['KmsMainKeyId'] = self.kms_main_key_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudAccessDesc') is not None:
            self.cloud_access_desc = m.get('CloudAccessDesc')

        if m.get('CloudAccessKey') is not None:
            self.cloud_access_key = m.get('CloudAccessKey')

        if m.get('CloudAccessSecret') is not None:
            self.cloud_access_secret = m.get('CloudAccessSecret')

        if m.get('CloudType') is not None:
            self.cloud_type = m.get('CloudType')

        if m.get('CloudUserId') is not None:
            self.cloud_user_id = m.get('CloudUserId')

        if m.get('KmsKeyRegion') is not None:
            self.kms_key_region = m.get('KmsKeyRegion')

        if m.get('KmsMainKeyId') is not None:
            self.kms_main_key_id = m.get('KmsMainKeyId')

        return self

