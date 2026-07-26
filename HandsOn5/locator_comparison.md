# Locator Comparison

| Locator | Syntax | Example | Advantage |
|----------|--------|---------|-----------|
| ID | By.ID | user-message | Fastest |
| Name | By.NAME | username | Good when ID unavailable |
| Class Name | By.CLASS_NAME | banner__title | Simple for unique classes |
| Tag Name | By.TAG_NAME | body | Finds HTML tags |
| CSS Selector | By.CSS_SELECTOR | #showInput | Fast and flexible |
| XPath | By.XPATH | //*[@id='message'] | Most powerful |

## Best Practices

- Prefer ID whenever available.
- Use CSS Selector over XPath for better performance.
- Avoid absolute XPath.
- Use Explicit Wait instead of time.sleep().