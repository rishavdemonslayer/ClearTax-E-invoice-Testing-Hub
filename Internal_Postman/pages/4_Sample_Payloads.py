import streamlit as st
import json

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
    st.write("KSA Payloads coming soon...")

with tabs[2]:
    st.write("France Payloads coming soon...")
