# Vendored node-libgpiod 0.6.0 (patched)

Source: https://github.com/sombriks/node-libgpiod (npm `node-libgpiod@0.6.0`), MIT, see LICENSE.
Only the runtime JS (`index.js`, `lib/*.js`) and C++ sources (`src/`) are included.
The addon is compiled by this plugin's root `binding.gyp` on `npm install`.

## Local patches

1. `src/bulk.cc:74`: `Nan::GetCurrentContext()->GetIsolate()` → `v8::Isolate::GetCurrent()`.
   `v8::Context::GetIsolate()` was removed in the V8 shipped with Node 26, so upstream 0.6.0
   fails to compile there (`'class v8::Context' has no member named 'GetIsolate'`).
   Behaviour is identical: Node runs one isolate per thread.

Remove this directory and return to the npm dependency once upstream releases a fix.
