# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class QueryModelUsageListResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.QueryModelUsageListResponseBodyData] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The model usage details on the current page. An empty list is returned if no models match or the page number exceeds the result range. An empty list is also returned for 24h or 1d queries without specified start and end dates when no statistical results are available. For other windows or custom date ranges, no valid list data is provided when no statistical results are available. The absence of statistical results does not directly indicate that no actual calls were made.
        self.data = data
        # The page number of this query, starting from 1.
        self.page_number = page_number
        # The page size used for this query. The actual number of returned entries may be less than this value.
        self.page_size = page_size
        # The unique identifier of this request, used to locate and troubleshoot request issues.
        self.request_id = request_id
        # The total number of models used for pagination. When statistical results are available, it returns the number of models that meet the model type and keyword conditions. This may include models with 0 calls within the selected date range, so it is not necessarily equal to ActiveModelCount.
        # 
        # **When no statistical results are available within the query range, this value returns 0. You cannot determine that the business has no models or no actual calls based solely on TotalCount=0.**
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.QueryModelUsageListResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class QueryModelUsageListResponseBodyData(DaraModel):
    def __init__(
        self,
        avg_ttft_ms: int = None,
        cache_hit_rate: float = None,
        call_count: int = None,
        context_window: int = None,
        credit_multiplier: main_models.QueryModelUsageListResponseBodyDataCreditMultiplier = None,
        description: str = None,
        explicit_cache_creation_points_rate: float = None,
        explicit_cache_hit_points_rate: float = None,
        failure_count: int = None,
        feature_list: List[str] = None,
        icon_url: str = None,
        implicit_cache_hit_points_rate: float = None,
        input_points_rate: float = None,
        is_new: bool = None,
        llm_code: str = None,
        max_output: int = None,
        model_brand_name: str = None,
        model_name: str = None,
        normal_input_points_rate: float = None,
        output_points_rate: float = None,
        points_consumption: float = None,
        success_rate: float = None,
        tool_call_points_rate: float = None,
        ttft_p95ms: int = None,
    ):
        # The average time to first token (TTFT), which is the total duration of valid TTFT samples divided by the number of samples, in milliseconds, rounded to the nearest integer. This field is empty when no valid samples are available. It does not represent the total time taken for a complete response.
        self.avg_ttft_ms = avg_ttft_ms
        # The proportion of cached input usage to the total input usage, expressed as a decimal between 0 and 1. For example, 0.86 indicates 86%. It is not the proportion of requests that hit the cache. This field is empty when the basic usage is incomplete or the total input usage is 0. The return value is rounded to a maximum of 8 decimal places.
        self.cache_hit_rate = cache_hit_rate
        # The total number of model calls within the query range, including both successful and failed calls.
        self.call_count = call_count
        # The maximum context length of the model, in tokens. This field is empty when no model information is available.
        self.context_window = context_window
        # The display range of the credit consumption multiplier, in multiples. It is used to display price hints and is not used to recalculate the PointsConsumption returned by this API operation.
        # 
        # - If Min and Max are equal, it indicates a fixed multiplier.
        # - If Max is greater than Min, it indicates a multiplier range.
        # - If Max is empty, it indicates a starting multiplier of Min.
        # - If the entire object is empty, it indicates that the model does not participate in credit billing or no multiplier information is available. An empty value for this field alone cannot determine whether actual charges apply.
        self.credit_multiplier = credit_multiplier
        # The description of the model. The display language is affected by Language. This field is empty when no description is available.
        self.description = description
        # The proportion of explicit cache creation credits to the total credits. This field is empty when it cannot be calculated.
        self.explicit_cache_creation_points_rate = explicit_cache_creation_points_rate
        # The proportion of explicit cache hit credits to the total credits. This field is empty when it cannot be calculated.
        self.explicit_cache_hit_points_rate = explicit_cache_hit_points_rate
        # The number of failed calls within the query range, including failed calls that are throttled.
        self.failure_count = failure_count
        # The list of model capability tags. The display language is affected by Language. Capabilities without a configured display name retain their original codes. An empty list is returned when no capability information is available. The tags are extensible, not a fixed enumeration, and do not imply that all capabilities can be called through this API operation.
        self.feature_list = feature_list
        # The URL of the model brand icon. This field is empty when no brand icon is available. The example URL only illustrates the URL format and is not a fixed download address.
        self.icon_url = icon_url
        # The proportion of implicit cache hit credits to the total credits. This field is empty when it cannot be calculated.
        self.implicit_cache_hit_points_rate = implicit_cache_hit_points_rate
        # The proportion of input credits to the total consumed credits, expressed as a decimal between 0 and 1. For example, 0.739 indicates 73.9%. This field is provided only when the input and output credit details are complete, the values are valid, and the total credits are greater than 0. Otherwise, it is empty. The proportion is rounded to a maximum of 8 decimal places. The sum of input and output credits may be less than the total credits. Additionally, a minor rounding error may occur when adding this value to OutputPointsRate. Do not calculate other credits or verify bills based solely on the sum of the proportions.
        self.input_points_rate = input_points_rate
        # The new model tag. The current version does not provide this tag. Ignore this field and do not use it to determine whether a model is newly released.
        self.is_new = is_new
        # The identifier or code of the model, used to identify the model and associate usage and model information. The return value is an open string and should not be hardcoded as an enumeration on the client side.
        self.llm_code = llm_code
        # The maximum output length for a single generation of the model, in tokens. This field is empty when no model information is available.
        self.max_output = max_output
        # The display name of the model brand. The display language is affected by Language. This field is empty when no brand information is available.
        self.model_brand_name = model_brand_name
        # The display name of the model. The display language is affected by Language. LlmCode is returned when no name is available. The name is subject to change, so the model code should be used when associating data.
        self.model_name = model_name
        # The proportion of normal input credits to the total credits. This field is empty when it cannot be calculated.
        self.normal_input_points_rate = normal_input_points_rate
        # The proportion of output credits to the total consumed credits, expressed as a decimal between 0 and 1. For example, 0.261 indicates 26.1%. This field is provided only when the input and output credit details are complete, the values are valid, and the total credits are greater than 0. Otherwise, it is empty. The proportion is rounded to a maximum of 8 decimal places, and a minor rounding error may occur when adding this value to InputPointsRate.
        self.output_points_rate = output_points_rate
        # The actual credits consumed within the query range. The return value can be displayed directly without further conversion. CreditMultiplier is only used to display the multiplier and should not be multiplied by this value.
        self.points_consumption = points_consumption
        # The number of successful calls divided by the total number of calls, expressed as a decimal between 0 and 1, not a percentage. This field is empty when the number of calls is 0. Multiply this value by 100 to display it as a percentage. The return value is rounded to a maximum of 8 decimal places.
        self.success_rate = success_rate
        # The proportion of tool calling credits to the total credits. This field is empty when it cannot be calculated.
        self.tool_call_points_rate = tool_call_points_rate
        # The 95th percentile value of the time to first token (TTFT), in milliseconds. This field is provided only when corresponding data exists in a fixed statistical window. **It is empty when custom start and end dates are passed, even if the start and end dates are the same.** The value 700 in the field table is an example under a fixed statistical window and does not apply to custom date ranges.
        self.ttft_p95ms = ttft_p95ms

    def validate(self):
        if self.credit_multiplier:
            self.credit_multiplier.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avg_ttft_ms is not None:
            result['AvgTtftMs'] = self.avg_ttft_ms

        if self.cache_hit_rate is not None:
            result['CacheHitRate'] = self.cache_hit_rate

        if self.call_count is not None:
            result['CallCount'] = self.call_count

        if self.context_window is not None:
            result['ContextWindow'] = self.context_window

        if self.credit_multiplier is not None:
            result['CreditMultiplier'] = self.credit_multiplier.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.explicit_cache_creation_points_rate is not None:
            result['ExplicitCacheCreationPointsRate'] = self.explicit_cache_creation_points_rate

        if self.explicit_cache_hit_points_rate is not None:
            result['ExplicitCacheHitPointsRate'] = self.explicit_cache_hit_points_rate

        if self.failure_count is not None:
            result['FailureCount'] = self.failure_count

        if self.feature_list is not None:
            result['FeatureList'] = self.feature_list

        if self.icon_url is not None:
            result['IconUrl'] = self.icon_url

        if self.implicit_cache_hit_points_rate is not None:
            result['ImplicitCacheHitPointsRate'] = self.implicit_cache_hit_points_rate

        if self.input_points_rate is not None:
            result['InputPointsRate'] = self.input_points_rate

        if self.is_new is not None:
            result['IsNew'] = self.is_new

        if self.llm_code is not None:
            result['LlmCode'] = self.llm_code

        if self.max_output is not None:
            result['MaxOutput'] = self.max_output

        if self.model_brand_name is not None:
            result['ModelBrandName'] = self.model_brand_name

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.normal_input_points_rate is not None:
            result['NormalInputPointsRate'] = self.normal_input_points_rate

        if self.output_points_rate is not None:
            result['OutputPointsRate'] = self.output_points_rate

        if self.points_consumption is not None:
            result['PointsConsumption'] = self.points_consumption

        if self.success_rate is not None:
            result['SuccessRate'] = self.success_rate

        if self.tool_call_points_rate is not None:
            result['ToolCallPointsRate'] = self.tool_call_points_rate

        if self.ttft_p95ms is not None:
            result['TtftP95Ms'] = self.ttft_p95ms

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvgTtftMs') is not None:
            self.avg_ttft_ms = m.get('AvgTtftMs')

        if m.get('CacheHitRate') is not None:
            self.cache_hit_rate = m.get('CacheHitRate')

        if m.get('CallCount') is not None:
            self.call_count = m.get('CallCount')

        if m.get('ContextWindow') is not None:
            self.context_window = m.get('ContextWindow')

        if m.get('CreditMultiplier') is not None:
            temp_model = main_models.QueryModelUsageListResponseBodyDataCreditMultiplier()
            self.credit_multiplier = temp_model.from_map(m.get('CreditMultiplier'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExplicitCacheCreationPointsRate') is not None:
            self.explicit_cache_creation_points_rate = m.get('ExplicitCacheCreationPointsRate')

        if m.get('ExplicitCacheHitPointsRate') is not None:
            self.explicit_cache_hit_points_rate = m.get('ExplicitCacheHitPointsRate')

        if m.get('FailureCount') is not None:
            self.failure_count = m.get('FailureCount')

        if m.get('FeatureList') is not None:
            self.feature_list = m.get('FeatureList')

        if m.get('IconUrl') is not None:
            self.icon_url = m.get('IconUrl')

        if m.get('ImplicitCacheHitPointsRate') is not None:
            self.implicit_cache_hit_points_rate = m.get('ImplicitCacheHitPointsRate')

        if m.get('InputPointsRate') is not None:
            self.input_points_rate = m.get('InputPointsRate')

        if m.get('IsNew') is not None:
            self.is_new = m.get('IsNew')

        if m.get('LlmCode') is not None:
            self.llm_code = m.get('LlmCode')

        if m.get('MaxOutput') is not None:
            self.max_output = m.get('MaxOutput')

        if m.get('ModelBrandName') is not None:
            self.model_brand_name = m.get('ModelBrandName')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('NormalInputPointsRate') is not None:
            self.normal_input_points_rate = m.get('NormalInputPointsRate')

        if m.get('OutputPointsRate') is not None:
            self.output_points_rate = m.get('OutputPointsRate')

        if m.get('PointsConsumption') is not None:
            self.points_consumption = m.get('PointsConsumption')

        if m.get('SuccessRate') is not None:
            self.success_rate = m.get('SuccessRate')

        if m.get('ToolCallPointsRate') is not None:
            self.tool_call_points_rate = m.get('ToolCallPointsRate')

        if m.get('TtftP95Ms') is not None:
            self.ttft_p95ms = m.get('TtftP95Ms')

        return self

class QueryModelUsageListResponseBodyDataCreditMultiplier(DaraModel):
    def __init__(
        self,
        max: float = None,
        min: float = None,
    ):
        # The upper limit of the credit multiplier, in multiples. If it is empty, it indicates that the multiplier starts from Min without a specified upper limit.
        self.max = max
        # The lower limit of the credit multiplier, in multiples. If it is equal to Max, it indicates a fixed multiplier.
        self.min = min

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max is not None:
            result['Max'] = self.max

        if self.min is not None:
            result['Min'] = self.min

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Max') is not None:
            self.max = m.get('Max')

        if m.get('Min') is not None:
            self.min = m.get('Min')

        return self

