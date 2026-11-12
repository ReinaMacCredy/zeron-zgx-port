# zgx check: errors new on main 7a0cf885a against 4b244feeb

luau-lsp 1.70.1 (scratchpad/luau-lsp-bin), zgx CLI at 1a8895a5. Base 1277 errors, main 1314. Same file + message counted as one kind; line numbers ignored.

New: 39

- ui/chat_fixture.luau:2693:5: error[TypeError]: Cannot call a value of type *error-type* in union:
- ui/device_stub.luau:452:26: error[TypeError]: Argument count mismatch. Function expects 1 argument, but none are specified
- ui/device_stub.luau:214:4: error[TypeError]: Cannot add property 'orientation' to table 'hub & { read outdated: false? }'
- ui/device_stub.luau:100:68: error[TypeError]: Type 'hub & { read outdated: false? }' does not have key 'orientation'
- ui/playbooks_fixture.luau:71:7: error[TypeError]: Key 'path' is missing from '{ id: string, question: string, source: string, subtitle: string, title: string }' in the type '{ id: string, path: string, prompt: string, question: string, root: string, source: string, title: string } | { id: string, path: string, prompt: string, question: string, source: string, title: string } | { id: string, question: string, source: string, subtitle: string, title: string }'
- ui/screens/device/float.luau:126:3: error[TypeError]: Cannot call a value of type *error-type* in union:
- ui/screens/device/float.luau:283:24: error[TypeError]: Expected this to be
- ui/screens/device/float.luau:360:33: error[TypeError]: Expected this to be
- ui/screens/device/float.luau:309:3: error[TypeError]: Unexpected array-like table item: the indexer key type of this table is not `number`.
- ui/screens/device/float.luau:314:3: error[TypeError]: Unexpected array-like table item: the indexer key type of this table is not `number`.
- ui/screens/device/float.luau:317:3: error[TypeError]: Unexpected array-like table item: the indexer key type of this table is not `number`.
- ui/screens/device/panel.luau:950:18: error[TypeError]: Expected this to be '"plus" | "arrow-right" | "arrow-up-right" | "check" | "clipboard" | "close" | "close-thin" | "copy" | "more-horizontal" | "pen" | "refresh" | "settings-minimalistic" | "settings" | "trash-bin-minimalistic" | "folder" | "alt-arrow-down" | "alt-arrow-left" | "alt-arrow-right" | "alt-arrow-right-bold" | "arrow-up" | "microphone" | "git-branch" | "worktree" | "shield-check" | "pen-new-square" | "lock-keyhole-unlocked" | "map-arrow-right" | "access-supervised" | "access-edits" | "access-full" | "monitor"... *TRUNCATED*', but got '"rotate"'
- ui/screens/settings/playbooks.luau:176:10: error[TypeError]: Expected this to be '("accent" | "danger" | "ghost" | "primary" | "secondary")?', but got 'string'
- ui/screens/settings/playbooks.luau:190:30: error[TypeError]: Expected this to be 'number', but got '"gap"'
- ui/screens/settings/playbooks.luau:190:48: error[TypeError]: Expected this to be 'number', but got '"items"'
- ui/screens/settings/playbooks.luau:227:20: error[TypeError]: Expected this to be 'ContainerProps?', but got '{any}'
- ui/screens/shell/fit.luau:330:4: error[TypeError]: Cannot call a value of type *error-type* in union:
- ui/screens/shell/fit.luau:152:25: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/settings.luau, ROOT/apps/zgx/ui/screens/shell/frame.luau, ROOT/apps/zgx/ui/screens/shell/view.luau, ROOT/apps/zgx/ui/screens/shell/fit.luau
- ui/screens/shell/frame.luau:10:13: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau, ROOT/apps/zgx/ui/screens/shell/frame.luau
- ui/screens/shell/frame.luau:380:25: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/settings.luau, ROOT/apps/zgx/ui/screens/shell/frame.luau
- ui/screens/shell/settings.luau:415:13: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/sidebar.luau, ROOT/apps/zgx/ui/screens/shell/view.luau, ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau
- ui/screens/shell/settings.luau:416:13: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau
- ui/screens/shell/settings.luau:417:13: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau
- ui/screens/shell/settings.luau:470:27: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/sidebar.luau, ROOT/apps/zgx/ui/screens/shell/view.luau, ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau
- ui/screens/shell/sidebar.luau:31:13: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau, ROOT/apps/zgx/ui/screens/shell/sidebar.luau
- ui/screens/shell/sidebar.luau:34:17: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/top_bar.luau, ROOT/apps/zgx/ui/screens/shell/view.luau, ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau, ROOT/apps/zgx/ui/screens/shell/sidebar.luau
- ui/screens/shell/sidebar.luau:2127:9: error[TypeError]: Expected this to be 'boolean', but got 'boolean?';
- ui/screens/shell/top_bar.luau:7:13: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/fit.luau, ROOT/apps/zgx/ui/screens/shell/settings.luau, ROOT/apps/zgx/ui/screens/shell/sidebar.luau, ROOT/apps/zgx/ui/screens/shell/top_bar.luau
- ui/screens/shell/top_bar.luau:54:24: error[TypeError]: Cyclic dependencies are only supported if all modules in the cycle use 'export' syntax. The following modules do not use 'export': ROOT/apps/zgx/ui/screens/shell/settings.luau, ROOT/apps/zgx/ui/screens/shell/sidebar.luau, ROOT/apps/zgx/ui/screens/shell/top_bar.luau
- ui/screens/tasks/card.luau:309:44: error[TypeError]: Key 'complete' not found in table 'Catalog'
- ui/screens/tasks/card.luau:333:13: error[TypeError]: Key 'complete' not found in table 'Catalog'
- ui/tests/chat_pages.test.luau:416:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
- ui/tests/chat_pages.test.luau:457:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
- ui/tests/device_float.test.luau:96:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
- ui/tests/device_float.test.luau:109:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
- ui/tests/device_float.test.luau:134:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
- ui/tests/device_float.test.luau:185:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
- ui/tests/device_float.test.luau:199:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
- ui/tests/device_float.test.luau:208:2: error[TypeError]: Argument count mismatch. Function expects 0 to 1 argument, but 2 are specified
