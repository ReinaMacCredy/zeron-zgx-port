# U28 Device secondary review

Reviewed HEAD `4b244feeb0f2309a7b35ecd8b2b682c25a57f2fa`.

| id | severity | file:line | claim |
| --- | --- | --- | --- |
| D1 | medium | apps/zgx/src/device.rs:179 | A frame decoded after a stream ends erases its failure and retry control. |

## D1. A pending decode can hide an ended stream

**Scenario.** A frame arrives and is handed to the decoder thread. Before decoding finishes, the engine ends the frame watch with an error. `stream_ended` publishes the failure, but the previously queued frame subsequently reaches `show`, which unconditionally removes that failure. The UI then displays the last image without the failure overlay or its retry button, although the watch has ended and no more frames will arrive.

**Evidence.** `watch_frames` queues frame bytes independently of its end callback (`device.rs:283-295`); `stream_ended` sets `watch` to `None` and publishes the error (`device.rs:305-311`); `show` accepts the same stream generation and removes the error (`device.rs:172-180`). The failure overlay and retry button depend on `failed` in `apps/zgx/ui/screens/device/panel.luau:1362`.

**Smallest fix.** Do not clear an ended watch's failure when publishing an already queued frame. Clear it only when a new watch is armed, and ensure stale frames from an earlier watch cannot clear a newer watch's failure.

## Coverage and limits

Read the review brief, the previous partial review, the U28 report and review context, the relevant decision index, and all three commit statistics. Inspected the full Device host and Device panel diffs in `d189ddc3e`, the Device panel diff in `599f5350b`, and the corresponding HEAD stream failure path. This is a partial review: the remaining Device file diffs, the U28 Device changes in `cad2f88f7`, and the rest of the Device hub, input, watcher, and reconnect paths were not fully reviewed. The context output was truncated, so the full report and review were not read. No app or tests were run, as required by the brief.
