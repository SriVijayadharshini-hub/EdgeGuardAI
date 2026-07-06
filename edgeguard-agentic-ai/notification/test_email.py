from gmail import send_email_notification

send_email_notification(
    prediction="Cooling Pump Failure",
    health=68,
    confidence=96,
    remaining_life="5 Days"
)