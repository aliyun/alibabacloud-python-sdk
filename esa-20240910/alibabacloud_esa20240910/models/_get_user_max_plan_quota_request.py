# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetUserMaxPlanQuotaRequest(DaraModel):
    def __init__(
        self,
        quota_name: str = None,
    ):
        # The name of the plan quota. Valid values:
        # 
        # - **waf:phase:http_anti_scan:actions**: WAF scan protection - action enumeration.
        # - **waf:phase:http_bot:actions**: WAF bot management - all action enumerations.
        # - **waf:phase:http_bot:http_custom_cc_dev:characteristic:fields**: WAF bot management - custom device rate limiting statistical object enumeration.
        # - **waf:phase:http_bot:http_custom_cc_ip:characteristic:fields**: WAF bot management - custom IP rate limiting statistical object enumeration.
        # - ****waf:phase:http_bot:match:symbols****: WAF bot management - match symbol enumeration.
        # - **waf:phase:http_bot:http_custom_cc:characteristic:fields**: WAF bot management - custom session rate limiting statistical object enumeration.
        # - **waf:phase:http_bot:match:fields**: WAF bot management - match field enumeration.
        # - **waf:phase:http_whitelist:match:symbols**: WAF whitelist - match symbol enumeration.
        # - **waf:phase:http_whitelist:match:fields**: WAF whitelist - match field enumeration.
        # - **waf:phase:http_anti_scan:http_directory_traversal:characteristic:fields**: WAF scan protection - folder traverse blocking statistical object enumeration.
        # - **waf:phase:http_anti_scan:http_high_frequency:characteristic:fields**: WAF scan protection - high-frequency scan blocking statistical object enumeration.
        # - **waf:phase:http_anti_scan:match:symbols**: WAF scan protection - match symbol enumeration.
        # - **waf:phase:http_anti_scan:match:fields**: WAF scan protection - match field enumeration.
        # - **waf:phase:http_managed:actions**: WAF managed rules - action enumeration.
        # - **waf:phase:http_managed:group:reference:ids**: WAF managed rules - referenced rule group enumeration.
        # - **waf:phase:http_ratelimit:actions**: WAF rate limiting - action enumeration.
        # - **waf:phase:http_ratelimit:ttls**: WAF rate limiting - duration enumeration.
        # - **waf:phase:http_ratelimit:intervals**: WAF rate limiting - statistical duration.
        # - **waf:phase:http_ratelimit:http_ratelimit:characteristic:fields**: WAF rate limiting - control type rule - match characteristic enumeration.
        # - **waf:phase:http_ratelimit:match:symbols**: WAF rate limiting rule phase match symbol enumeration.
        # - **waf:phase:http_ratelimit:match:fields**: WAF rate limiting rule phase match field enumeration.
        # - **waf:phase:http_custom:actions**: WAF custom rule phase action enumeration.
        # - **waf:phase:http_custom:match:symbols**: WAF custom rule phase match symbol enumeration.
        # - **waf:phase:http_custom:match:fields**: WAF custom rule phase match fields.
        # - **waiting_room|queuing_method**: Waiting room - queuing method.
        # - **origin_rules|origin_scheme**: Back-to-origin rules - back-to-origin protocol.
        # - **origin_rules|origin_sni**: Back-to-origin rules - back-to-origin SNI.
        # - **origin_rules|origin_host**: Back-to-origin rules - back-to-origin host.
        # - **fourlayeracceleration**: Layer 4 acceleration.
        # - **rtlog_service**: Real-time log feature switch.
        # - **dashboard_traffic**: Network traffic analysis value-added capability.
        # - **custom_name_server**: Custom NS name.
        # - **waf:phase:http_bot:enable**: WAF bot management switch.
        # - **waf:phase:http_whitelist:enable**: WAF whitelist switch.
        # - **instantlog**: Whether instant log is active.
        # - **waf:phase:http_anti_scan:enable**: WAF scan protection switch.
        # - **waf:phase:http_managed:group:reference:enable**: WAF managed rules - configure referenced rule group switch.
        # - **waf:phase:http_managed:enable**: WAF managed rules switch.
        # - **waf:phase:http_ratelimit:on_hit:enable**: WAF rate limiting - apply to cached requests switch.
        # - **ddos**: DDoS instance.
        # - **waf:phase:http_ratelimit:enable**: WAF rate limiting rule phase switch.
        # - **waf:phase:http_custom:enable**: WAF custom rule phase switch.
        # - **waf:phase:all:page:reference:enable**: WAF custom response page switch.
        # - **rules_support_regex**: Whether the rule DPI engine supports regular expressions.
        # - **waiting_room_event**: Waiting room - scheduled event.
        # - **waiting_room_rule**: Waiting room - bypass waiting room.
        # - **waiting_room|json_response**: Waiting room - enable JSON response.
        # - **waiting_room|disable_session_renewal**: Waiting room - disable session renewal.
        # - **origin_rules|dns_record**: Back-to-origin rules - DNS record.
        # - **managed_transforms|add_client_geolocation_headers**: Whether the real client IP header is active in transformation rules.
        # - **tiered_cache|regional_enable**: Area cache.
        # - **real_client_ip_header**: Client IP header.
        # - **data_timerange**: Data query time in minutes.
        # - **cache_rules|edge_cache_ttl**: Cache - edge TTL.
        # - **cache_rules|browser_cache_ttl**: Cache - browser TTL.
        # - **fourLayerRecordCount**: Record count limit for Layer 4 acceleration.
        # - **waitingroomRuleCount**: Number of rules corresponding to a waitingRoomId.
        # - **waitingroomEventCount**: Number of events corresponding to a waitingRoomId.
        # - **waitingroom_custom_pathhost**: Waiting room - hostname and path.
        # - **er_routers**: function routing.
        # - **cache_rules|rule_quota**: Cache rules.
        # - **configuration_rules|rule_quota**: Configuration rules.
        # - **redirect_rules|rule_quota**: Redirect rules.
        # - **compression_rules|rule_quota**: Compression rules.
        # - **origin_rules|rule_quota**: Back-to-origin rules.
        # - **waf:phase:http_bot:rulesets_per_instance:less_than_or_equal**: WAF bot management - maximum number of rule groups per instance.
        # - **waf:phase:http_whitelist:rules_per_instance:less_than_or_equal**: WAF whitelist - maximum number of rules per instance.
        # - **rtlog_quota**: Quota for the number of real-time log push nodes.
        # - **waf:phase:http_anti_scan:rulesets_per_instance:less_than_or_equal**: WAF scan protection - maximum number of rule groups per instance.
        # - **ddos_instance**: Number of DDoS instances.
        # - **waf:phase:http_ratelimit:rules_per_instance:less_than_or_equal**: Maximum number of WAF rate limiting rules.
        # - **waf:phase:http_custom:rules_per_instance:less_than_or_equal**: WAF custom rule phase - maximum number of rules per instance.
        # - **ruleNestedConditionalCount**: Number of rule nesting levels.
        # - **waiting_room**: Waiting room.
        # - **transition_rule**: Transformation rules.
        # - **customHttpCert**: Number of custom certificates.
        # - **free_cert**: Number of free certificates.
        # - **preload**: Prefetch.
        # - **refresh_cache_tag**: Refresh - cache tag.
        # - **refresh_ignore_param**: Refresh - refresh without parameters.
        # - **refresh_directory**: Refresh - refresh by folder.
        # - **refresh_hostname**: Refresh - refresh by hostname.
        # - **refresh_all**: Refresh - purge all caches.
        # - **refresh_file**: URL refresh.
        # - **wildcard**: Number of wildcard domain names.
        # - **recordCount**: Number of Layer 7 records.
        # - **siteCount**: Number of sites.
        # - **https|rule_quota**: Number of SSL/TLS rules.
        # 
        # > Currently, you can only specify data_timerange (data query time, in minutes) for this parameter. The other quota names listed above are not within the enumeration scope of this parameter and cannot be used as input.
        # 
        # This parameter is required.
        self.quota_name = quota_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.quota_name is not None:
            result['QuotaName'] = self.quota_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('QuotaName') is not None:
            self.quota_name = m.get('QuotaName')

        return self

