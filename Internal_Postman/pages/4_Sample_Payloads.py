import streamlit as st
import json

if not st.session_state.get("logged_in"):
    st.error("Access denied. Please log in from the main page.")
    st.stop()

st.set_page_config(page_title="Sample Payloads", layout="wide")

st.header("Sample JSON Payloads")
st.write("Select a scenario to view its payload. Use the copy icon in the top right of the JSON viewer to copy the data.")
st.markdown("---")

UAE_PAYLOADS = {
    "1. Standard Credit Note": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000000",
"id": "UAE-CN-97",
"uuid": "f35b2ac5-ec6d-4411-a9fc-3164ac65c73d",
"issueDate": "2026-05-12",
"dueDate": "2026-05-12",
"invoiceTypeCode": {
"value": "381"
},
"invoiceTransactionTypeCode": "00000000",
"documentCurrencyCode": "AED",
"discrepancyResponse": {
"responseCode": "DL8.61.1.A"
},
"billingReference": [
{
"additionalDocumentReference": {
"id": "UAE-SI-125",
"issueDate": "2026-05-12"
}
}
],
"accountingSupplierParty": {
"party": {
"endPointID": {
"value": "100099099000003",
"schemeID": "0235"
},
"partyName": {
"name": "XYZ Ltd"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"additionalStreetName": "Jebel Ali",
"buildingNumber": "",
"cityName": "Dubai",
"postalZone": "52687",
"countrySubentity": "DXB",
"addressLine": [
{
"line": "1 Sheikh Mohammed bin Rashid Blvd - Downtown"
},
{
"line": "Jebel Ali"
}
],
"country": {
"identificationCode": {
"countryCode": "ARE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100099099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"value": "78419851234567N",
"schemeAgencyID": "TL",
"schemeAgencyName": "Commercial/Trade license"
}
},
"contact": {
"name": "",
"telephone": "",
"electronicMail": ""
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"value": "100500099000003",
"schemeID": "0235"
},
"partyName": {
"name": "ABC LLC"
},
"partyIdentification": [
{
"id": {
"value": "100500099000003"
}
}
],
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali",
"additionalStreetName": "South Freezone",
"buildingNumber": "",
"cityName": "Dubai",
"postalZone": "261873",
"countrySubentity": "DXB",
"addressLine": [
{
"line": "Exit 18, Plot No. S21317 - Mina Jebel Ali"
},
{
"line": "South Freezone"
}
],
"country": {
"identificationCode": {
"countryCode": "ARE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100500099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC",
"companyID": {
"value": "78419851234567N",
"schemeAgencyID": "TL",
"schemeAgencyName": "Commercial/Trade license"
}
},
"contact": {
"name": "",
"telephone": "",
"electronicMail": ""
}
}
},
"paymentTerms": {
"note": "Payment due within 30 days"
},
"allowanceCharge": [],
"taxTotal": [
{
"taxAmount": {
"value": 0,
"currencyID": "AED"
},
"taxSubtotal": [
{
"taxableAmount": {
"value": 0,
"currencyID": "AED"
},
"taxAmount": {
"value": 0,
"currencyID": "AED"
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"value": 0,
"currencyID": "AED"
},
"taxExclusiveAmount": {
"value": 0,
"currencyID": "AED"
},
"taxInclusiveAmount": {
"value": 0,
"currencyID": "AED"
},
"allowanceTotalAmount": {
"value": 0,
"currencyID": "AED"
},
"chargeTotalAmount": {
"value": 0,
"currencyID": "AED"
},
"prepaidAmount": {
"value": 0,
"currencyID": "AED"
},
"payableRoundingAmount": {
"value": 0,
"currencyID": "AED"
},
"payableAmount": {
"value": 0,
"currencyID": "AED"
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 0,
"unitCode": "H87"
},
"lineExtensionAmount": {
"value": 0,
"currencyID": "AED"
},
"allowanceCharge": [],
"item": {
"description": "22K Gold Chain",
"name": "Gold Necklace",
"sellersItemIdentification": {
"id": {
"value": ""
}
},
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"value": 500,
"currencyID": "AED"
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"grossPrice": {
"value": 500,
"currencyID": "AED"
},
"allowanceCharge": {
"chargeIndicator": false,
"amount": {
"value": 0,
"currencyID": "AED"
},
"baseAmount": {
"value": 500,
"currencyID": "AED"
}
}
},
"taxTotal": {
"taxAmount": {
"value": 0,
"currencyID": "AED"
}
},
"itemPriceExtension": {
"amount": {
"value": 0,
"currencyID": "AED"
},
"taxTotal": {
"taxAmount": {
"value": 0,
"currencyID": "AED"
} } } } ] }""",

    "2. Commercial CN": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000000",
"id": "Commercial CN-87987",
"uuid": "f35b2ac5-ec6d-4411-a9fc-3164ac65c73d",
"issueDate": "2026-05-12",
"dueDate": "2026-05-12",
"invoiceTypeCode": {
"value": "81"
},
"invoiceTransactionTypeCode": "00000000",
"documentCurrencyCode": "AED",
"discrepancyResponse": {
"responseCode": "VD"
},
"billingReference": [
{
"additionalDocumentReference": {
"id": "UAE-SI-125",
"issueDate": "2026-05-12"
}
}
],
"accountingSupplierParty": {
"party": {
"endPointID": {
"value": "100499099000003",
"schemeID": "0235"
},
"partyName": {
"name": "XYZ Ltd"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"additionalStreetName": "Jebel Ali",
"buildingNumber": "",
"cityName": "Dubai",
"postalZone": "52687",
"countrySubentity": "DXB",
"addressLine": [
{
"line": "1 Sheikh Mohammed bin Rashid Blvd - Downtown"
},
{
"line": "Jebel Ali"
}
],
"country": {
"identificationCode": {
"countryCode": "ARE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100099099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"value": "78419851234567N",
"schemeAgencyID": "TL",
"schemeAgencyName": "Commercial/Trade license"
}
},
"contact": {
"name": "",
"telephone": "",
"electronicMail": ""
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"value": "100500099000003",
"schemeID": "0235"
},
"partyName": {
"name": "ABC LLC"
},
"partyIdentification": [
{
"id": {
"value": "100500099000003"
}
}
],
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali",
"additionalStreetName": "South Freezone",
"buildingNumber": "",
"cityName": "Dubai",
"postalZone": "261873",
"countrySubentity": "DXB",
"addressLine": [
{
"line": "Exit 18, Plot No. S21317 - Mina Jebel Ali"
},
{
"line": "South Freezone"
}
],
"country": {
"identificationCode": {
"countryCode": "ARE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100500099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC",
"companyID": {
"value": "78419851234567N",
"schemeAgencyID": "TL",
"schemeAgencyName": "Commercial/Trade license"
}
},
"contact": {
"name": "",
"telephone": "",
"electronicMail": ""
}
}
},
"paymentTerms": {
"note": "Payment due within 30 days"
},
"allowanceCharge": [],
"taxTotal": [
{
"taxAmount": {
"value": 0,
"currencyID": "AED"
},
"taxSubtotal": [
{
"taxableAmount": {
"value": 0,
"currencyID": "AED"
},
"taxAmount": {
"value": 0,
"currencyID": "AED"
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"value": 0,
"currencyID": "AED"
},
"taxExclusiveAmount": {
"value": 0,
"currencyID": "AED"
},
"taxInclusiveAmount": {
"value": 0,
"currencyID": "AED"
},
"allowanceTotalAmount": {
"value": 0,
"currencyID": "AED"
},
"chargeTotalAmount": {
"value": 0,
"currencyID": "AED"
},
"prepaidAmount": {
"value": 0,
"currencyID": "AED"
},
"payableRoundingAmount": {
"value": 0,
"currencyID": "AED"
},
"payableAmount": {
"value": 0,
"currencyID": "AED"
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 0,
"unitCode": "H87"
},
"lineExtensionAmount": {
"value": 0,
"currencyID": "AED"
},
"allowanceCharge": [],
"item": {
"description": "22K Gold Chain",
"name": "Gold Necklace",
"sellersItemIdentification": {
"id": {
"value": ""
}
},
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"value": 500,
"currencyID": "AED"
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"grossPrice": {
"value": 500,
"currencyID": "AED"
},
"allowanceCharge": {
"chargeIndicator": false,
"amount": {
"value": 0,
"currencyID": "AED"
},
"baseAmount": {
"value": 500,
"currencyID": "AED"
}
}
},
"taxTotal": {
"taxAmount": {
"value": 0,
"currencyID": "AED"
}
},
"itemPriceExtension": {
"amount": {
"value": 0,
"currencyID": "AED"
},
"taxTotal": {
"taxAmount": {
"value": 0,
"currencyID": "AED"
}
}
}
}
]
}""",

    "3. Commercial Invoice": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000000",
"id": "commercialInvoice2-Mandatory",
"uuid": "19e2c9a3-b000-4fb0-9bd5-a9c4ebda2358",
"issueDate": "2026-04-24",
"issueTime": "17:38:00",
"dueDate": "2026-04-12",
"invoiceTypeCode": {
"value": "480"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1004990990"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100499099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "10"
}
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 9800
},
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxCategory": {
"id": "O",
"percent": "0",
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 9800
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 9800
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 9800
},
"payableAmount": {
"currencyID": "AED",
"value": 9800
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 2000,
"unitCode": "H87"
},
"lineExtensionAmount": {
"currencyID": "AED",
"value": 9800
},
"item": {
"name": "Item Name",
"description": "Item Description",
"classifiedTaxCategory": [
{
"id": "O",
"percent": "0",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"value": 4.0
},
"baseQuantity": {
"quantity": 1
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 0
},
"baseAmount": {
"currencyID": "AED",
"value": 4.0
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 9800
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 0
} } } } ] }""",

    "4. Continuous Supply": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00001000",
"id": "ContinuousSupplies1-Mandatory01",
"uuid": "2175fae7-7dc2-4aea-b78b-d358f8863919",
"issueDate": "2026-03-29",
"dueDate": "2026-04-12",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1004990990"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100499099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "1",
"name": "Instrument Not Defined"
}
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxIncludedIndicator": false,
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 1000
},
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxCategory": {
"id": "Z",
"percent": 0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
}
]
}
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 1000
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 1000
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 1000
},
"chargeTotalAmount": {
"currencyID": "AED",
"value": 0
},
"payableAmount": {
"currencyID": "AED",
"value": 1000
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 10,
"unitCode": "TIP"
},
"lineExtensionAmount": {
"currencyID": "AED",
"value": 1000
},
"item": {
"name": "Item Name",
"description": "Item Description",
"commodityClassification": [
{
"itemClassificationCode": {
"listID": "HS"
}
}
],
"classifiedTaxCategory": [
{
"id": "Z",
"percent": 0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "AED",
"value": 100
},
"baseQuantity": {
"quantity": 1,
"unitCode": "TIP"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 0
},
"baseAmount": {
"currencyID": "AED",
"value": 100
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 1000
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 0
}
}
}
}
],
"invoiceTransactionTypeCode": "00001000"
}""",

    "5. Deemed Supply Mandatory": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "01000000",
"id": "AE_Test_Rishav",
"uuid": "08b06931-4698-4ff9-9862-2ebd2901a00c",
"issueDate": "2026-06-25",
"invoiceTypeCode": {
"value": "380"
},
"note": {
"value": "Tax invoice"
},
"documentCurrencyCode": "AED",
"additionalDocumentReference": [
{
"id": "Sample-05"
},
{
"id": "Sample-05"
}
],
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1000990990"
},
"partyName": {
"name": "XYZ Ltd"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"additionalStreetName": "Jebel Ali",
"cityName": "Dubai",
"postalZone": "52687",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100099099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1005010990"
},
"partyName": {
"name": "ABC LLC"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"additionalStreetName": "Mina Jebel Ali",
"cityName": "Dubai",
"postalZone": "261873",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100501099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC",
"companyID": {
"schemeAgencyID": "TL",
"schemeAgencyName": "Auth Name - Buyer",
"value": "78419851234599N"
}
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "1",
"name": "Instrument Not Defined"
}
},
"allowanceCharge": [
{
"chargeIndicator": "false",
"allowanceChargeReasonCode": "100",
"allowanceChargeReason": "Special Rebate",
"multiplierFactorNumeric": 5,
"amount": {
"currencyID": "AED",
"value": 14
},
"baseAmount": {
"currencyID": "AED",
"value": 280
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
}
],
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 13.3
},
"taxIncludedIndicator": false,
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 266
},
"taxAmount": {
"currencyID": "AED",
"value": 13.3
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 280
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 266
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 279.3
},
"allowanceTotalAmount": {
"currencyID": "AED",
"value": 14
},
"payableAmount": {
"currencyID": "AED",
"value": 279.3
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 2,
"unitCode": "H87"
},
"lineExtensionAmount": {
"currencyID": "AED",
"value": 280
},
"item": {
"name": "Item Name",
"description": "Item Description",
"additionalItemIdentification": {
"id": {
"schemeID": "SAC",
"value": "Service"
}
},
"commodityClassification": [
{
"itemClassificationCode": {
"listID": "HS",
"listVersionID": "1.0",
"value": "88098432"
},
"commodityCode": {
"value": "G"
}
}
],
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "AED",
"value": 140
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 10
},
"baseAmount": {
"currencyID": "AED",
"value": 150
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 294
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 14
} } } } ] }""",

    "6. Disclosed Agent Billing CN": """{ "customizationID": "urn:peppol:pint:billing-1@ae-1", "profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000100", "id": "Disclosed Agent Billing_Risv1221221111_CN", "uuid":
"01506abf-d824-af5e-53ee94b4203", "issueDate": "2026-03-29", "invoiceTypeCode": { "value":
"381" }, "documentCurrencyCode": "AED", "discrepancyResponse": { "responseCode": "01" },
"billingReference": [ { "additionalDocumentReference": { "id": "ORIGINAL-INV-001", "issueDate":
"2026-03-01" } } ], "accountingSupplierParty": { "party": { "endPointID": { "schemeID": "0235",
"value": "1008245654" }, "postalAddress": { "streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown", "cityName": "Dubai", "countrySubentity": "DXB", "country": {
"identificationCode": { "countryCode": "AE" } } }, "partyTaxScheme": [ { "companyID":
"100499099000003", "taxScheme": { "id": { "value": "VAT" } } } ], "partyLegalEntity": {
"registrationName": "XYZ Ltd", "companyID": { "schemeAgencyID": "EID", "value":
"78419851234567N" } } } }, "accountingCustomerParty": { "party": { "endPointID": { "schemeID":
"0193", "value": "01202401021127" }, "postalAddress": { "streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai", "cityName": "Dubai", "countrySubentity":
"DXB", "country": { "identificationCode": { "countryCode": "AE" } } }, "partyTaxScheme": [ {
"companyID": "100123456700003", "taxScheme": { "id": { "value": "VAT" } } } ],
"partyLegalEntity": { "registrationName": "ABC LLC" } } }, "sellerSupplierParty": { "party": {
"partyIdentification": [ { "id": { "value": "155667745601003" } } ] } }, "taxTotal": [ { "taxAmount": {
"currencyID": "AED", "value": 48.75 }, "taxSubtotal": [ { "taxableAmount": { "currencyID": "AED",
"value": 975 }, "taxAmount": { "currencyID": "AED", "value": 48.75 }, "taxCategory": { "id": "S",
"percent": 5, "taxScheme": { "id": { "value": "VAT" } } } } ] } ], "legalMonetaryTotal": {
"lineExtensionAmount": { "currencyID": "AED", "value": 975 }, "taxExclusiveAmount": {
"currencyID": "AED", "value": 975 }, "taxInclusiveAmount": { "currencyID": "AED", "value":
1023.75 }, "payableAmount": { "currencyID": "AED", "value": 1023.75 } }, "invoiceLine": [ { "id":
"1", "invoicedQuantity": { "quantity": 50, "unitCode": "H87" }, "lineExtensionAmount": { "value":
975 }, "item": { "name": "Item Name", "description": "Item Description", "classifiedTaxCategory": [
{ "id": "S", "percent": 5, "taxScheme": { "id": { "value": "VAT" } } } ] }, "price": { "priceAmount": {
"value": 19.5 }, "baseQuantity": { "quantity": 1 }, "allowanceCharge": { "chargeIndicator": false,
"amount": { "currencyID": "AED", "value": 0 }, "baseAmount": { "currencyID": "AED", "value": 19.5
} } }, "itemPriceExtension": { "amount": { "currencyID": "AED", "value": 1023.75 }, "taxTotal": {
"taxAmount": { "currencyID": "AED", "value": 48.75 } } } } ] }""",

    "7. Disclosed Agent Billing": """{ "customizationID": "urn:peppol:pint:billing-1@ae-1", "profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000100", "id": "ris_test_v7", "uuid":
"938809dbhchd-d824-4548-af5e-539b284b4203", "issueDate": "2026-03-29", "dueDate":
"2026-04-12", "invoiceTypeCode": { "value": "380" }, "documentCurrencyCode": "AED",
"accountingSupplierParty": { "party": { "endPointID": { "schemeID": "0235", "value":
"1008245654" }, "postalAddress": { "streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown", "cityName": "Dubai", "countrySubentity": "DXB", "country": { "identificationCode": {
"countryCode": "AE" } } }, "partyTaxScheme": [ { "companyID": "100499099000003",
"taxScheme": { "id": { "value": "VAT" } } } ], "partyLegalEntity": { "registrationName": "XYZ Ltd",
"companyID": { "schemeAgencyID": "EID", "value": "78419851234567N" } } } },
"accountingCustomerParty": { "party": { "endPointID": { "schemeID": "0193", "value":
"01202401021127" }, "postalAddress": { "streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai", "cityName": "Dubai", "countrySubentity": "DXB", "country": {
"identificationCode": { "countryCode": "AE" } } }, "partyTaxScheme": [ { "companyID":
"100123456700003", "taxScheme": { "id": { "value": "VAT" } } } ], "partyLegalEntity": {
"registrationName": "ABC LLC" } } }, "sellerSupplierParty": { "party": { "partyIdentification": [ { "id":
{ "value": "155667745601003" } } ] } }, "paymentMeans": { "paymentMeansCode": { "value": "30"
} }, "taxTotal": [ { "taxAmount": { "currencyID": "AED", "value": 48.75 }, "taxSubtotal": [ {
"taxableAmount": { "currencyID": "AED", "value": 975 }, "taxAmount": { "currencyID": "AED",
"value": 48.75 }, "taxCategory": { "id": "S", "percent": 5, "taxScheme": { "id": { "value": "VAT" } } } }
] } ], "legalMonetaryTotal": { "lineExtensionAmount": { "currencyID": "AED", "value": 975 },
"taxExclusiveAmount": { "currencyID": "AED", "value": 975 }, "taxInclusiveAmount": {
"currencyID": "AED", "value": 1023.75 }, "payableAmount": { "currencyID": "AED", "value":
1023.75 } }, "invoiceLine": [ { "id": "1", "invoicedQuantity": { "quantity": 50, "unitCode": "H87" },
"lineExtensionAmount": { "value": 975 }, "item": { "name": "Item Name", "description": "Item Description", "classifiedTaxCategory": [ { "id": "S", "percent": 5, "taxScheme": { "id": { "value":
"VAT" } } } ] }, "price": { "priceAmount": { "value": 19.5 }, "baseQuantity": { "quantity": 1 },
"allowanceCharge": { "chargeIndicator": "false", "amount": { "currencyID": "AED", "value": 0.5 },
"baseAmount": { "currencyID": "AED", "value": 20 } } }, "itemPriceExtension": { "amount": {
"currencyID": "AED", "value": 1023.75 }, "taxTotal": { "taxAmount": { "currencyID": "AED",
"value": 48.75 } } } } ] }""",

    "8. E Commerce Mandatory": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000010",
"id": "eCommerce-Mandatory",
"uuid": "0401431a-3b05-442e-95bd-2d12c2cb2296",
"issueDate": "2026-05-01",
"issueTime": "00:00:10",
"dueDate": "2026-05-12",
"invoiceTypeCode": {
"value": "380"
},
"note": {
"value": "Tax invoice"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"partyName": {
"name": "XYZ Ltd"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"additionalStreetName": "Jebel Ali",
"cityName": "Dubai",
"postalZone": "52687",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100824565400003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"partyName": {
"name": "ABC LLC"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"additionalStreetName": "Mina Jebel Ali",
"cityName": "Dubai",
"postalZone": "261873",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC",
"companyID": {
"schemeAgencyID": "TL",
"schemeAgencyName": "Auth Name - Buyer",
"value": "78419851234599N"
}
}
}
},
"delivery": {
"actualDeliveryDate": "2026-03-29",
"deliveryParty": {
"partyName": {
"name": "Delivery Party Name"
},
"postalAddress": {
"streetName": "Al Bateen Street",
"cityName": "Abu Dhabi",
"countrySubentity": "AUH",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "55",
"name": "Debit Card"
},
"cardAccount": {
"primaryAccountNumberID": "XXXXXXXXXXXX1234",
"networkID": "VISA"
}
},
"paymentTerms": {
"note": "Instant Payment"
},
"allowanceCharge": [
{
"chargeIndicator": "false",
"allowanceChargeReasonCode": "95",
"allowanceChargeReason": "Discount",
"multiplierFactorNumeric": 5,
"amount": {
"currencyID": "AED",
"value": 5
},
"baseAmount": {
"currencyID": "AED",
"value": 100
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
},
{
"chargeIndicator": "true",
"allowanceChargeReasonCode": "AAC",
"allowanceChargeReason": "Technical Modification",
"multiplierFactorNumeric": 2.5,
"amount": {
"currencyID": "AED",
"value": 2.5
},
"baseAmount": {
"currencyID": "AED",
"value": 100
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
}
],
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 5
},
"taxIncludedIndicator": false,
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 100
},
"taxAmount": {
"currencyID": "AED",
"value": 5
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 102.5
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 100
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 105
},
"allowanceTotalAmount": {
"currencyID": "AED",
"value": 5
},
"chargeTotalAmount": {
"currencyID": "AED",
"value": 2.5
},
"prepaidAmount": {
"currencyID": "AED",
"value": 0
},
"payableRoundingAmount": {
"currencyID": "AED",
"value": 0
},
"payableAmount": {
"currencyID": "AED",
"value": 105
}
},
"invoiceLine": [
{
"id": "1",
"note": [
"Please check the invoice"
],
"invoicedQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"lineExtensionAmount": {
"currencyID": "AED",
"value": 102.5
},
"allowanceCharge": [
{
"chargeIndicator": "false",
"allowanceChargeReasonCode": "95",
"allowanceChargeReason": "Discount",
"multiplierFactorNumeric": 2.5,
"amount": {
"currencyID": "AED",
"value": 2.5
},
"baseAmount": {
"currencyID": "AED",
"value": 100
}
},
{
"chargeIndicator": "true",
"allowanceChargeReasonCode": "AAC",
"allowanceChargeReason": "Technical Modification",
"multiplierFactorNumeric": 5,
"amount": {
"currencyID": "AED",
"value": 5
},
"baseAmount": {
"currencyID": "AED",
"value": 100
}
}
],
"item": {
"name": "Item Name",
"description": "Item Description",
"commodityClassification": [
{
"itemClassificationCode": {
"listID": "HS",
"listVersionID": "1.0",
"value": "11223355"
}
}
],
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5,
"perUnitAmount": {
"currencyID": "AED",
"value": 100
},
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "AED",
"value": 100
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 1
},
"baseAmount": {
"currencyID": "AED",
"value": 101
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 107.625
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 5.125
} } } } ] }""",

    "9. Export Case-mandatory": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000001",
"id": "MES25/0038-sample_export_v3",
"uuid": "19e2c9a3-b000-4fb0-9bd5-a9c4ebda2358",
"issueDate": "2026-06-02",
"dueDate": "2025-02-05",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "USD",
"taxCurrencyCode": "AED",
"taxExchangeRate": {
"sourceCurrencyCode": "USD",
"targetCurrencyCode": "AED",
"calculationRate": 3.6725
}, "additionalDocumentReference": [
{
"id": "aedtotal-incl-vat",
"documentTypeCode": "aedtotal-incl-vat",
"documentDescription": "344370.36"
}
],
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1000714608"
},
"postalAddress": {
"streetName": "JAFZA VIEW 19 OFFICE 1008",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100071460800003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "INTERPIPE M.E. FZE",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1000014608"
},
"postalAddress": {
"streetName": "78 EL GOMHORIA ST. DOWN TOWN",
"cityName": "CAIRO",
"countrySubentity": "Cairo",
"postalZone": "11111",
"country": {
"identificationCode": {
"countryCode": "EG"
}
}
},
"partyTaxScheme": [
{
"companyID": "100001460800003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "GAZELLE TRADE INDUSTRIAL AGENCIES AND SUPPLIERS (S.A.E)",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851000567N"
}
}
}
},
"delivery": {
"deliveryLocation": {
"address": {
"streetName": "78 EL GOMHORIA ST. DOWN TOWN",
"cityName": "CAIRO",
"countrySubentity": "Cairo",
"country": {
"identificationCode": {
"countryCode": "EG"
}
}
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "30"
},
"payeeFinancialAccount": {
"id": "GB39CITI18500812105985",
"financialInstitutionBranch": {
"id": "CITIGB2L"
}
}
},
"paymentTerms": {
"note": "Prepayment paid before production, 93770.01 USD payment against readiness before shipment."
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "USD",
"value": 0.00
},
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "USD",
"value": 115438.64
},
"taxAmount": {
"currencyID": "USD",
"value": 0.00
},
"taxCategory": {
"id": "Z",
"percent": 0.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
}
]
},
{
"taxAmount": {
"currencyID": "AED",
"value": 0.00
}
}
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "USD",
"value": 115438.64
},
"taxExclusiveAmount": {
"currencyID": "USD",
"value": 115438.64
},
"taxInclusiveAmount": {
"currencyID": "USD",
"value": 115438.64
},
"prepaidAmount": {
"currencyID": "USD",
"value": 21668.63
},
"payableAmount": {
"currencyID": "USD",
"value": 93770.01
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 51.332,
"unitCode": "TNE"
},
"lineExtensionAmount": {
"currencyID": "USD",
"value": 58929.14
},
"item": {
"name": "Seamless steel hot-rolled pipes for oil and gas pipelines",
"description": "Steel Grade B, 114,30 mm x 6,02mm, Article: 24-004544-005",
"classifiedTaxCategory": [
{
"id": "Z",
"percent": 0.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "USD",
"value": 1148.00
},
"baseQuantity": {
"quantity": 1,
"unitCode": "TNE"
},
"allowanceCharge": {
"chargeIndicator": false,
"amount": {
"currencyID": "USD",
"value": 0.00
},
"baseAmount": {
"currencyID": "USD",
"value": 1148.00
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "USD",
"value": 58929.14
},
"taxTotal": {
"taxAmount": {
"currencyID": "USD",
"value": 0.00
}
}
}
},
{
"id": "2",
"invoicedQuantity": {
"quantity": 50.500,
"unitCode": "TNE"
},
"lineExtensionAmount": {
"currencyID": "USD",
"value": 56509.50
},
"item": {
"name": "Seamless steel hot-rolled pipes for oil and gas pipelines",
"description": "Steel Grade B, 168,30 mm x 7,11 mm, Article: 24-004544-007",
"classifiedTaxCategory": [
{
"id": "Z",
"percent": 0.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "USD",
"value": 1119.00
},
"baseQuantity": {
"quantity": 1,
"unitCode": "TNE"
},
"allowanceCharge": {
"chargeIndicator": false,
"amount": {
"currencyID": "USD",
"value": 0.00
},
"baseAmount": {
"currencyID": "USD",
"value": 1119.00
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "USD",
"value": 56509.50
},
"taxTotal": {
"taxAmount": {
"currencyID": "USD",
"value": 0.00
}
}
}
}
]
}""",

    "10. FTZ Mandatory-Standardtax": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "10000000",
"id": "FreeTradeZone-Mandatory",
"uuid": "3666341e-86b7-4f4d-a14f-dd56d59b7606",
"issueDate": "2026-05-04",
"dueDate": "2026-05-04",
"invoiceTypeCode": {
"value": "380"
},
"note": {
"value": "Tax invoice"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"partyName": {
"name": "XYZ Ltd"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"additionalStreetName": "Jebel Ali",
"cityName": "Dubai",
"postalZone": "52687",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100824565400003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"partyName": {
"name": "ABC LLC"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"additionalStreetName": "Mina Jebel Ali",
"cityName": "Dubai",
"postalZone": "261873",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC",
"companyID": {
"schemeAgencyID": "TL",
"schemeAgencyName": "Auth Name - Buyer",
"value": "78419851234599N"
}
}
}
},
"buyerCustomerParty": {
"party": {
"partyIdentification": [
{
"id": {
"value": "189098765401003"
}
}
]
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "30",
"name": "Credit transfer"
},
"payeeFinancialAccount": {
"id": {
"value": "AE0000000001"
}
}
},
"paymentTerms": {
"note": "1 month"
},
"allowanceCharge": [
{
"chargeIndicator": "false",
"allowanceChargeReasonCode": "100",
"allowanceChargeReason": "Special Rebate",
"multiplierFactorNumeric": 5,
"amount": {
"currencyID": "AED",
"value": 3535
},
"baseAmount": {
"currencyID": "AED",
"value": 70700
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
}
],
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 3358.25
},
"taxIncludedIndicator": false,
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 67165
},
"taxAmount": {
"currencyID": "AED",
"value": 3358.25
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 70700
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 67165
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 70523.25
},
"allowanceTotalAmount": {
"currencyID": "AED",
"value": 3535
},
"payableAmount": {
"currencyID": "AED",
"value": 70523.25
}
},
"invoiceLine": [
{
"id": "1",
"note": [
"Invoice line note"
],
"invoicedQuantity": {
"quantity": 500,
"unitCode": "H87"
},
"lineExtensionAmount": {
"currencyID": "AED",
"value": 70700
},
"allowanceCharge": [
{
"chargeIndicator": "true",
"allowanceChargeReasonCode": "AAC",
"allowanceChargeReason": "Technical Modification",
"multiplierFactorNumeric": 1,
"amount": {
"currencyID": "AED",
"value": 700
},
"baseAmount": {
"currencyID": "AED",
"value": 70000
}
}
],
"item": {
"name": "Item Name",
"description": "Item Description",
"commodityClassification": [
{
"itemClassificationCode": {
"listID": "HS",
"listVersionID": "1.0",
"value": "112233"
}
}
],
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "AED",
"value": 140
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 10
},
"baseAmount": {
"currencyID": "AED",
"value": 150
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 74235
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 3535
}
}
}
}
],
"invoiceTransactionTypeCode": "10000000"
}""",

    "11. Mandatory-export-predefined": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000001",
"id": "Mandatory-Exports-TEST-01",
"uuid": "42fd81e6-27cd-422e-b93e-760f6c47c82d",
"issueDate": "2026-04-15",
"issueTime": "17:31:00",
"dueDate": "2026-04-22",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "USD",
"taxCurrencyCode": "AED",
"additionalDocumentReference": [
{
"id": "AED>",
"documentTypeCode": "aedtotal-incl-vat",
"documentDescription": "AED 913621.44"
}
],
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100824565400003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021164"
},
"partyName": {
"name": "Buyer Legal Name"
},
"postalAddress": {
"streetName": "123 St Georges Terrace",
"additionalStreetName": "Perth CBD",
"cityName": "Perth",
"postalZone": "6000",
"countrySubentity": "WA",
"country": {
"identificationCode": {
"countryCode": "AU"
}
}
},
"partyLegalEntity": {
"registrationName": "Export Traders",
"companyID": {
"schemeAgencyID": "PASS",
"schemeAgencyName": "AU",
"value": "CN0102000001123"
}
},
"contact": {
"name": "Contact Name",
"telephone": "Contact Number",
"electronicMail": "Email address"
}
}
},
"delivery": {
"deliveryLocation": {
"address": {
"streetName": "mm",
"cityName": "333",
"countrySubentity": "333",
"country": {
"identificationCode": {
"countryCode": "US"
}
}
}
},
"deliveryParty": {
"postalAddress": {
"streetName": "mm",
"cityName": "333",
"countrySubentity": "333",
"country": {
"identificationCode": {
"countryCode": "US"
}
}
}
},
"deliveryTerms": {
"id": {
"schemeID": "Incoterms",
"value": "CIF"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "1"
}
},
"taxExchangeRate": {
"sourceCurrencyCode": "USD",
"targetCurrencyCode": "AED",
"calculationRate": 3.67285
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "USD",
"value": 0
},
"taxIncludedIndicator": false,
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "USD",
"value": 248750
},
"taxAmount": {
"currencyID": "USD",
"value": 0
},
"taxCategory": {
"id": "Z",
"percent": 0.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
}
]
},
{
"taxAmount": {
"currencyID": "AED",
"value": 0
}
}
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "USD",
"value": 248750
},
"taxExclusiveAmount": {
"currencyID": "USD",
"value": 248750
},
"taxInclusiveAmount": {
"currencyID": "USD",
"value": 248750
},
"payableAmount": {
"currencyID": "USD",
"value": 248750
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 5000,
"unitCode": "H87"
},
"lineExtensionAmount": {
"currencyID": "USD",
"value": 248750
},
"item": {
"name": "Item Name",
"description": "Item Description",
"commodityClassification": [
{
"itemClassificationCode": {
"listID": "HS",
"listVersionID": "1.0",
"value": "22334455"
},
"commodityCode": {
"value": "G"
}
}
],
"classifiedTaxCategory": [
{
"id": "Z",
"percent": 0.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "USD",
"value": 49.75
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "USD",
"value": 0.25
},
"baseAmount": {
"currencyID": "USD",
"value": 50
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "USD",
"value": 248750
},
"taxTotal": {
"taxAmount": {
"currencyID": "USD",
"value": 0
}
}
},
"taxTotal": {
"taxAmount": {
"currencyID": "USD",
"value": 0
}
}
}
]
}""",

    "12. Mandatory-reverseCharge": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000000",
"id": "Mandatory-reverseCharge-04",
"uuid": "9281afd3-613b-44ef-96aa-37a46e42a88e",
"issueDate": "2026-04-15",
"dueDate": "2026-04-25",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100824565400003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "30"
}
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxIncludedIndicator": false,
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 2970
},
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxCategory": {
"id": "AE",
"percent": 5.0,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 2970
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 2970
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 2970
},
"payableAmount": {
"currencyID": "AED",
"value": 2970
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 30,
"unitCode": "K6"
},
"lineExtensionAmount": {
"currencyID": "AED",
"value": 2970
},
"item": {
"name": "Item Name",
"description": "Item Description",
"standardItemIdentification": {
"id": {
"schemeID": "0160",
"value": "324243424"
}
},
"commodityClassification": [
{
"itemClassificationCode": {
"listID": "HS",
"listVersionID": "1.0",
"value": "88098432324"
}
}
],
"classifiedTaxCategory": [
{
"id": "AE",
"percent": 5.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "AED",
"value": 99
},
"baseQuantity": {
"quantity": 1,
"unitCode": "K6"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 1
},
"baseAmount": {
"currencyID": "AED",
"value": 100
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 2970
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 0
} } } } ] }""",

    "13. Margin Scheme Mandatory": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00100000",
"id": "MarginScheme-Mandatory-v3",
"uuid": "e59f130c-eb13-46-8-2202915f48cf",
"issueDate": "2026-04-17",
"dueDate": "2026-04-12",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100499099000003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"schemeAgencyName": "Federal Authority for Identity",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "0120240102"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "55"
},
"cardAccount": {
"primaryAccountNumberID": "XXXXXXXXXXXX1234",
"networkID": "VISA"
}
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 50
},
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 1000
},
"taxAmount": {
"currencyID": "AED",
"value": 50
},
"taxCategory": {
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 1000
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 1000
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 1050
},
"payableAmount": {
"currencyID": "AED",
"value": 1050
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"lineExtensionAmount": {
"currencyID": "AED",
"value": 1000
},
"item": {
"name": "Item Name",
"description": "Item Description",
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"currencyID": "AED",
"value": 1000
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": false,
"amount": {
"currencyID": "AED",
"value": 0
},
"baseAmount": {
"currencyID": "AED",
"value": 1000
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 1000
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 50
} } } } ] }""",

    "14. Standard Tax Invoice (Mandatory)": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000000",
"id": "AE-01TEST-Mandatory",
"uuid": "f12f329f-6430-4399-b661-7c5cd9c3a9e6",
"issueDate": "2026-03-29",
"dueDate": "2026-04-12",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100824565400003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "55"
}
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 490
},
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 9800
},
"taxAmount": {
"currencyID": "AED",
"value": 490
},
"taxCategory": {
"id": "S",
"percent": 5.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
}
]
}
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 9800
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 9800
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 10290
},
"payableAmount": {
"currencyID": "AED",
"value": 10290
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 2000,
"unitCode": "H87"
},
"lineExtensionAmount": {
"value": 9800
},
"item": {
"name": "Item Name",
"description": "Item Description",
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"value": 4.9
},
"baseQuantity": {
"quantity": 1
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 0
},
"baseAmount": {
"currencyID": "AED",
"value": 4.9
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 10290
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 490
} } } } ] }""",

    "15. Summary Tax Invoice (Mandatory)": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00010000",
"id": "summaryTaxInvoice-MandatoryFields",
"uuid": "108f8b54-9d31-461f-b9be-1de67837f4d4",
"issueDate": "2026-03-29",
"dueDate": "2026-04-12",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "AED",
"invoicePeriod": {
"startDate": "2026-03-22",
"endDate": "2026-03-29"
},
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100824565400003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "30"
}
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 249.38
},
"taxIncludedIndicator": false,
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 4987.5
},
"taxAmount": {
"currencyID": "AED",
"value": 249.38
},
"taxCategory": {
"id": "S",
"percent": 5.0,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 4987.5
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 4987.5
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 5236.88
},
"payableAmount": {
"currencyID": "AED",
"value": 5236.88
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 100,
"unitCode": "H87"
},
"lineExtensionAmount": {
"value": 1425
},
"item": {
"name": "Item Name",
"description": "Item Description",
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"value": 14.25
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 0.75
},
"baseAmount": {
"currencyID": "AED",
"value": 15
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 1496.25
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 71.25
}
}
}
},
{
"id": "2",
"invoicedQuantity": {
"quantity": 150,
"unitCode": "H87"
},
"lineExtensionAmount": {
"value": 3562.5
},
"item": {
"name": "Item Name",
"description": "Item Description",
"classifiedTaxCategory": [
{
"id": "S",
"percent": 5.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"value": 23.75
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 1.25
},
"baseAmount": {
"currencyID": "AED",
"value": 25
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 3740.625
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 178.125
} } } } ] }""",

    "16. Zero Rated Supplies (Mandatory)": """{
"customizationID": "urn:peppol:pint:billing-1@ae-1",
"profileID": "urn:peppol:bis:billing",
"profileExecutionID": "00000000",
"id": "zeroRated-MandatoryFields",
"uuid": "65a5426a-b9ee-4190-9db7-1ada969b3eb2",
"issueDate": "2026-03-29",
"dueDate": "2026-04-12",
"invoiceTypeCode": {
"value": "380"
},
"documentCurrencyCode": "AED",
"accountingSupplierParty": {
"party": {
"endPointID": {
"schemeID": "0235",
"value": "1008245654"
},
"postalAddress": {
"streetName": "1 Sheikh Mohammed bin Rashid Blvd - Downtown",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100824565400003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "XYZ Ltd",
"companyID": {
"schemeAgencyID": "EID",
"value": "78419851234567N"
}
}
}
},
"accountingCustomerParty": {
"party": {
"endPointID": {
"schemeID": "0193",
"value": "01202401021127"
},
"postalAddress": {
"streetName": "Exit 18, Plot No. S21317 - Mina Jebel Ali - South Freezone - Dubai",
"cityName": "Dubai",
"countrySubentity": "DXB",
"country": {
"identificationCode": {
"countryCode": "AE"
}
}
},
"partyTaxScheme": [
{
"companyID": "100123456700003",
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
],
"partyLegalEntity": {
"registrationName": "ABC LLC"
}
}
},
"paymentMeans": {
"paymentMeansCode": {
"value": "1"
}
},
"taxTotal": [
{
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxSubtotal": [
{
"taxableAmount": {
"currencyID": "AED",
"value": 248750
},
"taxAmount": {
"currencyID": "AED",
"value": 0
},
"taxCategory": {
"id": "Z",
"percent": 0.0,
"taxScheme": {
"id": {
"value": "VAT"
} } } } ] }
],
"legalMonetaryTotal": {
"lineExtensionAmount": {
"currencyID": "AED",
"value": 248750
},
"taxExclusiveAmount": {
"currencyID": "AED",
"value": 248750
},
"taxInclusiveAmount": {
"currencyID": "AED",
"value": 248750
},
"payableAmount": {
"currencyID": "AED",
"value": 248750
}
},
"invoiceLine": [
{
"id": "1",
"invoicedQuantity": {
"quantity": 5000,
"unitCode": "H87"
},
"lineExtensionAmount": {
"value": 248750
},
"item": {
"name": "Item Name",
"description": "Item Description",
"classifiedTaxCategory": [
{
"id": "Z",
"percent": 0.0,
"taxScheme": {
"id": {
"value": "VAT"
}
}
}
]
},
"price": {
"priceAmount": {
"value": 49.75
},
"baseQuantity": {
"quantity": 1,
"unitCode": "H87"
},
"allowanceCharge": {
"chargeIndicator": "false",
"amount": {
"currencyID": "AED",
"value": 0.25
},
"baseAmount": {
"currencyID": "AED",
"value": 50
}
}
},
"itemPriceExtension": {
"amount": {
"currencyID": "AED",
"value": 248750
},
"taxTotal": {
"taxAmount": {
"currencyID": "AED",
"value": 0
} } } } ] }"""
}

KSA_PAYLOADS = {
    "1. B2B Standard Invoice (Mandatory)": """{
    "DeviceId": "cf2cc7b0-1eea-47a8-85af-d85cf84bb471",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "Test981210918-1We-test1", "ar": "Test981210918-1We" },
        "InvoiceTypeCode": { "name": "0100000", "value": "388" },
        "IssueDate": "2025-01-28",
        "IssueTime": "12:15:48",
        "Delivery": [ { "ActualDeliveryDate": "2023-12-29" } ],
        "DocumentCurrencyCode": "SAR",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ClearTax LCC", "ar": "ﻛﻠﯾرﺗﺎﻛس ذ.م.م" } },
                "PartyTaxScheme": { "CompanyID": 300498609900003, "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010182239" } },
                "PostalAddress": {
                    "StreetName": { "en": "AlAlmin Street", "ar": "ﺷﺎرع اﻟﻌﻠﻣﯾن" },
                    "BuildingNumber": { "en": "6623", "ar": "6623" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "13241",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ALMARAI COMPANY", "ar": " ﺷرﻛﺔ اﻟﻣراﻋﻲ" } },
                "PartyTaxScheme": { "CompanyID": "301389143500003", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1022222239" } },
                "PostalAddress": {
                    "StreetName": { "en": "STREET NAME EN:Riyadh1", "ar": "أﺳم اﻟش" },
                    "BuildingNumber": { "en": "1212", "ar": "1212" },
                    "CityName": { "en": "CITY NAME EN", "ar": "أﺳم اﻟﻣدﯾﻧﺔ" },
                    "CitySubdivisionName": { "en": "CITY S.DIVISION EN ", "ar": "اﻟﻣدﯾﻧﺔ - ﻗطﺎع  " },
                    "PostalZone": "12345",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "Item A", "ar": "اﻟﺑﻧد ب" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "SAR", "value": "500.00" } },
                "InvoicedQuantity": { "value": "2" },
                "LineExtensionAmount": { "currencyID": "SAR", "value": "1000.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "SAR", "value": "150.00" },
                    "RoundingAmount": { "currencyID": "SAR", "value": "1150.00" }
                }
            },
            {
                "ID": "2",
                "Item": {
                    "Name": { "en": "Item B", "ar": "اﻟﺑﻧد ج" },
                    "ClassifiedTaxCategory": { "ID": "Z", "Percent": "0.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "SAR", "value": "55.00" } },
                "InvoicedQuantity": { "value": "2" },
                "LineExtensionAmount": { "currencyID": "SAR", "value": "110.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "SAR", "value": "0.00" },
                    "RoundingAmount": { "currencyID": "SAR", "value": "110.00" }
                }
            }
        ],
        "AllowanceCharge": null,
        "TaxTotal": [
            {
                "TaxAmount": { "currencyID": "SAR", "value": "150.00" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "SAR", "value": "1000.00" },
                        "TaxAmount": { "currencyID": "SAR", "value": "150.00" },
                        "TaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                    },
                    {
                        "TaxableAmount": { "currencyID": "SAR", "value": "110.00" },
                        "TaxAmount": { "currencyID": "SAR", "value": "0" },
                        "TaxCategory": {
                            "ID": "Z", "Percent": "0.00", "TaxScheme": { "ID": "VAT" },
                            "TaxExemptionReasonCode": "VATEX-SA-34-4",
                            "TaxExemptionReason": { "en": "Supply of a qualifying means of transport.", "ar": null }
                        }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "SAR", "value": "1110" },
            "AllowanceTotalAmount": { "currencyID": "SAR", "value": "0" },
            "TaxExclusiveAmount": { "currencyID": "SAR", "value": "1110.00" },
            "TaxInclusiveAmount": { "currencyID": "SAR", "value": "1260.00" },
            "PayableAmount": { "currencyID": "SAR", "value": "1260.00" }
        },
        "Note": { "en": "This is a computer generated invoice.", "ar": null }
    }
}""",
    
    "2. B2B Standard Invoice (All Fields)": """{
    "DeviceId": "{Device-Id}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "Test98121", "ar": "Test98121" },
        "InvoiceTypeCode": { "name": "0100000", "value": "388" },
        "IssueDate": "2024-01-30",
        "IssueTime": "12:15:48",
        "Delivery": [ { "ActualDeliveryDate": "2023-12-29", "LatestDeliveryDate": "2023-12-29" } ],
        "BillingReference": [ { "InvoiceDocumentReference": { "ID": { "ar": null, "en": "156166151" } } } ],
        "OrderReference": { "ID": { "ar": null, "en": "161313031" } },
        "ContractDocumentReference": [ { "ID": { "ar": null, "en": "1771313066" } } ],
        "DocumentCurrencyCode": "USD",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ClearTax LCC", "ar": "ﻛﻠﯾرﺗﺎﻛس ذ.م.م" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier-VAT}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010182239" } },
                "PostalAddress": {
                    "StreetName": { "en": "AlAlmin Street", "ar": "ﺷﺎرع اﻟﻌﻠﻣﯾن" },
                    "AdditionalStreetName": { "en": null, "ar": null },
                    "BuildingNumber": { "en": "6623", "ar": "6623" },
                    "PlotIdentification": { "en": "2892", "ar": "2892" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "13241",
                    "CountrySubentity": { "en": "Riyadh Region", "ar": "ﻣﻧطﻘﺔ اﻟرﯾﺎض" },
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ALMARAI COMPANY", "ar": " ﺷرﻛﺔ اﻟﻣراﻋﻲ" } },
                "PartyTaxScheme": { "CompanyID": "301389143500003", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": null,
                "PostalAddress": {
                    "StreetName": { "en": "STREET NAME EN:Riyadh1", "ar": "أﺳم اﻟش" },
                    "AdditionalStreetName": null,
                    "BuildingNumber": { "en": "1212", "ar": "1212" },
                    "PlotIdentification": { "en": "1210", "ar": "1210" },
                    "CityName": { "en": "CITY NAME EN", "ar": "أﺳم اﻟﻣدﯾﻧﺔ" },
                    "CitySubdivisionName": { "en": "CITY S.DIVISION EN ", "ar": "اﻟﻣدﯾﻧﺔ - ﻗطﺎع  " },
                    "PostalZone": "12345",
                    "CountrySubentity": { "en": "COUNTRY EN", "ar": "اﻟﺑﻠد إن" },
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "Item A", "ar": "اﻟﺑﻧد ب" },
                    "BuyersItemIdentification": { "ID": { "en": "PRD789", "ar": null } },
                    "SellersItemIdentification": { "ID": { "en": "ITM123", "ar": null } },
                    "StandardItemIdentification": { "ID": { "en": "9067845", "ar": null } },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "500.00" } },
                "InvoicedQuantity": { "value": "2" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "1000.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "150.00" },
                    "RoundingAmount": { "currencyID": "USD", "value": "1150.00" }
                }
            },
            {
                "ID": "2",
                "Item": {
                    "Name": { "en": "Item B", "ar": "اﻟﺑﻧد ج" },
                    "ClassifiedTaxCategory": { "ID": "Z", "Percent": "0.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "50.00" } },
                "InvoicedQuantity": { "value": "2" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "100.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "0.00" },
                    "RoundingAmount": { "currencyID": "USD", "value": "100.00" }
                }
            }
        ],
        "AllowanceCharge": [
            {
                "ChargeIndicator": "false",
                "BaseAmount": { "currencyID": "USD", "value": "1000" },
                "MultiplierFactorNumeric": "20",
                "Amount": { "currencyID": "USD", "value": "200" },
                "TaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "120.00" } },
            {
                "TaxAmount": { "currencyID": "USD", "value": "120.00" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "800.00" },
                        "TaxAmount": { "currencyID": "USD", "value": "120.00" },
                        "TaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                    },
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "100.00" },
                        "TaxAmount": { "currencyID": "USD", "value": "0" },
                        "TaxCategory": {
                            "ID": "Z", "Percent": "0.00", "TaxScheme": { "ID": "VAT" },
                            "TaxExemptionReasonCode": "VATEX-SA-34-4",
                            "TaxExemptionReason": { "en": "Supply of a qualifying means of transport.", "ar": null }
                        }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "USD", "value": "1100" },
            "AllowanceTotalAmount": { "currencyID": "USD", "value": "200" },
            "TaxExclusiveAmount": { "currencyID": "USD", "value": "900.00" },
            "TaxInclusiveAmount": { "currencyID": "USD", "value": "1020.00" },
            "PaybleRoundingAmount": { "currencyID": "USD", "value": "0" },
            "PayableAmount": { "currencyID": "USD", "value": "1020.00" }
        },
        "PaymentMeans": [
            {
                "PaymentMeansCode": " ",
                "InstructionNote": { "en": "", "ar": "" },
                "PayeeFinancialAccount": { "PaymentNote": { "en": "", "ar": "" } }
            }
        ],
        "Note": { "en": "This is a computer generated invoice.", "ar": null }
    }
}""",

    "3. B2B Third Party (Mandatory)": """{
    "DeviceId": "Device-id",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "112000014-1", "ar": "112000014-1" },
        "InvoiceTypeCode": { "name": "0110000", "value": "388" },
        "IssueDate": "2022-09-07",
        "IssueTime": "12:21:28",
        "Delivery": [ { "ActualDeliveryDate": "2022-09-05" } ],
        "DocumentCurrencyCode": "SAR",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "Maximum Speed Tech Supply LTD", "ar": "" } },
                "PartyTaxScheme": { "CompanyID": "VAT", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010010000" } },
                "PostalAddress": {
                    "StreetName": { "en": "Prince Sultan", "ar": "اﻻﻣﯾر ﺳﻠطﺎن" },
                    "BuildingNumber": { "en": "2322", "ar": "2322" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "23333",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": " Florida Steel Factory", "ar": "ﻣﺻﻧﻊ ﻓﻠورﯾدا ﻟﻠﺣدﯾد" } },
                "PartyTaxScheme": { "CompanyID": "301389143500003", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "OTH", "value": "1010010000" } },
                "PostalAddress": {
                    "StreetName": { "en": "Canadian Street", "ar": "ﺷﺎرع اﻟﻛﻧدي" },
                    "BuildingNumber": { "en": "1111", "ar": "1111" },
                    "CityName": { "en": "Houston", "ar": "ھﯾوﺳﺗن" },
                    "CitySubdivisionName": { "en": "Houston", "ar": "ھﯾوﺳﺗن" },
                    "PostalZone": "12280",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "E-Book", "ar": "اﻟﻛﺗﺎب اﻻﻟﯾﻛﺗروﻧﻲ" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "SAR", "value": "150" } },
                "InvoicedQuantity": { "value": "1" },
                "LineExtensionAmount": { "currencyID": "SAR", "value": "150" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "SAR", "value": "22.5" },
                    "RoundingAmount": { "currencyID": "SAR", "value": "172.5" }
                }
            }
        ],
        "AllowanceCharge": [
            {
                "ChargeIndicator": "false",
                "Amount": { "currencyID": "SAR", "value": "20" },
                "TaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
            }
        ],
        "TaxTotal": [
            {
                "TaxAmount": { "currencyID": "SAR", "value": "19.5" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "SAR", "value": "130.00" },
                        "TaxAmount": { "currencyID": "SAR", "value": "19.5" },
                        "TaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "SAR", "value": "150" },
            "AllowanceTotalAmount": { "currencyID": "SAR", "value": "20.00" },
            "TaxExclusiveAmount": { "currencyID": "SAR", "value": "130" },
            "TaxInclusiveAmount": { "currencyID": "SAR", "value": "149.5" },
            "PayableAmount": { "currencyID": "SAR", "value": "149.5" }
        }
    }
}""",

    "4. B2B Nominal Invoice (Mandatory)": """{
    "DeviceId": "{Device-Id}",
    "EInvoice": {
        "UBLVersionID": "2.1",
        "ProfileID": "reporting:1.0",
        "ID": { "ar": "87123Test", "en": "87123Test" },
        "UUID": "",
        "InvoiceTypeCode": { "value": "388", "name": "0101000" },
        "IssueDate": "2024-02-23",
        "IssueTime": "11:58:47",
        "Delivery": [ { "ActualDeliveryDate": "2024-02-23" } ],
        "BillingReference": [ { "InvoiceDocumentReference": { "ID": { "ar": null, "en": "4160011487" } } } ],
        "OrderReference": { "ID": { "ar": null, "en": null } },
        "ContractDocumentReference": [ { "ID": { "ar": null, "en": null } } ],
        "DocumentCurrencyCode": "SAR",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "ar": "ﺷرﻛﺔ ﺗورﯾد اﻟﺗﻛﻧوﻟوﺟﯾﺎ ﺑﺄﻗﺻﻰ ﺳرﻋﺔ اﻟﻣﺣدودة", "en": "Maximum Speed Tech Supply LTD" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier-VAT}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "value": "1111111111", "schemeID": "CRN" } },
                "PostalAddress": {
                    "StreetName": { "ar": "اﻻﻣﯾر ﺳﻠطﺎن", "en": "Prince Sultan" },
                    "AdditionalStreetName": { "ar": null, "en": "" },
                    "BuildingNumber": { "ar": "2322", "en": "2322" },
                    "PlotIdentification": { "ar": null, "en": "" },
                    "CityName": { "ar": "اﻟرﯾﺎض", "en": "Riyadh" },
                    "CitySubdivisionName": { "ar": "اﻟﻣرﺑﻊ", "en": "Al-Murabba" },
                    "PostalZone": "23333",
                    "CountrySubentity": { "ar": null, "en": "Riyadh" },
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "ar": "أﻣﺎزون E2C", "en": "Amazon E2C" } },
                "PartyTaxScheme": { "CompanyID": "300054919800003", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "value": "1234567", "schemeID": "CRN" } },
                "PostalAddress": {
                    "StreetName": { "ar": "ﺷﺎرع اﻟرﯾﺎض", "en": "Riyadh Street " },
                    "AdditionalStreetName": { "ar": null, "en": "" },
                    "BuildingNumber": { "ar": "5678", "en": "5678" },
                    "PlotIdentification": { "ar": null, "en": "" },
                    "CityName": { "ar": "اﻟرﯾﺎض", "en": "Riyadh" },
                    "CitySubdivisionName": { "ar": "اﻟﻣرﺑﻊ", "en": "Al-Murabba" },
                    "PostalZone": "32456",
                    "CountrySubentity": { "ar": null, "en": "" },
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "ar": "ھدﯾﺔ", "en": "Gift" },
                    "BuyersItemIdentification": { "ID": { "ar": null, "en": "" } },
                    "SellersItemIdentification": { "ID": { "ar": null, "en": "" } },
                    "StandardItemIdentification": { "ID": { "ar": null, "en": "" } },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": {
                    "PriceAmount": { "value": "300.00", "currencyID": "SAR" },
                    "BaseQuantity": { "value": "", "unitCode": "" }
                },
                "InvoicedQuantity": { "value": "1.00", "unitCode": "PCE" },
                "LineExtensionAmount": { "value": "300.00", "currencyID": "SAR" },
                "TaxTotal": {
                    "TaxAmount": { "value": "45.00", "currencyID": "SAR" },
                    "RoundingAmount": { "value": "345.00", "currencyID": "SAR" }
                }
            }
        ],
        "TaxTotal": [
            {
                "TaxAmount": { "value": "45.00", "currencyID": "SAR" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "value": "300", "currencyID": "SAR" },
                        "TaxAmount": { "value": "45.00", "currencyID": "SAR" },
                        "TaxCategory": {
                            "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" },
                            "TaxExemptionReasonCode": "", "TaxExemptionReason": { "ar": null, "en": "" }
                        }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "value": "300", "currencyID": "SAR" },
            "AllowanceTotalAmount": { "value": "0", "currencyID": "SAR" },
            "TaxExclusiveAmount": { "value": "300", "currencyID": "SAR" },
            "TaxInclusiveAmount": { "value": "345.00", "currencyID": "SAR" },
            "PrepaidAmount": { "value": "0.00", "currencyID": "SAR" },
            "PayableAmount": { "value": "345.00", "currencyID": "SAR" }
        },
        "Note": { "ar": "", "en": "This is a computer generated invoice." }
    }
}""",

    "5. B2B Export Mandatory": """{
    "DeviceId": "{Device ID}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "59100228", "ar": "59100228" },
        "InvoiceTypeCode": { "name": "0100100", "value": "383" },
        "IssueDate": "2024-05-01",
        "IssueTime": "18:03:42",
        "Delivery": [ { "ActualDeliveryDate": "2024-01-04" } ],
        "BillingReference": [ { "InvoiceDocumentReference": { "ID": { "ar": "59100227", "en": "59100227" } } } ],
        "DocumentCurrencyCode": "USD",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ClearTax", "ar": "ﻛﻠﯾرﺗﺎﻛس ذ.م.م" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier VAT}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "2050103810" } },
                "PostalAddress": {
                    "StreetName": { "en": "AlAlmin Street", "ar": "ﺷﺎرع اﻟﻌﻠﻣﯾن" },
                    "BuildingNumber": { "en": "7874", "ar": "7874" },
                    "PlotIdentification": { "en": "3620", "ar": "3620" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "34332",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ALMARAI COMPANY", "ar": " ﺷرﻛﺔ اﻟﻣراﻋﻲ" } },
                "PartyIdentification": { "ID": { "schemeID": "OTH", "value": "1010182239" } },
                "PostalAddress": {
                    "StreetName": { "en": "Riyadh1", "ar": "أﺳم اﻟش" },
                    "BuildingNumber": { "en": "1212", "ar": "1212" },
                    "CityName": { "en": "CITY NAME EN", "ar": "أﺳم اﻟﻣدﯾﻧﺔ" },
                    "CitySubdivisionName": { "en": "CITY S.DIVISION EN ", "ar": "اﻟﻣدﯾﻧﺔ - ﻗطﺎع  " },
                    "PostalZone": "12345",
                    "Country": { "IdentificationCode": "AE" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "APR-FY24 Sales Commission For Saudi & Bahrain", "ar": "" },
                    "ClassifiedTaxCategory": { "ID": "Z", "Percent": "0", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "11024" } },
                "InvoicedQuantity": { "value": "1" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "11024" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "0" },
                    "RoundingAmount": { "currencyID": "USD", "value": "11024.00" }
                }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "0" } },
            {
                "TaxAmount": { "currencyID": "USD", "value": "0" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "11024" },
                        "TaxAmount": { "currencyID": "USD", "value": "0" },
                        "TaxCategory": {
                            "ID": "Z", "Percent": "0", "TaxScheme": { "ID": "VAT" },
                            "TaxExemptionReasonCode": "VATEX-SA-32",
                            "TaxExemptionReason": { "en": "Export of goods", "ar": null }
                        }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "USD", "value": "11024" },
            "AllowanceTotalAmount": { "currencyID": "USD", "value": "0" },
            "TaxExclusiveAmount": { "currencyID": "USD", "value": "11024" },
            "TaxInclusiveAmount": { "currencyID": "USD", "value": "11024" },
            "PayableAmount": { "currencyID": "USD", "value": "11024" }
        },
        "PaymentMeans": [
            {
                "PaymentMeansCode": 10,
                "InstructionNote": { "en": "APR-FY24 Sales Commission For Saudi & Bahrain", "ar": "" }
            }
        ]
    }
}""",

    "6. B2B Summary Mandatory": """{
    "DeviceId": "{DeviceId}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "Test114", "ar": "Test114" },
        "InvoiceTypeCode": { "name": "0100010", "value": "388" },
        "IssueDate": "2022-09-07",
        "IssueTime": "12:21:28",
        "Delivery": [ { "ActualDeliveryDate": "2022-08-01", "LatestDeliveryDate": "2022-08-20" } ],
        "DocumentCurrencyCode": "SAR",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "Maximum Speed Tech Supply LTD", "ar": "ﺷرﻛﺔ ﺗورﯾد اﻟﺗﻛﻧوﻟوﺟﯾﺎ ﺑﺄﻗﺻﻰ ﺳرﻋﺔ اﻟﻣﺣدود" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier Vat}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010010000" } },
                "PostalAddress": {
                    "StreetName": { "en": "Prince Sultan", "ar": "اﻻﻣﯾر ﺳﻠطﺎن" },
                    "BuildingNumber": { "en": "2322", "ar": "2322" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al-Murabba", "ar": "اﻟﻣرب" },
                    "PostalZone": "23333",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "Fatoora Samples LTD", "ar": "ﺷرﻛﺔ ﻧﻣﺎذج ﻓﺎﺗورة اﻟﻣﺣدود" } },
                "PartyTaxScheme": { "CompanyID": "399999999800003", "TaxScheme": { "ID": "VAT" } },
                "PostalAddress": {
                    "StreetName": { "en": "Salah Al-Din", "ar": "ﺻﻼح اﻟدي" },
                    "BuildingNumber": { "en": "1111", "ar": "1111" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎ" },
                    "CitySubdivisionName": { "en": "CITY S.DIVISION EN ", "ar": "اﻟﻣدﯾﻧﺔ - ﻗطﺎع  " },
                    "PostalZone": "12222",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "Equipment Hire (1 August 31 August 2022)", "ar": "ﺗﺄﺟﯾر اﻟﻣﻌدات (2022 أﻏﺳطس 31 أﻏﺳطس - 1 )" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": {
                    "AllowanceCharge": {
                        "ChargeIndicator": "false",
                        "BaseAmount": { "currencyID": "SAR", "value": "5000.00" },
                        "Amount": { "currencyID": "SAR", "value": "0" }
                    },
                    "PriceAmount": { "currencyID": "SAR", "value": "5000.00" }
                },
                "InvoicedQuantity": { "unitCode": "HMO", "value": "1" },
                "LineExtensionAmount": { "currencyID": "SAR", "value": "5000.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "SAR", "value": "750.00" },
                    "RoundingAmount": { "currencyID": "SAR", "value": "5750.00" }
                }
            },
            {
                "ID": "2",
                "Item": {
                    "Name": { "en": "Spare parts", "ar": "ﻗطﻊ ﻏﯾﺎر" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "SAR", "value": "800.00" } },
                "InvoicedQuantity": { "value": "2" },
                "LineExtensionAmount": { "currencyID": "SAR", "value": "1600.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "SAR", "value": "240.00" },
                    "RoundingAmount": { "currencyID": "SAR", "value": "1840.00" }
                }
            },
            {
                "ID": "3",
                "Item": {
                    "Name": { "en": "Urgent Call-out Fee", "ar": "رﺳوم اﻻﺳﺗدﻋﺎء اﻟﻌﺎﺟل" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "SAR", "value": "600.00" } },
                "InvoicedQuantity": { "value": "1" },
                "LineExtensionAmount": { "currencyID": "SAR", "value": "600.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "SAR", "value": "90.00" },
                    "RoundingAmount": { "currencyID": "SAR", "value": "690.00" }
                }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "1080.0" } },
            {
                "TaxAmount": { "currencyID": "SAR", "value": "1080.00" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "SAR", "value": "7200.00" },
                        "TaxAmount": { "currencyID": "SAR", "value": "1080.00" },
                        "TaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "SAR", "value": "7200.00" },
            "TaxExclusiveAmount": { "currencyID": "SAR", "value": "7200.00" },
            "TaxInclusiveAmount": { "currencyID": "SAR", "value": "8280.00" },
            "PayableAmount": { "currencyID": "SAR", "value": "8280.00" }
        },
        "PaymentMeans": [
            {
                "PaymentMeansCode": 10,
                "InstructionNote": { "en": "", "ar": "" }
            }
        ]
    }
}""",

    "7. B2B Self Billed Mandatory": """{
    "DeviceId": "{DeviceId}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "ar": null, "en": "1234567S13" },
        "InvoiceTypeCode": { "value": "388", "name": "0100001" },
        "IssueDate": "2024-02-23",
        "IssueTime": "11:58:47",
        "Delivery": [ { "ActualDeliveryDate": "2024-02-23" } ],
        "DocumentCurrencyCode": "SAR",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "ar":"اﻟﺣد اﻷﻗﺻﻰ ﻟﺳرﻋﺔ ﺗورﯾد اﻟﺗﻛﻧوﻟوﺟﯾﺎ اﻟﻣﺣدودة", "en": "Maximum Speed Tech Supply LTD" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier Vat}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "value": "1111111111", "schemeID": "CRN" } },
                "PostalAddress": {
                    "StreetName": { "ar":"اﻻﻣﯾر ﺳﻠطﺎن", "en": "Prince Sultan" },
                    "BuildingNumber": { "ar": "2322", "en": "2322" },
                    "CityName": { "ar": "اﻟرﯾﺎض", "en": "Riyadh" },
                    "CitySubdivisionName": { "ar": "اﻟﻣرﺑﻊ", "en": "Al-Murabba" },
                    "PostalZone": "23333",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "ar": "ﺷرﻛﺔ ﻧﻣﺎذج ﻓﺎﺗورة اﻟﻣﺣدودة", "en": "Fatoora Samples LTD" } },
                "PartyTaxScheme": { "CompanyID": "301389168700003", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "value": "1234567", "schemeID": "CRN" } },
                "PostalAddress": {
                    "StreetName": { "ar": "ﺻﻼح اﻟدﯾن", "en": "Salah Al-Din" },
                    "BuildingNumber": { "ar": "1111", "en": "1111" },
                    "PlotIdentification": { "ar": null, "en": "" },
                    "CityName": { "ar": "اﻟرﯾﺎض ", "en": "Riyadh" },
                    "CitySubdivisionName": { "ar": "اﻟﻣروج", "en": "Al-Murooj" },
                    "PostalZone": "12222",
                    "CountrySubentity": { "ar": null, "en": "" },
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "ar": "ﺧدﻣﺎت ﻏﺳﯾل ﻗﻣﯾص", "en": "Laundry services for a shirt" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": {
                    "PriceAmount": { "value": "25.00", "currencyID": "SAR" },
                    "BaseQuantity": { "value": "", "unitCode": "" }
                },
                "InvoicedQuantity": { "value": "10.00", "unitCode": "PCE" },
                "LineExtensionAmount": { "value": "250.00", "currencyID": "SAR" },
                "TaxTotal": {
                    "TaxAmount": { "value": "37.50", "currencyID": "SAR" },
                    "RoundingAmount": { "value": "287.50", "currencyID": "SAR" }
                }
            }
        ],
        "AllowanceCharge": [
            {
                "ChargeIndicator": "false",
                "Amount": { "currencyID": "SAR", "value": "50" },
                "TaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } },
                "AllowanceChargeReason": { "ar": "ﺧﺻم", "en": "Discount" },
                "AllowanceChargeReasonCode": null
            }
        ],
        "TaxTotal": [
            {
                "TaxAmount": { "value": "30.00", "currencyID": "SAR" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "value": "200", "currencyID": "SAR" },
                        "TaxAmount": { "value": "30.00", "currencyID": "SAR" },
                        "TaxCategory": {
                            "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" },
                            "TaxExemptionReasonCode": "",
                            "TaxExemptionReason": { "ar": null, "en": "" }
                        }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "value": "250", "currencyID": "SAR" },
            "AllowanceTotalAmount": { "value": "50", "currencyID": "SAR" },
            "TaxExclusiveAmount": { "value": "200", "currencyID": "SAR" },
            "TaxInclusiveAmount": { "value": "230.00", "currencyID": "SAR" },
            "PayableAmount": { "value": "230.00", "currencyID": "SAR" }
        }
    }
}""",

    "8. B2B Credit Note Mandatory": """{
    "DeviceId": "{DeviceId}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "Test_27", "ar": "Test_27" },
        "InvoiceTypeCode": { "name": "0100000", "value": "381" },
        "IssueDate": "2024-01-20",
        "IssueTime": "12:15:48",
        "Delivery": [ { "ActualDeliveryDate": "2024-01-20" } ],
        "BillingReference": [ { "InvoiceDocumentReference": { "ID": { "ar": null, "en": "156166151" } } } ],
        "DocumentCurrencyCode": "USD",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ClearTax LCC", "ar": "ﻛﻠﯾرﺗﺎﻛس ذ.م.م" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier Vat}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010182239" } },
                "PostalAddress": {
                    "StreetName": { "en": "AlAlmin Street", "ar": "ﺷﺎرع اﻟﻌﻠﻣﯾن" },
                    "BuildingNumber": { "en": "6623", "ar": "6623" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "PostalZone": "13241",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ALMARAI COMPANY", "ar": " ﺷرﻛﺔ اﻟﻣراﻋﻲ" } },
                "PartyTaxScheme": { "CompanyID": "301389666700003", "TaxScheme": { "ID": "VAT" } },
                "PostalAddress": {
                    "StreetName": { "en": "STREET NAME EN:Riyadh1", "ar": "أﺳم اﻟش" },
                    "AdditionalStreetName": null,
                    "BuildingNumber": { "en": "1212", "ar": "1212" },
                    "CityName": { "en": "CITY NAME EN", "ar": "أﺳم اﻟﻣدﯾﻧﺔ" },
                    "CitySubdivisionName": { "en": "CITY S.DIVISION EN ", "ar": "اﻟﻣدﯾﻧﺔ - ﻗطﺎع  " },
                    "PostalZone": "12345",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "B",
                "Item": {
                    "Name": { "en": "Item 1", "ar": "اﻟﺑﻧد ب" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "695.65" } },
                "InvoicedQuantity": { "value": "1" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "695.65" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "104.34" },
                    "RoundingAmount": { "currencyID": "USD", "value": "799.99" }
                }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "391.34" } },
            {
                "TaxAmount": { "currencyID": "USD", "value": "104.34" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "695.65" },
                        "TaxAmount": { "currencyID": "USD", "value": "104.34" },
                        "TaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "USD", "value": "695.65" },
            "TaxExclusiveAmount": { "currencyID": "USD", "value": "695.65" },
            "TaxInclusiveAmount": { "currencyID": "USD", "value": "799.99" },
            "PayableAmount": { "currencyID": "USD", "value": "799.99" }
        },
        "PaymentMeans": [
            {
                "PaymentMeansCode": 10,
                "InstructionNote": { "en": "refund", "ar": "" }
            }
        ]
    }
}""",

    "9. B2B Debit Note Mandatory Fields": """{
    "DeviceId": "{Device-Id}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "Test9876512121q1", "ar": "Test9876512121q1" },
        "InvoiceTypeCode": { "name": "0100000", "value": "383" },
        "IssueDate": "2024-01-29",
        "IssueTime": "12:15:48",
        "Delivery": [ { "ActualDeliveryDate": "2023-12-29" } ],
        "BillingReference": [ { "InvoiceDocumentReference": { "ID": { "ar": null, "en": "Test98" } } } ],
        "DocumentCurrencyCode": "USD",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ClearTax LCC", "ar": "ﻛﻠﯾرﺗﺎﻛس ذ.م.م" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier-VAT}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010182239" } },
                "PostalAddress": {
                    "StreetName": { "en": "AlAlmin Street", "ar": "ﺷﺎرع اﻟﻌﻠﻣﯾن" },
                    "BuildingNumber": { "en": "6623", "ar": "6623" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "13241",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ALMARAI COMPANY", "ar": " ﺷرﻛﺔ اﻟﻣراﻋﻲ" } },
                "PartyTaxScheme": { "CompanyID": "301389143500003", "TaxScheme": { "ID": "VAT" } },
                "PostalAddress": {
                    "StreetName": { "en": "STREET NAME EN:Riyadh1", "ar": "أﺳم اﻟش" },
                    "BuildingNumber": { "en": "1212", "ar": "1212" },
                    "CityName": { "en": "CITY NAME EN", "ar": "أﺳم اﻟﻣدﯾﻧﺔ" },
                    "CitySubdivisionName": { "en": "CITY S.DIVISION EN ", "ar": "اﻟﻣدﯾﻧﺔ - ﻗطﺎع  " },
                    "PostalZone": "12345",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "2",
                "Item": {
                    "Name": { "en": "Item B", "ar": "اﻟﺑﻧد ج" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "434.78" } },
                "InvoicedQuantity": { "value": "1" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "434.78" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "65.22" },
                    "RoundingAmount": { "currencyID": "USD", "value": "500.00" }
                }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "65.22" } },
            {
                "TaxAmount": { "currencyID": "USD", "value": "65.22" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "434.78" },
                        "TaxAmount": { "currencyID": "USD", "value": "65.22" },
                        "TaxCategory": {
                            "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" },
                            "TaxExemptionReasonCode": "", "TaxExemptionReason": { "en": "", "ar": null }
                        }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "USD", "value": "434.78" },
            "AllowanceTotalAmount": { "currencyID": "USD", "value": "0" },
            "TaxExclusiveAmount": { "currencyID": "USD", "value": "434.78" },
            "TaxInclusiveAmount": { "currencyID": "USD", "value": "500.00" },
            "PayableAmount": { "currencyID": "USD", "value": "500.00" }
        },
        "PaymentMeans": [
            {
                "PaymentMeansCode": "10",
                "InstructionNote": { "en": "Increase Item Price", "ar": "" }
            }
        ],
        "Note": { "en": "This is a computer generated invoice.", "ar": null }
    }
}""",

    "10. B2B Advance Invoice Mandatory": """{
    "DeviceId": "{Device-Id}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "TestAPI57301WSA9", "ar": "TestAPI57301WSA9" },
        "InvoiceTypeCode": { "name": "0100000", "value": "386" },
        "IssueDate": "2024-01-01",
        "IssueTime": "12:15:48",
        "Delivery": [ { "ActualDeliveryDate": "2024-01-29" } ],
        "BillingReference": [ { "InvoiceDocumentReference": { "ID": { "ar": null, "en": "APITest181234" } } } ],
        "DocumentCurrencyCode": "USD",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ClearTax LCC", "ar": "ﻛﻠﯾرﺗﺎﻛس ذ.م.م" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier-VAT}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010182239" } },
                "PostalAddress": {
                    "StreetName": { "en": "AlAlmin Street", "ar": "ﺷﺎرع اﻟﻌﻠﻣﯾن" },
                    "BuildingNumber": { "en": "6623", "ar": "6623" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "13241",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ALMARAI COMPANY", "ar": " ﺷرﻛﺔ اﻟﻣراﻋﻲ" } },
                "PartyTaxScheme": { "CompanyID": "301389168723453", "TaxScheme": { "ID": "VAT" } },
                "PostalAddress": {
                    "StreetName": { "en": "STREET NAME EN:Riyadh1", "ar": "أﺳم اﻟش" },
                    "BuildingNumber": { "en": "1212", "ar": "1212" },
                    "CityName": { "en": "CITY NAME EN", "ar": "أﺳم اﻟﻣدﯾﻧﺔ" },
                    "CitySubdivisionName": { "en": "CITY S.DIVISION EN ", "ar": "اﻟﻣدﯾﻧﺔ - ﻗطﺎع  " },
                    "PostalZone": "12345",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "Advance Invoice", "ar": "ﺗﻌدﯾل اﻟدﻓﻊ اﻟﻣﺳﺑق" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "173.91" } },
                "InvoicedQuantity": { "unitCode": "EA", "value": "1.00" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "173.91" },
                "TaxTotal": {
                    "TaxAmount": { "value": "26.09", "currencyID": "USD" },
                    "RoundingAmount": { "currencyID": "USD", "value": "200.0" },
                    "TaxSubtotal": [
                        {
                            "TaxableAmount": { "value": "173.91", "currencyID": "USD" },
                            "TaxAmount": { "value": "26.09", "currencyID": "USD" },
                            "TaxCategory": {
                                "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" },
                                "TaxExemptionReasonCode": "", "TaxExemptionReason": { "ar": "", "en": "" }
                            }
                        }
                    ]
                }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "26.09" } },
            {
                "TaxAmount": { "currencyID": "USD", "value": "26.09" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "173.91" },
                        "TaxAmount": { "currencyID": "USD", "value": "26.09" },
                        "TaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "USD", "value": "173.91" },
            "TaxExclusiveAmount": { "currencyID": "USD", "value": "173.91" },
            "TaxInclusiveAmount": { "currencyID": "USD", "value": "200.0" },
            "PayableAmount": { "currencyID": "USD", "value": "200.0" }
        },
        "Note": { "en": "This is a computer generated invoice.", "ar": null }
    }
}""",

    "11. B2C Simplified Invoice (Mandatory)": """{
    "DeviceId": "{Device-Id}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "Test311314a", "ar": "Test311314a" },
        "InvoiceTypeCode": { "name": "0200000", "value": "388" },
        "IssueDate": "2024-01-30",
        "IssueTime": "12:15:48",
        "DocumentCurrencyCode": "USD",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "ClearTax LCC", "ar": "ﻛﻠﯾرﺗﺎﻛس ذ.م.م" } },
                "PartyTaxScheme": { "CompanyID": "{Supplier-VAT}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010182239" } },
                "PostalAddress": {
                    "StreetName": { "en": "AlAlmin Street", "ar": "ﺷﺎرع اﻟﻌﻠﻣﯾن" },
                    "BuildingNumber": { "en": "6623", "ar": "6623" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "13241",
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {}
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "Item A", "ar": "اﻟﺑﻧد أ" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": {
                    "AllowanceCharge": {
                        "ChargeIndicator": "false",
                        "BaseAmount": { "currencyID": "USD", "value": "100.00" },
                        "Amount": { "currencyID": "USD", "value": "20" }
                    },
                    "PriceAmount": { "currencyID": "USD", "value": "80.00" }
                },
                "InvoicedQuantity": { "unitCode": "HMO", "value": "10" },
                "AllowanceCharge": [
                    {
                        "ChargeIndicator": "false",
                        "BaseAmount": { "currencyID": "USD", "value": "800" },
                        "MultiplierFactorNumeric": "10",
                        "Amount": { "currencyID": "USD", "value": "80" },
                        "AllowanceChargeReason": { "ar": "ﺧﺻم", "en": "Discount" },
                        "AllowanceChargeReasonCode": null
                    }
                ],
                "LineExtensionAmount": { "currencyID": "USD", "value": "720" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "108" },
                    "RoundingAmount": { "currencyID": "USD", "value": "828.00" }
                }
            },
            {
                "ID": "2",
                "Item": {
                    "Name": { "en": "Item B", "ar": "اﻟﺑﻧد ب" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "100.00" } },
                "InvoicedQuantity": { "value": "2" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "200.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "30.00" },
                    "RoundingAmount": { "currencyID": "USD", "value": "230.00" }
                }
            },
            {
                "ID": "3",
                "Item": {
                    "Name": { "en": "Item C", "ar": "اﻟﺑﻧد ج" },
                    "ClassifiedTaxCategory": { "ID": "Z", "Percent": "0.00", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "USD", "value": "50.00" } },
                "InvoicedQuantity": { "value": "2" },
                "LineExtensionAmount": { "currencyID": "USD", "value": "100.00" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "USD", "value": "0.00" },
                    "RoundingAmount": { "currencyID": "USD", "value": "100.00" }
                }
            }
        ],
        "AllowanceCharge": [
            {
                "ChargeIndicator": "false",
                "BaseAmount": { "currencyID": "USD", "value": "920" },
                "MultiplierFactorNumeric": "10",
                "Amount": { "currencyID": "USD", "value": "92" },
                "TaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "124.2" } },
            {
                "TaxAmount": { "currencyID": "USD", "value": "124.2" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "828" },
                        "TaxAmount": { "currencyID": "USD", "value": "124.2" },
                        "TaxCategory": { "ID": "S", "Percent": "15.00", "TaxScheme": { "ID": "VAT" } }
                    },
                    {
                        "TaxableAmount": { "currencyID": "USD", "value": "100.00" },
                        "TaxAmount": { "currencyID": "USD", "value": "0" },
                        "TaxCategory": {
                            "ID": "Z", "Percent": "0.00", "TaxScheme": { "ID": "VAT" },
                            "TaxExemptionReasonCode": "VATEX-SA-34-4",
                            "TaxExemptionReason": { "en": "Supply of a qualifying means of transport.", "ar": null }
                        }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "USD", "value": "1020" },
            "AllowanceTotalAmount": { "currencyID": "USD", "value": "92" },
            "TaxExclusiveAmount": { "currencyID": "USD", "value": "928" },
            "TaxInclusiveAmount": { "currencyID": "USD", "value": "1052.2" },
            "PayableAmount": { "currencyID": "USD", "value": "1052.2" }
        },
        "Note": { "en": "This is a computer generated invoice.", "ar": null }
    }
}""",

    "12. B2C Third Party Invoice (Mandatory)": """{
    "DeviceId": "{device id}",
    "EInvoice": {
        "ProfileID": "reporting:1.0",
        "ID": { "en": "1120ESI", "ar": "1120ESI" },
        "InvoiceTypeCode": { "name": "0210000", "value": "388" },
        "IssueDate": "2024-02-23",
        "IssueTime": "12:21:28",
        "Delivery": [ { "ActualDeliveryDate": "2024-02-23" } ],
        "BillingReference": [ { "InvoiceDocumentReference": { "ID": { "ar": null, "en": "156166151" } } } ],
        "DocumentCurrencyCode": "SAR",
        "TaxCurrencyCode": "SAR",
        "AccountingSupplierParty": {
            "Party": {
                "PartyLegalEntity": { "RegistrationName": { "en": "Maximum Speed Tech Supply LTD", "ar": null } },
                "PartyTaxScheme": { "CompanyID": "{supplier vat}", "TaxScheme": { "ID": "VAT" } },
                "PartyIdentification": { "ID": { "schemeID": "CRN", "value": "1010010000" } },
                "PostalAddress": {
                    "StreetName": { "en": "Prince Sultan", "ar": "اﻻﻣﯾر ﺳﻠطﺎن" },
                    "AdditionalStreetName": { "en": null, "ar": null },
                    "BuildingNumber": { "en": "2322", "ar": "2322" },
                    "PlotIdentification": { "en": "2892", "ar": "2892" },
                    "CityName": { "en": "Riyadh", "ar": "اﻟرﯾﺎض" },
                    "CitySubdivisionName": { "en": "Al Shohda Dist.", "ar": "ﺣﻲ اﻟﺷﮭداء" },
                    "PostalZone": "23333",
                    "CountrySubentity": { "en": "Riyadh Region", "ar": "ﻣﻧطﻘﺔ اﻟرﯾﺎض" },
                    "Country": { "IdentificationCode": "SA" }
                }
            }
        },
        "AccountingCustomerParty": {
            "Party": {}
        },
        "InvoiceLine": [
            {
                "ID": "1",
                "Item": {
                    "Name": { "en": "E-Book", "ar": "اﻟﻛﺗﺎب اﻻﻟﯾﻛﺗروﻧﻲ" },
                    "ClassifiedTaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
                },
                "Price": { "PriceAmount": { "currencyID": "SAR", "value": "150" } },
                "InvoicedQuantity": { "value": "1" },
                "LineExtensionAmount": { "currencyID": "SAR", "value": "150" },
                "TaxTotal": {
                    "TaxAmount": { "currencyID": "SAR", "value": "22.5" },
                    "RoundingAmount": { "currencyID": "SAR", "value": "172.5" }
                }
            }
        ],
        "AllowanceCharge": [
            {
                "ChargeIndicator": "false",
                "Amount": { "currencyID": "SAR", "value": "20" },
                "TaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
            }
        ],
        "TaxTotal": [
            { "TaxAmount": { "currencyID": "SAR", "value": "19.5" } },
            {
                "TaxAmount": { "currencyID": "SAR", "value": "19.5" },
                "TaxSubtotal": [
                    {
                        "TaxableAmount": { "currencyID": "SAR", "value": "130.00" },
                        "TaxAmount": { "currencyID": "SAR", "value": "19.5" },
                        "TaxCategory": { "ID": "S", "Percent": "15", "TaxScheme": { "ID": "VAT" } }
                    }
                ]
            }
        ],
        "LegalMonetaryTotal": {
            "LineExtensionAmount": { "currencyID": "SAR", "value": "150" },
            "AllowanceTotalAmount": { "currencyID": "SAR", "value": "20.00" },
            "TaxExclusiveAmount": { "currencyID": "SAR", "value": "130" },
            "TaxInclusiveAmount": { "currencyID": "SAR", "value": "149.5" },
            "PrepaidAmount": { "currencyID": "SAR", "value": "0" },
            "PaybleRoundingAmount": { "currencyID": "SAR", "value": "0" },
            "PayableAmount": { "currencyID": "SAR", "value": "149.5" }
        },
        "PaymentMeans": [
            {
                "PaymentMeansCode": 30,
                "InstructionNote": { "en": "Exporting of goods", "ar": "" },
                "PayeeFinancialAccount": { "PaymentNote": { "en": "", "ar": "" } }
            }
        ],
        "Note": { "en": "This is a computer generated invoice.", "ar": null }
    }
}"""
}

tabs = st.tabs(["UAE", "KSA", "France"])

with tabs[0]:
    scenario_names = list(UAE_PAYLOADS.keys())
    col1, col2 = st.columns([1, 2.5])
    
    with col1:
        st.write("UAE Scenarios")
        selected_scenario = st.radio(
            "Select a test case:", 
            scenario_names, 
            key="radio_uae",
            label_visibility="collapsed"
        )
        
    with col2:
        st.write("Payload")
        try:
            parsed_payload = json.loads(UAE_PAYLOADS[selected_scenario])
            formatted_payload = json.dumps(parsed_payload, indent=4)
            st.code(formatted_payload, language="json")
        except json.JSONDecodeError as e:
            st.error(f"Error parsing payload JSON: {e}")
            st.code(UAE_PAYLOADS[selected_scenario], language="json")

with tabs[1]:
    ksa_flow_type = st.selectbox("Transaction Type", ["B2B", "B2C"], key="ksa_flow_selector")
    st.markdown("---")
    
    filtered_ksa_scenarios = [name for name in KSA_PAYLOADS.keys() if ksa_flow_type in name]
    
    col1, col2 = st.columns([1, 2.5])
    
    with col1:
        st.write(f"{ksa_flow_type} Scenarios")
        if filtered_ksa_scenarios:
            selected_scenario_ksa = st.radio(
                "Select a test case:", 
                filtered_ksa_scenarios, 
                key="radio_ksa",
                label_visibility="collapsed"
            )
        else:
            st.info("No payloads found for this category.")
            selected_scenario_ksa = None
            
    with col2:
        st.write("Payload")
        if selected_scenario_ksa:
            try:
                parsed_payload_ksa = json.loads(KSA_PAYLOADS[selected_scenario_ksa])
                formatted_payload_ksa = json.dumps(parsed_payload_ksa, indent=4)
                st.code(formatted_payload_ksa, language="json")
            except json.JSONDecodeError as e:
                st.error(f"Error parsing payload JSON: {e}")
                st.code(KSA_PAYLOADS[selected_scenario_ksa], language="json")

with tabs[2]:
    st.write("France Payloads coming soon...")
