# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class GetIndexMonitorResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: Any = None,
        message: str = None,
        request_id: str = None,
        status: int = None,
        success: bool = None,
    ):
        # The status code.
        self.code = code
        # The core data object of the response.
        # 
        # **pipelineCommercialType** (String): The knowledge base edition.
        # 
        # - standard: Standard Edition.
        # 
        # - enterprise: Ultimate Edition.
        # 
        # **storageMonitorData** (Object): The storage monitoring data of the knowledge base.
        # 
        # - indexStorageLimit (Number): The index storage quota of the knowledge base, in GB.
        # 
        # - indexStorageUsage (Number): The current index storage usage of the knowledge base, in GB.
        # 
        # **pipelineCommercialCu** (Integer): The RCU of the Ultimate Edition knowledge base, such as 2.
        # 
        # **qpsMonitorData** (Object): The retrieve (QPS) aggregation monitoring data of the knowledge base over the entire query period.
        # 
        # - peakQps (Integer): The peak QPS over the entire period.
        # 
        # - totalRequests (Integer): The total number of requests over the entire period.
        # 
        # - avgQpsOfActiveSeconds (Number): The average QPS of all active seconds (seconds with invoke operations) over the entire period.
        # 
        # - monitorData (Array): The detailed monitoring data array divided by time windows. Each object in the array represents the statistics information of a time window.
        # 
        # 
        #     <details>
        #     <summary>Sub property</summary>
        #     
        #     - successData (Object): The statistics information of successful requests within the window.
        # 
        #     - limitData (Object): The statistics information of throttled requests within the window.
        # 
        #     - failData (Object): The statistics information of failed invoke operations within the window.
        # 
        #     - peakQpsInWindowRange (Integer): The total peak QPS (successful + throttled + failed) within the window.
        # 
        #     - totalRequests (Integer): The total number of requests (successful + throttled + failed) within the window.
        # 
        #     - windowRange (Integer): The start time of the time window (UNIX timestamp in seconds).
        # 
        #     - windowRangeEnd (Integer): The end time of the time window (UNIX timestamp in seconds).
        # 
        #     - avgQpsOfActiveSeconds (Number): The average QPS of active seconds within the window.
        # 
        #     **The internal structures of successData, limitData, and failData are identical, as follows:**
        # 
        #     - peakQpsInWindowRange (Integer): The peak QPS for the corresponding status.
        # 
        #     - totalRequests (Integer): The total number of requests for the corresponding status.
        # 
        #     - avgQpsOfActiveSeconds (Number): The average QPS of active seconds for the corresponding status.
        # 
        #     </details>
        self.data = data
        # The status message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The status code returned by the operation.
        self.status = status
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

