# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class GetAppServiceForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        module: main_models.GetAppServiceForPartnerResponseBodyModule = None,
        request_id: str = None,
    ):
        # The details of the queried original design service order, including the business ID, status, and delivery flow association.
        self.module = module
        # The unique identifier of the OpenAPI request, used for log troubleshooting and joint debugging.
        self.request_id = request_id

    def validate(self):
        if self.module:
            self.module.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Module') is not None:
            temp_model = main_models.GetAppServiceForPartnerResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAppServiceForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        end_time: str = None,
        esp_biz_id: str = None,
        instance_biz_id: str = None,
        name: str = None,
        profile: main_models.GetAppServiceForPartnerResponseBodyModuleProfile = None,
        slug: str = None,
        start_time: str = None,
        status: str = None,
    ):
        # The ID of the original Wanxiaozhi design service order.
        self.biz_id = biz_id
        # The expiration time of the original design service order. The format is yyyy-MM-dd HH:mm:ss. The string does not contain a time zone offset.
        self.end_time = end_time
        # The ESP service production business ID of the original design service.
        self.esp_biz_id = esp_biz_id
        # The ID of the website instance bound to the original design service order.
        self.instance_biz_id = instance_biz_id
        # The service name recorded in the original service order.
        self.name = name
        # The design type, specifications, and delivery version written to the original service order when the order was placed.
        self.profile = profile
        # The ID of the delivery flow saved by Wanxiaozhi. This value may be empty if the synchronization is not completed.
        self.slug = slug
        # The effective period of the original design service order. The format is yyyy-MM-dd HH:mm:ss. The character string does not contain a time zone offset.
        self.start_time = start_time
        # The status of the original design service order. Valid values:
        # - in_service: The service is in progress.
        # - finished: The service is completed.
        # - expired: The service has expired.
        # - released: The service is released.
        self.status = status

    def validate(self):
        if self.profile:
            self.profile.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.esp_biz_id is not None:
            result['EspBizId'] = self.esp_biz_id

        if self.instance_biz_id is not None:
            result['InstanceBizId'] = self.instance_biz_id

        if self.name is not None:
            result['Name'] = self.name

        if self.profile is not None:
            result['Profile'] = self.profile.to_map()

        if self.slug is not None:
            result['Slug'] = self.slug

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('EspBizId') is not None:
            self.esp_biz_id = m.get('EspBizId')

        if m.get('InstanceBizId') is not None:
            self.instance_biz_id = m.get('InstanceBizId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Profile') is not None:
            temp_model = main_models.GetAppServiceForPartnerResponseBodyModuleProfile()
            self.profile = temp_model.from_map(m.get('Profile'))

        if m.get('Slug') is not None:
            self.slug = m.get('Slug')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetAppServiceForPartnerResponseBodyModuleProfile(DaraModel):
    def __init__(
        self,
        design_delivery_version: str = None,
        design_type: str = None,
        service_spec: str = None,
    ):
        # The design delivery version recorded when the design service was purchased. Partners use this version to identify the delivery rules of the order.
        self.design_delivery_version = design_delivery_version
        # The design type code recorded in the original service order.
        self.design_type = design_type
        # The service specification code recorded in the original service order.
        self.service_spec = service_spec

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.design_delivery_version is not None:
            result['DesignDeliveryVersion'] = self.design_delivery_version

        if self.design_type is not None:
            result['DesignType'] = self.design_type

        if self.service_spec is not None:
            result['ServiceSpec'] = self.service_spec

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DesignDeliveryVersion') is not None:
            self.design_delivery_version = m.get('DesignDeliveryVersion')

        if m.get('DesignType') is not None:
            self.design_type = m.get('DesignType')

        if m.get('ServiceSpec') is not None:
            self.service_spec = m.get('ServiceSpec')

        return self

