# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFusionAuthTokenRequest(DaraModel):
    def __init__(
        self,
        bundle_id: str = None,
        duration_seconds: int = None,
        owner_id: int = None,
        package_name: str = None,
        package_sign: str = None,
        platform: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        scheme_code: str = None,
    ):
        # The bundle ID of the app. This parameter is required when Platform is set to iOS.
        self.bundle_id = bundle_id
        # The validity period of the token. Unit: seconds. Minimum value: 900. Maximum value: 43200.
        # 
        # This parameter is required.
        self.duration_seconds = duration_seconds
        self.owner_id = owner_id
        # The package name of the app. This parameter is required when Platform is set to Android.
        self.package_name = package_name
        # The package signature of the app. This parameter is required when Platform is set to Android.
        self.package_sign = package_sign
        # The platform. Valid values: Android and iOS.
        # 
        # This parameter is required.
        self.platform = platform
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The scheme code.
        # 
        # This parameter is required.
        self.scheme_code = scheme_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bundle_id is not None:
            result['BundleId'] = self.bundle_id

        if self.duration_seconds is not None:
            result['DurationSeconds'] = self.duration_seconds

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.package_name is not None:
            result['PackageName'] = self.package_name

        if self.package_sign is not None:
            result['PackageSign'] = self.package_sign

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.scheme_code is not None:
            result['SchemeCode'] = self.scheme_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BundleId') is not None:
            self.bundle_id = m.get('BundleId')

        if m.get('DurationSeconds') is not None:
            self.duration_seconds = m.get('DurationSeconds')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        if m.get('PackageSign') is not None:
            self.package_sign = m.get('PackageSign')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SchemeCode') is not None:
            self.scheme_code = m.get('SchemeCode')

        return self

