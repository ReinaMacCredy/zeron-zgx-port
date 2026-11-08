import CoreGraphics
import Foundation
let pid = Int32(CommandLine.arguments[1])!
let opts: CGWindowListOption = [.optionAll]
let list = CGWindowListCopyWindowInfo(opts, kCGNullWindowID) as! [[String: Any]]
var best: (Double, String) = (0, "")
for w in list where (w[kCGWindowOwnerPID as String] as? Int32) == pid {
  let b = w[kCGWindowBounds as String] as! [String: Any]
  let layer = w[kCGWindowLayer as String] as? Int ?? -1
  if layer != 0 { continue }
  let area = (b["Width"] as! Double) * (b["Height"] as! Double)
  if area > best.0 { best = (area, "window w=\(b["Width"]!) h=\(b["Height"]!) x=\(b["X"]!) y=\(b["Y"]!) onscreen=\(w[kCGWindowIsOnscreen as String] ?? 0)") }
}
print(best.1)
