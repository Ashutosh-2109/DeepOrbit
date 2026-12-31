# 001 · Selecting an interaction driver

**Proposed for Windows**

Use an app API when it can verify the result, then Windows UI Automation for named controls. For a managed browser session use Playwright locators. Only consider pixel coordinates after the user selects an app and the driver validates the current frame, monitor scale and bounds.

This costs more integration work per app. In return, we can detect moved controls and check the resulting value. If a control cannot be identified uniquely, fall back to Guide.

The initial driver stays in memory so tests can reproduce stale observations and failed writes.
