# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_wyota20210420 import models as main_models
from darabonba.model import DaraModel

class BatchUnbindDevicesRequest(DaraModel):
    def __init__(
        self,
        batch_unbind_devices_params: List[main_models.BatchUnbindDevicesRequestBatchUnbindDevicesParams] = None,
    ):
        # The user information.
        self.batch_unbind_devices_params = batch_unbind_devices_params

    def validate(self):
        if self.batch_unbind_devices_params:
            for v1 in self.batch_unbind_devices_params:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['BatchUnbindDevicesParams'] = []
        if self.batch_unbind_devices_params is not None:
            for k1 in self.batch_unbind_devices_params:
                result['BatchUnbindDevicesParams'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.batch_unbind_devices_params = []
        if m.get('BatchUnbindDevicesParams') is not None:
            for k1 in m.get('BatchUnbindDevicesParams'):
                temp_model = main_models.BatchUnbindDevicesRequestBatchUnbindDevicesParams()
                self.batch_unbind_devices_params.append(temp_model.from_map(k1))

        return self

class BatchUnbindDevicesRequestBatchUnbindDevicesParams(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        ad_domain: str = None,
        directory_id: str = None,
        end_user_id: str = None,
        user_type: str = None,
    ):
        # The language identifier.
        self.accept_language = accept_language
        # The AD domain.
        self.ad_domain = ad_domain
        # The directory ID.
        self.directory_id = directory_id
        # The user ID.
        self.end_user_id = end_user_id
        # The user type.
        self.user_type = user_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accept_language is not None:
            result['AcceptLanguage'] = self.accept_language

        if self.ad_domain is not None:
            result['AdDomain'] = self.ad_domain

        if self.directory_id is not None:
            result['DirectoryId'] = self.directory_id

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.user_type is not None:
            result['UserType'] = self.user_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        if m.get('AdDomain') is not None:
            self.ad_domain = m.get('AdDomain')

        if m.get('DirectoryId') is not None:
            self.directory_id = m.get('DirectoryId')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('UserType') is not None:
            self.user_type = m.get('UserType')

        return self

