# Minimal latency measurement

Use only with applicable explicit authorization. Prefer existing logs and browser performance tooling; do not install dependencies or create a new telemetry service by default.

1. Select one reported slow route or action and an existing synthetic account. Record environment, commit/worktree, browser, device/network, dataset size, cache state and start/end definitions. Preserve existing previews and fixtures.
2. Capture one cold visit and immediate warm revisit. Define cold precisely (route compilation, browser cache, server cache, or process cold); do not clear caches or restart services without authorization. Use existing development logs to separate compilation. Production-like measurements require separately authorized build/runtime if not already available.
3. Record navigation/action start, first meaningful visual response, usable content, fresh content and confirmed mutation where relevant. Use browser Network and Performance traces, existing server timing spans and database timing evidence. Do not log credentials, tokens, customer data or private payloads. Avoid overlapping-span double counting.
4. If one comparison cannot isolate the bottleneck, propose the smallest additional measurement. For representative percentile claims collect an agreed sufficient sample under consistent conditions; label sample count, median/p75/p95 and limitations. Do not invent percentile values from sparse samples.
5. Compare identical conditions after a scoped correction when authorized. Report absolute milliseconds and budget misses; distinguish network/queue, compilation, server/auth, DB, transfer and rendering. A fast server response is not proof of fast usable content.

Example: 8.8 s development route request includes 7.0 s compile. Remaining 1.8 s is not automatically database time. Warm request and browser paint evidence determine the next target. Do not change production architecture solely to reduce local compilation.

Minimal evidence record: route/action; environment; cold/warm definition; sample count; feedback ms; usable ms; confirmed/fresh ms; compile ms; server/auth/DB/transfer/render spans where available; budget; remaining gap; evidence pointer. Use NR for unmeasured. No full trace dumps unless requested.
