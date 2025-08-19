from uuid import uuid4
from django.http import JsonResponse, HttpResponseRedirect
from phonepe.sdk.pg.payments.v2.models.request.create_sdk_order_request import CreateSdkOrderRequest
from phonepe.sdk.pg.payments.v2.standard_checkout_client import StandardCheckoutClient
from phonepe.sdk.pg.payments.v2.models.request.standard_checkout_pay_request import StandardCheckoutPayRequest
from phonepe.sdk.pg.common.models.request.meta_info import MetaInfo

# Create your views here.

def phonepeAuth():
    client_secret = "YWE2ZTg5MjktY2YwOC00NjJkLThmMmItMjM5NDkwOGJlZDQz"
    client_id = "TEST-M23V2YDTGARCP_25071"
    client_version = 1  # insert your client version
    env = "SANDBOX"
    should_publish_events = False
    client = StandardCheckoutClient.get_instance(client_id=client_id,
                                                        client_secret=client_secret,
                                                        client_version=client_version,
                                                        env=env,
                                                        should_publish_events=should_publish_events)
    return client

# ✅ Django View for Payment Request
# this function for web app
def testPhonepe(request):
    client = phonepeAuth()
    unique_order_id = str(uuid4())  # unique order ID

    ui_redirect_url = "http://127.0.0.1:8000/redirect/"  # your redirect endpoint
    amount = 100000   # in paise => ₹100.00

    # Meta info (optional fields)
    meta_info = MetaInfo(udf1="udf1", udf2="udf2", udf3="udf3")

    # Create checkout request
    standard_pay_request = StandardCheckoutPayRequest.build_request(
        merchant_order_id=unique_order_id,
        amount=amount,
        redirect_url=ui_redirect_url,
        meta_info=meta_info
    )

    # Call PhonePe API
    standard_pay_response = client.pay(standard_pay_request)

    # Get redirect URL
    checkout_page_url = standard_pay_response.redirect_url

    # Redirect user to PhonePe payment page
    return HttpResponseRedirect(checkout_page_url)

def redirect(request):
    return JsonResponse({"status": "success"})



# this codes for api integrate to app
def phonepeAPI(request):
    client = phonepeAuth()
    unique_merchant_order_id = str(uuid4())
    ui_redirect_url = "https://www.merchant.com/redirect"
    amount = 100
    meta_info = MetaInfo(udf1="udf1", udf2="udf2", udf3="udf3") 

    sdk_order_request = CreateSdkOrderRequest.build_standard_checkout_request(merchant_order_id=unique_merchant_order_id,
                                                                        amount=amount,
                                                                        meta_info=meta_info,
                                                                        redirect_url=ui_redirect_url)
    create_order_response = client.create_sdk_order(sdk_order_request=sdk_order_request)
    ui_accepted_token = create_order_response.token
    
    return JsonResponse({"token": ui_accepted_token})