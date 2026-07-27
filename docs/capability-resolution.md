# Capability Resolution

Requests are resolved in a fixed order:

1. `platform_capability`
2. `installed_skill`
3. `native_agent_tool`
4. `compatibility_route`
5. `minimal_adapter_request`

Later routes are selected only when earlier routes are unavailable,
disabled, incompatible, or rejected by policy.
