# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCustomerReportListRequest(DaraModel):
    def __init__(
        self,
        apply_type: int = None,
        business_relation_type: int = None,
        customer_account: str = None,
        customer_pk: int = None,
        page_num: int = None,
        page_size: int = None,
        report_invalid_time_end: int = None,
        report_invalid_time_start: int = None,
        report_name: str = None,
        report_status: int = None,
        report_time_end: int = None,
        report_time_start: int = None,
        scene_type: int = None,
        submitted_by_account: str = None,
        submitted_by_name: str = None,
    ):
        # The application type. Valid values:
        # - 1: Customer registration.
        # - 2: Multi-account association.
        # - 3: QR code registration.
        self.apply_type = apply_type
        # The account association type. Valid values:
        # - 1: Cloud association.
        # - 2: MaaS association.
        # - 3: Cloud and MaaS association.
        self.business_relation_type = business_relation_type
        # The customer account.
        self.customer_account = customer_account
        # The account ID (customer UID).
        self.customer_pk = customer_pk
        # The page number. Pages start from 1. Default value: 1.
        # 
        # This parameter is required.
        self.page_num = page_num
        # The number of entries per page. Default value: 10. Maximum value: 20.
        self.page_size = page_size
        # The end time of the registration invalidation. The value is a millisecond timestamp.
        self.report_invalid_time_end = report_invalid_time_end
        # The start time of the registration invalidation. The value is a millisecond timestamp and cannot be later than the end time.
        self.report_invalid_time_start = report_invalid_time_start
        # The name of the registration.
        self.report_name = report_name
        # The registration status. Valid values:
        # - 1: Applied.
        # - 2: Invalidated.
        # - 3: Associated.
        # - 4: Registered.
        self.report_status = report_status
        # The end time of the registration. The value is a millisecond timestamp.
        self.report_time_end = report_time_end
        # The start time of the registration. The value is a millisecond timestamp and cannot be later than the end time.
        self.report_time_start = report_time_start
        # The registration type. Valid values:
        # - 1: Purely new (for cloud association or MaaS association).
        # - 2: Public pool without consumption (for cloud association) or customer with an existing account (for MaaS association).
        # - 3: Public pool with consumption (for cloud association).
        self.scene_type = scene_type
        # The account of the submitter. Exact match is supported.
        self.submitted_by_account = submitted_by_account
        # The name of the submitter. Fuzzy match is supported.
        self.submitted_by_name = submitted_by_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apply_type is not None:
            result['ApplyType'] = self.apply_type

        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_account is not None:
            result['CustomerAccount'] = self.customer_account

        if self.customer_pk is not None:
            result['CustomerPk'] = self.customer_pk

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.report_invalid_time_end is not None:
            result['ReportInvalidTimeEnd'] = self.report_invalid_time_end

        if self.report_invalid_time_start is not None:
            result['ReportInvalidTimeStart'] = self.report_invalid_time_start

        if self.report_name is not None:
            result['ReportName'] = self.report_name

        if self.report_status is not None:
            result['ReportStatus'] = self.report_status

        if self.report_time_end is not None:
            result['ReportTimeEnd'] = self.report_time_end

        if self.report_time_start is not None:
            result['ReportTimeStart'] = self.report_time_start

        if self.scene_type is not None:
            result['SceneType'] = self.scene_type

        if self.submitted_by_account is not None:
            result['SubmittedByAccount'] = self.submitted_by_account

        if self.submitted_by_name is not None:
            result['SubmittedByName'] = self.submitted_by_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplyType') is not None:
            self.apply_type = m.get('ApplyType')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerAccount') is not None:
            self.customer_account = m.get('CustomerAccount')

        if m.get('CustomerPk') is not None:
            self.customer_pk = m.get('CustomerPk')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ReportInvalidTimeEnd') is not None:
            self.report_invalid_time_end = m.get('ReportInvalidTimeEnd')

        if m.get('ReportInvalidTimeStart') is not None:
            self.report_invalid_time_start = m.get('ReportInvalidTimeStart')

        if m.get('ReportName') is not None:
            self.report_name = m.get('ReportName')

        if m.get('ReportStatus') is not None:
            self.report_status = m.get('ReportStatus')

        if m.get('ReportTimeEnd') is not None:
            self.report_time_end = m.get('ReportTimeEnd')

        if m.get('ReportTimeStart') is not None:
            self.report_time_start = m.get('ReportTimeStart')

        if m.get('SceneType') is not None:
            self.scene_type = m.get('SceneType')

        if m.get('SubmittedByAccount') is not None:
            self.submitted_by_account = m.get('SubmittedByAccount')

        if m.get('SubmittedByName') is not None:
            self.submitted_by_name = m.get('SubmittedByName')

        return self

