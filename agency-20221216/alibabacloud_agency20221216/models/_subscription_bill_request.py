# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubscriptionBillRequest(DaraModel):
    def __init__(
        self,
        begin_billing_cycle: str = None,
        bill_format: str = None,
        bucket_owner_id: int = None,
        subscribe_bucket: str = None,
        subscribe_segment_size: int = None,
        subscribe_type: str = None,
    ):
        # The starting month for pushing bills.
        # Format: yyyy-MM.
        # 
        # After the subscription succeeds, the system automatically pushes the data from the starting billing cycle to the current time. A maximum of six months of recent data (including the current month) can be pushed. If the period exceeds six months, the subscription is invalid.
        # 
        # This parameter is required.
        self.begin_billing_cycle = begin_billing_cycle
        # The format of the bill file. Valid values:
        # - csv
        # - parquet
        # 
        # If you subscribe to multiple file types, use different buckets for the subscriptions to prevent files from being overwritten.
        # 
        # This parameter is required.
        self.bill_format = bill_format
        # The UID of the account to which the OSS bucket for storing the files belongs.
        # 
        # If the subscription is made by a partner and the files need to be pushed to the OSS bucket of a subordinate partner account, this account must be the subordinate partner account of the partner account, and the [AliyunConsumeDump2OSSRole](https://ram.console.aliyun.com/?spm=api-workbench.API%20Document.0.0.68c71e0fhmTSJp#/role/authorize?request=%7B%22Requests%22:%20%7B%22request1%22:%20%7B%22RoleName%22:%20%22AliyunConsumeDump2OSSRole%22,%20%22TemplateId%22:%20%22Dump2OSSRole%22%7D%7D,%20%22ReturnUrl%22:%20%22https:%2F%2Fusercenter2.aliyun.com%22,%20%22Service%22:%20%22Consume%22%7D) permission must be granted to the subordinate partner account. 
        # 
        # If the subscription is made by a partner and the files are pushed to the OSS bucket of the partner account, the [AliyunConsumeDump2OSSRole](https://ram.console.aliyun.com/?spm=api-workbench.API%20Document.0.0.68c71e0fhmTSJp#/role/authorize?request=%7B%22Requests%22:%20%7B%22request1%22:%20%7B%22RoleName%22:%20%22AliyunConsumeDump2OSSRole%22,%20%22TemplateId%22:%20%22Dump2OSSRole%22%7D%7D,%20%22ReturnUrl%22:%20%22https:%2F%2Fusercenter2.aliyun.com%22,%20%22Service%22:%20%22Consume%22%7D) permission must be granted to the partner account.
        # 
        # This parameter is required.
        self.bucket_owner_id = bucket_owner_id
        # The name of the OSS bucket that stores the bills.
        # 
        # This parameter is required.
        self.subscribe_bucket = subscribe_bucket
        # The threshold for the number of bill data rows in a single file. If the number of rows exceeds this threshold, the data is automatically split into multiple files. The naming convention for the split files is `uid_billType_billCycle_SquenceNo_fileNo`.
        # 
        # If the file names are identical except for the fileNo parameter, the files are considered to be of the same billing cycle and the same type, and are multiple files generated due to splitting.
        self.subscribe_segment_size = subscribe_segment_size
        # The subscription type. Valid values: 
        # - EndUserInstanceDaily: customer instance daily bill.
        # - EndUserlnstanceMonthly: customer instance monthly bill.
        # - PartnerInstanceDaily: partner instance daily bill.
        # - PartnerInstanceMonthly: partner instance monthly bill.
        # 
        # This parameter is required.
        self.subscribe_type = subscribe_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.begin_billing_cycle is not None:
            result['BeginBillingCycle'] = self.begin_billing_cycle

        if self.bill_format is not None:
            result['BillFormat'] = self.bill_format

        if self.bucket_owner_id is not None:
            result['BucketOwnerId'] = self.bucket_owner_id

        if self.subscribe_bucket is not None:
            result['SubscribeBucket'] = self.subscribe_bucket

        if self.subscribe_segment_size is not None:
            result['SubscribeSegmentSize'] = self.subscribe_segment_size

        if self.subscribe_type is not None:
            result['SubscribeType'] = self.subscribe_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BeginBillingCycle') is not None:
            self.begin_billing_cycle = m.get('BeginBillingCycle')

        if m.get('BillFormat') is not None:
            self.bill_format = m.get('BillFormat')

        if m.get('BucketOwnerId') is not None:
            self.bucket_owner_id = m.get('BucketOwnerId')

        if m.get('SubscribeBucket') is not None:
            self.subscribe_bucket = m.get('SubscribeBucket')

        if m.get('SubscribeSegmentSize') is not None:
            self.subscribe_segment_size = m.get('SubscribeSegmentSize')

        if m.get('SubscribeType') is not None:
            self.subscribe_type = m.get('SubscribeType')

        return self

