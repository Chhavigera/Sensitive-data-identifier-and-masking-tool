def mask_data(text, findings):
    masked_text = text
    for label, match in findings:
        masked = match[:2] + "x" * (len(match) - 4) + match[-2:]
        masked_text = masked_text.replace(match, masked)
    return masked_text
