# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class LeadsListRequest(DaraModel):
    def __init__(
        self,
        assigned_emp_id: str = None,
        business_relation_type: int = None,
        customer_name: str = None,
        gmt_create_end: int = None,
        gmt_create_start: int = None,
        gmt_protection_end_end: int = None,
        gmt_protection_end_start: int = None,
        leads_name: str = None,
        leads_status: int = None,
        leads_tag: str = None,
        order_direction: str = None,
        order_field: str = None,
        page_no: int = None,
        page_size: int = None,
    ):
        # The ID of the assigned employee. Only exact match is supported.
        self.assigned_emp_id = assigned_emp_id
        # The account association type. Valid values:
        # - 1: Cloud lead
        # - 2: MaaS lead
        self.business_relation_type = business_relation_type
        # The customer name. Fuzzy match is supported.
        self.customer_name = customer_name
        # The end of the creation time range. The value is a timestamp in milliseconds.
        self.gmt_create_end = gmt_create_end
        # The start of the creation time range. The value is a timestamp in milliseconds.
        self.gmt_create_start = gmt_create_start
        # The end of the protection period expiration time range. The value is a timestamp in milliseconds.
        self.gmt_protection_end_end = gmt_protection_end_end
        # The start of the protection period expiration time range. The value is a timestamp in milliseconds.
        self.gmt_protection_end_start = gmt_protection_end_start
        # The lead name. Fuzzy match is supported.
        self.leads_name = leads_name
        # The lead status. Valid values:
        # - 1: Pending
        # - 2: Following up
        # - 3: Not interested
        # - 4: Interested
        self.leads_status = leads_status
        # The lead tag. Only exact match is supported.
        self.leads_tag = leads_tag
        # The sort order. Valid values: ASC and DESC.
        self.order_direction = order_direction
        # The field used for sorting. Supported fields: gmtCreate, gmtProtectionEnd, and gmtLastOperate.
        self.order_field = order_field
        # The page number. Pages start from 1.
        # 
        # This parameter is required.
        self.page_no = page_no
        # The number of entries per page. Default value: 20.
        # 
        # This parameter is required.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assigned_emp_id is not None:
            result['AssignedEmpId'] = self.assigned_emp_id

        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.gmt_create_end is not None:
            result['GmtCreateEnd'] = self.gmt_create_end

        if self.gmt_create_start is not None:
            result['GmtCreateStart'] = self.gmt_create_start

        if self.gmt_protection_end_end is not None:
            result['GmtProtectionEndEnd'] = self.gmt_protection_end_end

        if self.gmt_protection_end_start is not None:
            result['GmtProtectionEndStart'] = self.gmt_protection_end_start

        if self.leads_name is not None:
            result['LeadsName'] = self.leads_name

        if self.leads_status is not None:
            result['LeadsStatus'] = self.leads_status

        if self.leads_tag is not None:
            result['LeadsTag'] = self.leads_tag

        if self.order_direction is not None:
            result['OrderDirection'] = self.order_direction

        if self.order_field is not None:
            result['OrderField'] = self.order_field

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssignedEmpId') is not None:
            self.assigned_emp_id = m.get('AssignedEmpId')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('GmtCreateEnd') is not None:
            self.gmt_create_end = m.get('GmtCreateEnd')

        if m.get('GmtCreateStart') is not None:
            self.gmt_create_start = m.get('GmtCreateStart')

        if m.get('GmtProtectionEndEnd') is not None:
            self.gmt_protection_end_end = m.get('GmtProtectionEndEnd')

        if m.get('GmtProtectionEndStart') is not None:
            self.gmt_protection_end_start = m.get('GmtProtectionEndStart')

        if m.get('LeadsName') is not None:
            self.leads_name = m.get('LeadsName')

        if m.get('LeadsStatus') is not None:
            self.leads_status = m.get('LeadsStatus')

        if m.get('LeadsTag') is not None:
            self.leads_tag = m.get('LeadsTag')

        if m.get('OrderDirection') is not None:
            self.order_direction = m.get('OrderDirection')

        if m.get('OrderField') is not None:
            self.order_field = m.get('OrderField')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

