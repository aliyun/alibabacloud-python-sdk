# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeVerifySearchPageListRequest(DaraModel):
    def __init__(
        self,
        cert_no: str = None,
        certify_id: str = None,
        current_page: str = None,
        end_date: str = None,
        has_device_risk: bool = None,
        model: str = None,
        outer_order_no: str = None,
        page_size: str = None,
        passed: str = None,
        product_code: str = None,
        risk_biz_scenario: int = None,
        risk_device: int = None,
        risk_device_token: int = None,
        risk_generic: int = None,
        risk_model_mining: int = None,
        root: int = None,
        scene_id: str = None,
        simulator: int = None,
        start_date: str = None,
        sub_code: str = None,
        sub_codes: str = None,
        virtual_video: int = None,
    ):
        # The ID card number.
        self.cert_no = cert_no
        # The authentication ID.
        self.certify_id = certify_id
        # The current page number.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The end time of the query. Format: YYYY-MM-DD HH:mm:ss. Example: 2025-10-16 23:59:59.
        self.end_date = end_date
        # Specifies whether the device has risks. If you set this parameter to true, it indicates that root = 1, simulator = 1, or virtual_video = 1.
        self.has_device_risk = has_device_risk
        # The liveness detection model.
        self.model = model
        # The unique identifier of the customer request.
        self.outer_order_no = outer_order_no
        # The number of entries per page.
        # 
        # This parameter is required.
        self.page_size = page_size
        # Specifies whether the authentication is passed. Valid values:
        # - **T**: Passed.
        # - **F**: Failed.
        self.passed = passed
        # The product code.
        self.product_code = product_code
        # The business scenario risk. Valid values:
        # - **0**: No risk.
        # - **1**: Risk detected.
        self.risk_biz_scenario = risk_biz_scenario
        # The device risk. Valid values:
        # - **0**: No risk.
        # - **1**: Risk detected.
        self.risk_device = risk_device
        # The DeviceToken risk. Valid values:
        # - **0**: No risk.
        # - **1**: Risk detected.
        self.risk_device_token = risk_device_token
        # The general risk. Valid values:
        # - **0**: No risk.
        # - **1**: Risk detected.
        self.risk_generic = risk_generic
        # The risk mined by large models. Valid values:
        # - **0**: No risk.
        # - **1**: Risk detected.
        self.risk_model_mining = risk_model_mining
        # Specifies whether the device is rooted. Set this parameter to 1 if the device is rooted. Otherwise, do not specify this parameter. This parameter corresponds to the identity tag risk type.
        self.root = root
        # The scene ID.
        self.scene_id = scene_id
        # Specifies whether the device is a simulator. Set this parameter to 1 if the device is a simulator. Otherwise, do not specify this parameter. This parameter corresponds to the device tag risk type.
        self.simulator = simulator
        # The start time of the query. Format: YYYY-MM-DD HH:mm:ss. Example: 2025-10-10 00:00:00.
        self.start_date = start_date
        # The result code. For details, see [SubCode description](https://www.alibabacloud.com/help/en/id-verification/financial-grade-id-verification/error-code-person-verify#d88910e172fgg).
        self.sub_code = sub_code
        # The comma-separated result codes. For details, see [SubCode description](https://www.alibabacloud.com/help/en/id-verification/financial-grade-id-verification/error-code-person-verify#d88910e172fgg).
        self.sub_codes = sub_codes
        # Specifies whether virtual video is used. Set this parameter to 1 if virtual video is used. Otherwise, do not specify this parameter. This parameter corresponds to the behavior tag risk type.
        self.virtual_video = virtual_video

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_no is not None:
            result['CertNo'] = self.cert_no

        if self.certify_id is not None:
            result['CertifyId'] = self.certify_id

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.has_device_risk is not None:
            result['HasDeviceRisk'] = self.has_device_risk

        if self.model is not None:
            result['Model'] = self.model

        if self.outer_order_no is not None:
            result['OuterOrderNo'] = self.outer_order_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.passed is not None:
            result['Passed'] = self.passed

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.risk_biz_scenario is not None:
            result['RiskBizScenario'] = self.risk_biz_scenario

        if self.risk_device is not None:
            result['RiskDevice'] = self.risk_device

        if self.risk_device_token is not None:
            result['RiskDeviceToken'] = self.risk_device_token

        if self.risk_generic is not None:
            result['RiskGeneric'] = self.risk_generic

        if self.risk_model_mining is not None:
            result['RiskModelMining'] = self.risk_model_mining

        if self.root is not None:
            result['Root'] = self.root

        if self.scene_id is not None:
            result['SceneId'] = self.scene_id

        if self.simulator is not None:
            result['Simulator'] = self.simulator

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.sub_code is not None:
            result['SubCode'] = self.sub_code

        if self.sub_codes is not None:
            result['SubCodes'] = self.sub_codes

        if self.virtual_video is not None:
            result['VirtualVideo'] = self.virtual_video

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertNo') is not None:
            self.cert_no = m.get('CertNo')

        if m.get('CertifyId') is not None:
            self.certify_id = m.get('CertifyId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('HasDeviceRisk') is not None:
            self.has_device_risk = m.get('HasDeviceRisk')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('OuterOrderNo') is not None:
            self.outer_order_no = m.get('OuterOrderNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Passed') is not None:
            self.passed = m.get('Passed')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('RiskBizScenario') is not None:
            self.risk_biz_scenario = m.get('RiskBizScenario')

        if m.get('RiskDevice') is not None:
            self.risk_device = m.get('RiskDevice')

        if m.get('RiskDeviceToken') is not None:
            self.risk_device_token = m.get('RiskDeviceToken')

        if m.get('RiskGeneric') is not None:
            self.risk_generic = m.get('RiskGeneric')

        if m.get('RiskModelMining') is not None:
            self.risk_model_mining = m.get('RiskModelMining')

        if m.get('Root') is not None:
            self.root = m.get('Root')

        if m.get('SceneId') is not None:
            self.scene_id = m.get('SceneId')

        if m.get('Simulator') is not None:
            self.simulator = m.get('Simulator')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('SubCode') is not None:
            self.sub_code = m.get('SubCode')

        if m.get('SubCodes') is not None:
            self.sub_codes = m.get('SubCodes')

        if m.get('VirtualVideo') is not None:
            self.virtual_video = m.get('VirtualVideo')

        return self

