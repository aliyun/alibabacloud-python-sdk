2026-12-29 Version: 9.1.0
- Support API travelokaBook.
- Support API travelokaBookingSummary.
- Support API travelokaBulkRoomList.
- Support API travelokaCancel.
- Support API travelokaHotelList.
- Support API travelokaHotelOperationV2.
- Support API travelokaIssue.
- Support API travelokaIssueCheck.
- Support API travelokaRoomList.


2026-12-09 Version: 9.0.1
- Update API TicketPageQueryProduct: add response parameters Body.Data.Products.$.Description.
- Update API TicketQueryProduct: add response parameters Body.Data.Product.Description.


2026-09-26 Version: 9.0.0
- Update API TicketPageQueryProduct: add response parameters Body.Data.Products.$.SellerAgent.
- Update API TicketPageQueryProduct: delete response parameters Body.Data.Products.$.SupplierName.
- Update API TicketQueryProduct: add response parameters Body.Data.Product.SellerAgent.
- Update API TicketQueryProduct: delete response parameters Body.Data.Product.SupplierName.


2026-09-24 Version: 8.1.4
- Generated python 2023-01-17 for airticketOpen.

2026-09-11 Version: 8.1.3
- Update API Enrich: add response parameters Body.data.solution_list.$.journey_list.$.segment_list.$.fare_basis.
- Update API Pricing: add response parameters Body.data.solution.journey_list.$.segment_list.$.fare_basis.
- Update API Search: add response parameters Body.data.solution_list.$.journey_list.$.segment_list.$.fare_basis.
- Update API StandardSearch: add response parameters Body.data.solution_list.$.journey_list.$.segment_list.$.fare_basis.


2026-09-02 Version: 9.0.0
- Update API globalHotelBatchGetHotelDetail: add response parameters Body.Data.Hotels.$.Facilities.$.SubItems.
- Update API globalHotelBatchGetHotelDetail: add response parameters Body.Data.Hotels.$.RoomTypes.$.BedGroups.
- Update API globalHotelBatchGetHotelDetail: add response parameters Body.Data.Hotels.$.RoomTypes.$.Facilities.
- Update API globalHotelBatchGetHotelDetail: delete response parameters Body.Data.Hotels.$.RoomTypes.$.BedType.


2026-08-21 Version: 8.1.1
- Generated python 2023-01-17 for airticketOpen.

2026-08-12 Version: 8.0.2
- Generated python 2023-01-17 for airticketOpen.

2026-08-12 Version: 8.0.1
- Generated python 2023-01-17 for airticketOpen.

2026-08-11 Version: 8.0.0
- Update API globalHotelApplyRefund: add response parameters Body.Data.RefundOrderNo.
- Update API globalHotelApplyRefund: delete response parameters Body.Data.SellRefundOrderId.
- Update API globalHotelBatchGetHotelDetail: update response parameters Body.Data.Hotels.$.RoomTypes.$.RoomSize' type has changed.
- Update API globalHotelBatchGetHotelDetail: update response parameters Body.Data.Hotels.$.RoomTypes.$.RoomSize' format has changed.
- Update API globalHotelCancelOrRefund: add response parameters Body.Data.RefundOrderNo.
- Update API globalHotelCancelOrRefund: delete response parameters Body.Data.RefundOrderId.
- Update API globalHotelQueryAvailability: add response parameters Body.Data.Hotels.$.Offers.$.TotalPrice.
- Update API globalHotelQueryAvailability: add response parameters Body.Data.Hotels.$.Offers.$.DailyPrices.
- Update API globalHotelQueryAvailability: update response parameters Body.Data.Hotels.$.Offers.$.CancelPolicy.Penalties.$.Start' type has changed.
- Update API globalHotelQueryAvailability: update response parameters Body.Data.Hotels.$.Offers.$.CancelPolicy.Penalties.$.Start' format has changed.
- Update API globalHotelQueryAvailability: update response parameters Body.Data.Hotels.$.Offers.$.CancelPolicy.Penalties.$.End' type has changed.
- Update API globalHotelQueryAvailability: update response parameters Body.Data.Hotels.$.Offers.$.CancelPolicy.Penalties.$.End' format has changed.
- Update API globalHotelQueryAvailability: delete response parameters Body.Data.Hotels.$.Offers.$.SellingTotalPrice.
- Update API globalHotelQueryAvailability: delete response parameters Body.Data.Hotels.$.Offers.$.SellingDailyPrices.
- Update API globalHotelQueryCalendarAvailability: add response parameters Body.Data.Hotels.$.Rooms.$.LowestPrice.
- Update API globalHotelQueryCalendarAvailability: add response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.TotalPrice.
- Update API globalHotelQueryCalendarAvailability: add response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.DailyPrices.
- Update API globalHotelQueryCalendarAvailability: delete response parameters Body.Data.FailedHotels.
- Update API globalHotelQueryCalendarAvailability: delete response parameters Body.Data.Hotels.$.Rooms.$.LowestSellingPrice.
- Update API globalHotelQueryCalendarAvailability: update response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.CancelPolicy.Penalties.$.Start' type has changed.
- Update API globalHotelQueryCalendarAvailability: update response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.CancelPolicy.Penalties.$.Start' format has changed.
- Update API globalHotelQueryCalendarAvailability: update response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.CancelPolicy.Penalties.$.End' type has changed.
- Update API globalHotelQueryCalendarAvailability: update response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.CancelPolicy.Penalties.$.End' format has changed.
- Update API globalHotelQueryCalendarAvailability: delete response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.SellingTotalPrice.
- Update API globalHotelQueryCalendarAvailability: delete response parameters Body.Data.Hotels.$.Rooms.$.Offers.$.SellingDailyPrices.
- Update API globalHotelQueryOrder: add response parameters Body.Data.ItemInfo.TotalPrice.
- Update API globalHotelQueryOrder: add response parameters Body.Data.ItemInfo.DailyPrices.$.TracerId.
- Update API globalHotelQueryOrder: add response parameters Body.Data.ItemInfo.DailyPrices.$.Price.Amount.
- Update API globalHotelQueryOrder: add response parameters Body.Data.ItemInfo.DailyPrices.$.Price.TracerId.
- Update API globalHotelQueryOrder: add response parameters Body.Data.RefundOrders.$.RefundOrderNo.
- Update API globalHotelQueryOrder: update response parameters Body.Data.GmtCreate' type has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.GmtCreate' format has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.ItemInfo.CancelPolicy.Penalties.$.End' type has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.ItemInfo.CancelPolicy.Penalties.$.End' format has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.ItemInfo.CancelPolicy.Penalties.$.Start' type has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.ItemInfo.CancelPolicy.Penalties.$.Start' format has changed.
- Update API globalHotelQueryOrder: delete response parameters Body.Data.ItemInfo.DailyPrices.$.Price.Cent.
- Update API globalHotelQueryOrder: update response parameters Body.Data.ItemInfo.DailyPrices.$.Price.Currency' type has changed.
- Update API globalHotelQueryOrder: delete response parameters Body.Data.ItemInfo.DailyPrices.$.Price.Currency.
- Update API globalHotelQueryOrder: delete response parameters Body.Data.ItemInfo.SellingTotalPrice.
- Update API globalHotelQueryOrder: update response parameters Body.Data.Payment.GmtPaid' type has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.Payment.GmtPaid' format has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.RefundOrders.$.GmtCreate' type has changed.
- Update API globalHotelQueryOrder: update response parameters Body.Data.RefundOrders.$.GmtCreate' format has changed.
- Update API globalHotelQueryOrder: delete response parameters Body.Data.RefundOrders.$.SellRefundOrderNo.
- Update API globalHotelValidatePrice: add response parameters Body.Data.DailyPrices.
- Update API globalHotelValidatePrice: add response parameters Body.Data.TotalPrice.
- Update API globalHotelValidatePrice: update response parameters Body.Data.CancellationPolicies.$.Penalties.$.End' type has changed.
- Update API globalHotelValidatePrice: update response parameters Body.Data.CancellationPolicies.$.Penalties.$.End' format has changed.
- Update API globalHotelValidatePrice: update response parameters Body.Data.CancellationPolicies.$.Penalties.$.Start' type has changed.
- Update API globalHotelValidatePrice: update response parameters Body.Data.CancellationPolicies.$.Penalties.$.Start' format has changed.
- Update API globalHotelValidatePrice: delete response parameters Body.Data.Pricing.


2026-08-10 Version: 7.0.0
- Update API globalHotelBatchGetHotelDetail: add response parameters Body.Data.Hotels.$.Facilities.$.Type.
- Update API globalHotelBatchGetHotelDetail: delete response parameters Body.Data.Hotels.$.Facilities.$.FacilityId.
- Update API globalHotelQueryOrder: add response parameters Body.Data.RoomStays.$.Status.
- Update API globalHotelQueryOrder: delete response parameters Body.Data.RoomStays.$.RoomName.
- Update API globalHotelSearchCityPage: delete response parameters Body.Data.Cities.$.Type.


2026-08-03 Version: 6.1.0
- Support API applyRefund.
- Support API batchGetHotelDetail.
- Support API cancelOrRefund.
- Support API cancelOrder.
- Support API createAndPay.
- Support API createOrder.
- Support API globalHotelApplyRefund.
- Support API globalHotelBatchGetHotelDetail.
- Support API globalHotelCancelOrRefund.
- Support API globalHotelCancelOrder.
- Support API globalHotelCreateAndPay.
- Support API globalHotelCreateOrder.
- Support API globalHotelPay.
- Support API globalHotelQueryAvailability.
- Support API globalHotelQueryCalendarAvailability.
- Support API globalHotelQueryOrder.
- Support API globalHotelSearchCityPage.
- Support API globalHotelSearchHotelList.
- Support API globalHotelValidatePrice.
- Support API pay.
- Support API queryAvailability.
- Support API queryCalendarAvailability.
- Support API queryOrder.
- Support API searchCityPage.
- Support API searchHotelList.
- Support API validatePrice.


2026-08-03 Version: 6.0.3
- Generated python 2023-01-17 for airticketOpen.

2026-07-24 Version: 6.0.2
- Update API ChangeDetail: add response parameters Body.data.change_fee_details.$.change_fee.suez_service_fee.
- Update API ChangeDetailListOfOrderNum: add response parameters Body.data.list.$.change_fee_details.$.change_fee.suez_service_fee.
- Update API RefundDetail: add response parameters Body.data.passenger_refund_details.$.refund_fee.ancillary_refund_to_buyer_money.
- Update API RefundDetail: add response parameters Body.data.passenger_refund_details.$.refund_fee.suez_service_fee.


2025-11-18 Version: 6.0.1
- Generated python 2023-01-17 for airticketOpen.

2025-11-18 Version: 6.0.0
- Support API StandardSearch.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.carry_length.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.carry_width.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.carry_height.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.carry_sum_of_length_width_height.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.length.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.width.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.height.
- Update API OrderDetail: add response parameters Body.data.baggage_allowance_map.sum_of_length_width_height.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_length.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_width.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_height.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_sum_of_length_width_height.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.length.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.width.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.height.
- Update API OrderDetail: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.sum_of_length_width_height.
- Update API OrderDetail: delete response parameters Body.data.solution.product_type_description.
- Update API OrderDetail: delete response parameters Body.data.solution.refund_ticket_coupon_description.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_length.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_width.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_height.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_sum_of_length_width_height.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.length.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.width.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.height.
- Update API Pricing: add response parameters Body.data.solution.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.sum_of_length_width_height.
- Update API Pricing: delete response parameters Body.data.solution.product_type_description.
- Update API Pricing: delete response parameters Body.data.solution.refund_ticket_coupon_description.


2025-11-07 Version: 5.0.2
- Generated python 2023-01-17 for airticketOpen.

2025-11-06 Version: 5.0.1
- Update API Enrich: add request parameters journey_param_list.$.segment_param_list.$.departure_date.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_length.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_width.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_height.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.carry_sum_of_length_width_height.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.length.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.width.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.height.
- Update API Enrich: add response parameters Body.data.solution_list.$.segment_baggage_mapping_list.$.passenger_baggage_allowance_mapping.sum_of_length_width_height.


2025-10-24 Version: 5.0.0
- Update API Enrich: add response parameters Body.data.solution_list.$.solution_attribute.issue_time_info.
- Update API Enrich: delete response parameters Body.data.solution_list.$.product_type_description.
- Update API Enrich: delete response parameters Body.data.solution_list.$.refund_ticket_coupon_description.
- Update API OrderDetail: add response parameters Body.data.solution.solution_attribute.
- Update API Pricing: add response parameters Body.data.solution.solution_attribute.
- Update API Search: add response parameters Body.data.solution_list.$.solution_attribute.issue_time_info.
- Update API Search: delete response parameters Body.data.solution_list.$.product_type_description.
- Update API Search: delete response parameters Body.data.solution_list.$.refund_ticket_coupon_description.


2025-10-14 Version: 4.0.7
- Update API Book: add response parameters Body.data.order_list.$.order_attribute.
- Update API Book: add response parameters Body.error_data.order_list.$.order_attribute.
- Update API ChangeConfirm: add response parameters Body.data.pay_time.
- Update API Ticketing: add response parameters Body.data.pay_time.


2025-07-10 Version: 4.0.6
- Generated python 2023-01-17 for airticketOpen.

2025-07-10 Version: 4.0.6
- Generated python 2023-01-17 for airticketOpen.

2025-06-17 Version: 4.0.5
- Generated python 2023-01-17 for airticketOpen.

2025-06-16 Version: 4.0.4
- Update API Enrich: add response parameters Body.data.solution_list.$.solution_attribute.
- Update API Search: add response parameters Body.data.solution_list.$.solution_attribute.


2025-01-09 Version: 4.0.3
- Update API Search: update param search_control_options.


2024-12-16 Version: 4.0.2
- Update API Enrich: update param journey_param_list.


2024-11-25 Version: 4.0.1
- Generated python 2023-01-17 for airticketOpen.

2024-11-21 Version: 4.0.0
- Update API CollectFlightLowestPrice: add param lowest_price_flight_info_list.
- Update API CollectFlightLowestPrice: delete param lowestPriceFlightList.


2024-11-14 Version: 3.5.1
- Generated python 2023-01-17 for airticketOpen.

2024-11-13 Version: 3.5.0
- Support API CollectFlightLowestPrice.


2024-10-29 Version: 3.4.2
- Update API ChangeApply: update param changed_journeys.


2024-09-20 Version: 3.4.1
- Update API Search: add param search_control_options.


2024-01-22 Version: 3.4.0
- Generated python 2023-01-17 for airticketOpen.

2024-01-22 Version: 3.3.0
- Generated python 2023-01-17 for airticketOpen.

2024-01-19 Version: 3.2.0
- Generated python 2023-01-17 for airticketOpen.

2024-01-18 Version: 3.1.0
- Generated python 2023-01-17 for airticketOpen.

2023-09-12 Version: 3.0.2
- Generated python 2023-01-17 for airticketOpen.

2023-08-04 Version: 3.0.1
- Generated python 2023-01-17 for airticketOpen.

2023-07-05 Version: 3.0.0
- Generated python 2023-01-17 for airticketOpen.

2023-06-02 Version: 2.0.1
- Generated python 2023-01-17 for airticketOpen.

2023-06-01 Version: 2.0.0
- Generated python 2023-01-17 for airticketOpen.

2023-05-18 Version: 1.0.6
- Generated python 2023-01-17 for airticketOpen.

2023-05-11 Version: 1.0.0
- Generated python 2023-01-17 for airticketOpen.

