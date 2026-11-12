# Reina thật sự dựa vào gì trong Zeron: đọc 2340 tin nhắn (2026-10-06 đến 11-05)

Mục đích: xếp thứ tự port từ gpui (`crates/ui`) sang zgx (`apps/zgx`) theo cách dùng thật.

Quy ước: «...» là nguyên văn, giữ cả lỗi gõ. Mốc trích là `tháng-ngày session Ldòng`, dòng theo `user-messages.txt`. Cột zgx lấy từ `integrate-v02136/zgx-inventory.md` Phần 2.

## Kết luận ngắn

1. Vòng làm việc lõi của Reina là: nhiều thread song song, dán ảnh chụp và chỉ vào chỗ sai, bắt agent mockup HTML, duyệt, build, mở bản Dev xem, rebuild từ head. Mọi thứ phục vụ vòng này được dùng hằng ngày.
2. `html_render` và mockup là thứ cô dựa vào nhiều nhất mà zgx chưa có. Đề xuất `PROPOSAL.md` đang xếp nó ở Phase 4 cùng Device và Voice. Dữ liệu nói nên tách ra: `html_render` lên sớm, Device và Voice xuống cuối.
3. Tasks, Mission Control, Supervisor là phần tốn công xây nhất nhưng dùng thật rất ít và muộn. Chính cô nhận xét chúng «khá rối và phức tạp». Không nên port nguyên dạng.
4. Device panel và Voice gần như không xuất hiện: 1 và 2 tin. Computer use có nhiều lượt gọi vì agent dùng nó, chủ yếu để test chính Zeron, và cô đã chủ động muốn thay phần đó bằng driver gốc.
5. Chỉ đạo trực tiếp về port: driver nội bộ đi trước, làm private API, đổi tên (`11-05 b9c87aed L2329`, mục 5).

## Tính sổ tin nhắn

| Nhóm | Dòng |
|---|---|
| Tổng | 2340 |
| Trùng y hệt trong cùng session (vd. `59aba3ee` gần như mọi dòng đều đôi) | 396 |
| Bản sao ở session khác (`dcd13552` là bản của `80d46764`; `c97fdb04`, `016da55d` là bản của `bae5314a`) | 182 |
| Hệ thống: `[Request interrupted]` 61, nút Resume 14, `Delegated task` 5 | 80 |
| Do agent viết hoặc dán brief: tin peer, «Lead:», continuation sau compact, smoke test | 111 |
| **Còn lại, lời của Reina** | **1571** |
| Trong đó không liên quan Zeron (ráp PC, undervolt, game, malware, iPad, video) | 524 |
| Trong đó quanh Zeron, kể cả câu đáp ngắn như "a", "ok làm đi" | 1047 |

Không phải lời của Reina: **191 dòng** (111 + 80). Trùng và sao: 578 dòng.

524 dòng ngoài Zeron không vô nghĩa: chúng cho thấy Zeron là trợ lý chung của cô, gồm cả việc điều khiển PC qua SSH. Đây cũng là lý do đếm từ khóa sai: "profile" ở đó thường là profile của Afterburner hay Adrenalin («okay lưu vào profile 1 và tự áp dụng đi», 10-16 6dad7ddb L1044), còn "task" bị thổi lên bởi `Delegated task`, `task_status` và tin của agent.

## 1. Xếp hạng tính năng

Bốn loại: **Dùng** là chính cô dùng trong việc thật, gồm cả lỗi gặp khi dùng. **Nhờ** là bảo agent dùng trong việc thật. **Xây** là thiết kế, sửa, hỏi vì đang xây. **Thử** là thử một lần hoặc hỏi xem nó là gì.

Số là đếm tay theo tin đã khử trùng, một tin có thể thuộc nhiều dòng, sai số vài tin. Với session chuyên xây một tính năng, tôi tính cả câu đáp ngắn trong session đó vào Xây, nên số Xây thổi lên so với Dùng. Hai cột không so trực tiếp được.

### Nhóm A: dựa vào hằng ngày

| # | Tính năng | Dùng / Nhờ | Xây | Tính chất | zgx |
|---|---|---|---|---|---|
| 1 | Nhiều thread song song, mở thread mới, hỏi thread khác, link `@thread` | 43 | 3 | Thật, xuyên suốt | Chat có; `@` thread một phần |
| 2 | Mockup HTML, `html_render` | khoảng 103 lần đòi mockup, 7 Dùng | 15 | Thật, lõi quy trình | Không |
| 3 | Đính ảnh và trích đoạn chọn trong composer | 259 tin có ảnh, 55 tin trích đoạn | 0 | Thật, im lặng | Có |
| 4 | Compaction và điều khiển context | 15 + 4 | 78 + 22 | Thật và đau, vừa dùng vừa sửa liên tục | Không |
| 5 | iOS | 12 (đếm thiếu, xem Giới hạn) | 9 | Thật, cô dùng khi rời Mac | Ngoài zgx, dùng chung engine |
| 6 | Sidebar | ít nhất 5 | 29 | Thật, điều hướng hằng ngày | Có, thiếu nhóm kiểu T3 cần đối chiếu |
| 7 | Tab trên title bar | 2 | 8 | Thật, đòi cao | Một phần |
| 8 | Pill và tray (Working, Answer, sub-agent) | 8 | 7 | Thật, thiếu là kêu ngay | Một phần |
| 9 | Agent profiles | 7 | 37 | Thật ở vài profile, nhất là orchestrator | Không |
| 10 | Sub-agent nói chung, kể cả khác harness | 23 Nhờ | 12 | Thật. Không đồng nghĩa `delegate_task` | Không có badge |
| 11 | Wallpaper, kính, khung, look | 3 | khoảng 40 | Dùng im lặng, đòi cao | Wallpaper chat mới có; sau chat và khung không |
| 11b | Composer controls: effort, model picker, `/` lệnh, steer, gõ để focus, dán dài | 32 tin gộp cả Dùng và Xây | | Thật, dùng mỗi lượt gửi; Chat/Work thì xây 10-17 rồi không nhắc | Effort, queue, steer có; picker toggle và `/` một phần; chip profile, Chat/Work không |

Trích dẫn:

- **#1 thread.** «banjc check giúp tôi các thread chạy tỏng 1h gần nhất xem cái nào chưa mergre đồ thì hãy kêu nso merge nhé» (10-07 9d924683 L67). «mở 1 thread fix toàn bộ» (10-13 0beef256 L472). Đúng với số đo `send_message_to_thread` 52 lần trong 26 thread.
- **#2 mockup.** «tôi hay làm việc với ai kiểu kêu ai mockup và tôi xem duyệt đi» (10-23 15302f82 L1822). «hmm cho tôi hỏi một chút là sao bạn k call html mockup tool vậy nhỉ trước tôi thấy bạn calal thường xuyên» (10-31 71013f97 L2191). Xem cả trên điện thoại: «Preview mockup cho tôi đi tôi không ở mac» (10-30 71013f97 L2149). Khớp số đo 158 lần trong 33 thread.
- **#3 ảnh và trích đoạn.** Bằng chứng cấu trúc chứ không phải lời cô nói: 259 tin kèm ảnh, 55 tin trích đoạn, trong các session quanh Zeron. Không ai "nói về" tính năng này, nên đếm từ khóa sẽ bỏ sót. Cô nói rõ nhu cầu tiếp theo: «+ làm thêm cái @ todo á như @thread vậy để tôi khỏi chụp ảnh trong tương lai như bajazy giờ với bạn» (10-29 8ce48ab7 L2093).
- **#4 compaction.** «hiện giờ khi nó ocmpact ôết cha biet gì cả nên tệ» (10-24 b8d50015 L2061). «audit  và address issue này Image 1 tôi không hiểu tại sao thread này autocompact lại hoạt động vào lúc này» (10-22 e3b1c9e7 L1821). Context: «tôi muốn 1 session chạy 200k 1 sesison chạy 1m» (10-10 b89cff9c L347). Khớp số đo `compact` 64 lần trong 20 thread. Reminder trong tin cho thấy thread lên tới 529.7k context (10-16 04c7b461 L993).
- **#5 iOS.** «okay cài 1 bảng lên iphone của tôi để cho tôi dùng nges» (10-29 8ce48ab7 L2108). «New issue cho ios app Image 1  bạn thấy chứ issue là khi tôi chọn ảnh từ lib của tôi» (10-24 8ce48ab7 L1979). «Fix issues không thể @thread trên mobile» (11-02 d1c00f2a L2290). Hai tin đi từ việc cô đang ở ngoài: L2149 ở trên và «Audit và fix cái này tôi không thề xem preview html qua iOS» (10-30 6afd595b L2145).
- **#6 sidebar.** «khi làm với nhiềeeu chat thì tôi bị rối khi naivgate» (10-15 47ab59b1 L895). «Image 1 ủa sao cái gì mà done nó ở dưới working» (10-16 47ab59b1 L1016).
- **#7 tab.** «task mode và mison control cũ nó không hiện cái tab bả phía trên như inbox! nó làm tôi thấy rất tệ khi navigate» (10-22 8ce48ab7 L1780).
- **#8 pill.** «Image 1 fix thread này chạy backgourng  mà không có pill??» (11-01 71013f97 L2227). «+ fix issue này đó là bên sidebar báo 4 sub agent sao tôi chỉ thấy 3 trong pill?» (10-29 8ce48ab7 L2092).
- **#9 profile.** «Hello bạn taọ cho tôi 1 profile chuyên về orchestartor» (10-09 b2633468 L282). «Bạn đang là profile gì» (10-10 0e3eab2b L301). Lúc này đã dùng thật, nhưng 37 tin còn lại là lúc xây.
- **#10 sub-agent.** Mẫu lặp lại là chính agent ở lại thiết kế với cô, sub-agent làm phần sửa: «ok làm đi 2 cái kia dọn cái 3 làm cho sub agent chạy bạn ở lại với tôi thảo luận fix 1 xíu» (10-24 8ce48ab7 L2026). Khác harness: «Okay giờ nhá bạn chạy 7 sub agent opencode despseek 4.1 flash max để deep reviwe» (10-31 71013f97 L2181). Cô phân biệt với thread: «Image 1 sao lại là sub agent nhỉ? sub agent bị giới hạn khá nhiều so với thread mà» (10-19 8ce48ab7 L1474). `delegate_task` chỉ 12 lần trong 7 thread, tức cô nói "sub agent" chứ agent thường không gọi đúng tool đó.
- **#11 look.** «nó đẩy cái wallpaper của tôi lên á» (11-02 db69395b L2292). «fix sidechat không dùng backgine iamage» (10-31 71013f97 L2188).
- **#11b composer.** «Image 1 thêm cái slider lv thinking + đổi lv thinking trong Image 2 đây nữa» (10-14 7ebf6185 L574). «và thêm nữa ta chưa có ui cho : /context, /usage, /model, /mcp.» (10-24 8ce48ab7 L2054). Picker phải đầy đủ ở mọi chỗ: «bạn thấy model picker chứ suopper nó full như modelpier như bên composer» (10-19 8ce48ab7 L1522). Các tương tác cụ thể cô đòi nằm ở mục 3.

### Nhóm B: dùng thật nhưng không ngày nào cũng cần, hoặc qua agent

| # | Tính năng | Dùng / Nhờ | Xây | Tính chất | zgx |
|---|---|---|---|---|---|
| 12 | Computer use | 17 + 3 Nhờ, gần như không tự dùng | 24 | Agent dùng; cô cần nó tốt | Không, host nằm trong app |
| 13 | Nút Review | 7 | 45 | Xây nhiều, có dùng | Không |
| 14 | Dự đoán composer | 2, thêm suy luận bên dưới | 6 | Có khả năng dùng im lặng | Không |
| 15 | Sidechat và `/btw` | 4 | 28 | Có dùng; xây đợt 10-14 đến 10-17 | Một phần |
| 16 | Hạn mức và Usage | 11 tin, gồm cả xây; ý định chính là hạn mức gói | | Cô rất để ý quota | Không (inventory); `8f270d149` đã port trang Usage |
| 17 | Vuốt back/forward | 1 | 8 | Dùng thật, chê animation | Một phần |
| 18 | Skills | 5 (gọi `$`, `/simplify`) | 10 | Gọi skill thật; trang Skills mới xây 11-02 | `$` một phần; trang không |

- **#12 computer use.** Việc thật: «https://ttgshop.vn/buildpc bạn dô cái này chọn và build cho tôi được chứ» (10-09 00057c02 L258), «chỉnh profile https://www.upwork.com/nx/create-profile/rate» (10-13 651bb09c L483). Nhưng đánh giá thẳng: «tôi thấy bạn dùng cua thấy lỗi khá nhiều mở 1 thread và fix triệt để» (10-13 651bb09c L482). Có lúc cô bảo dùng bản của Codex thay vì của Zeron: «bạn dùng cua repl của codex để hỗ trợ nhé» (10-18 364c2c29 L1371), «bạn dùng cua của codex để thao tác đi» (10-29 8ce48ab7 L2098). Về 947 lượt gọi: tin nhắn không đủ để chia tỷ lệ, nhưng các tin cho thấy phần lớn việc là agent lái bản Dev để test Zeron (suy luận), và L1422 ở mục 5 là bước ngoặt. Tin chụp màn PC («bạn cap màn đi») đi qua SSH, tôi không tính vào `zeron/computer`.
- **#13 review.** «tôi kêu main nó kêu revew để nó tự revewi nhưng sau khi có kết quả reveiw về tôi không biết nó fix cái gì vì có tận 5 finding» (10-17 ff3637de L1349). Review lớn thì cô lại dùng thread riêng và sub-agent: «dùng sonet 5.5 max để làm sub agent review» (10-18 ca2a04f5 L1433).
- **#14 dự đoán.** «ý tôi là nó predit không ổn và hợp lý lắm á» (10-14 76440840 L570), chứng tỏ cô có dùng. **Suy luận, chưa kiểm chứng:** các câu gõ sạch dấu, xưng "mình", khác hẳn văn gõ thường của cô, có thể là gợi ý đã chấp nhận: «Chờ app mở lại rồi báo mình nhé, mình muốn test thử scroll diff ở trang Git xem còn lag không» (10-13 0beef256 L467), «xong rồi, check đi» lặp 8 lần (10-16 6dad7ddb từ L1060). Có thể kiểm bằng log prediction.
- **#15 sidechat.** «ý là cái sidechat kia tôi chụp cho bạn á lâu lâu nó mới xuất hiện là thứ nhất tôi muốn no alway show» (10-14 aeb2ba92 L594). «btw để riêng đi, và cái sidechat với fork tôi thấy ta nên gộp bạn thấy sao?» (10-17 d1544345 L1267).
- **#16 usage.** Điều cô muốn là hạn mức, không phải thống kê token: «eáf là cái usage limit á nhá Image 1 chwu skhoong phỉ là usgae token trên máy» (10-17 bdb3c17d L1250). Việc thật bám theo quota: «resume bởi vì dính limit ưu tiên bạn và sub agent tỏng threa này hoàn thành công việc và relase trước sau đó mới tính review tiếp vì quota tuần tôi còn có 4%» (10-20 8ce48ab7 L1698).
- **#17 vuốt.** «khi tôi dùng vuốt trên touchpad để di chuyển giữa các chat mà khi chat tôi muốn tới là draft chat thì nó sẽ qua new chat thay vì darft chat» (10-17 dd1cd7b5 L1284). «đổi aniamtions swipe tôi thấy tệ quá» (11-01 71013f97 L2249).
- **#18 skills.** «Use the skill [$stageshow]» kèm tên skill trong tin (11-02 b9c87aed L2277). Yêu cầu hiển thị: «khi load skill á thì show cả tên skill thay vì chữ skill này thôi nữa á» (10-15 58958668 L910).

### Nhóm C: chủ yếu là xây; dùng thật ít, muộn hoặc không thấy

| # | Tính năng | Dùng / Nhờ | Xây | Tính chất | zgx |
|---|---|---|---|---|---|
| 19 | Tasks | 11, từ 10-29 trở đi là chính | 73, gộp cùng Task Center và Mission Control | Bắt đầu dùng làm backlog | Không |
| 20 | Task Center, Mission Control | Một mission thật lớn (iOS) | gộp ở #19 | Xây nặng, sau đó bị gọt | Không |
| 21 | Supervisor | Rất ít | 9 | Xây | Không |
| 22 | Inbox, Needs you | 3 | 3 | Có dùng; là thước đo độ gọn | Không |
| 23 | PR page, Git panel | 7 | 44 | Xây đợt 10-07 đến 10-13; sau đó thưa | Một phần, qua plugin |
| 24 | Home widgets | Không rõ | 20 | Xây đợt 10-06, 10-07; vẫn chọn giữ | Không |
| 25 | Sidecar | Im lặng | 4 | Chỉ thấy chỉnh hình thức | Một phần |
| 26 | Terminal | 0 thấy được | 9 | Xây 10-10, sau đó gần như không nhắc | Có tab; thiếu dock |
| 27 | Browser annotate | 0 thấy được | 4 | Xây vì Take over vô dụng | Có |
| 28 | Split | 0 thấy được | 3 | Chỉ hỏi khi merge upstream; muốn kéo tab để split | Có |

- **#19 Tasks.** Dùng thật xuất hiện muộn: «check và design các tasks này với tôi và cho nó vào 0129 Image 1» (10-29 8ce48ab7 L2099). Vào 11-02 cô giao việc bằng link `zeron-task:` (L2279, L2284) và đòi claim: «cái task á như mấy task nãy tôi giao cho bạn thì bạn đã làm rồi đúng chứ nhưng ta thiếu 1 cái là kiểu khi bạn đọc thì bạn phải claim etc để tack và mark done đúng chứ?» (11-02 b9c87aed L2278). Quick capture cũng lộ ra qua đó: «khi mà nhấn đúp option để mở quicknote» (L2279). Số đo `tasks` chỉ 5 lần trong 2 thread, nên agent gần như chưa dùng.
- **#20 Mission Control.** Câu xây điển hình: «tôi muốn cái này ta phải y chang paseo toàn bộ điểm mạnh của paseo» (10-19 8ce48ab7 L1544). Khi dùng: «Start mison» (10-19 L1480), «ủa và tôi nhớ là mison kia làm nhiều lắm mà sao mà ít thế nhỉ hay tôi sai» (10-23 L1892). Rồi chính cô gọt: «Hmm giờ tôi muốn như này đó là Image 1 giữ lại cái này á unify task và misosn control? hmm tôi bị rối quá» (10-22 L1773), «Cái Plan mới là thay cho mison control cũ đúng chứ?» (10-31 71013f97 L2175).
- **#21 Supervisor.** «mockup và lam lại cái ui chỗ này Image 1 thứ nhata tôi không biết là super có đang hoạt odoodnjg hay không» (10-20 8ce48ab7 L1692). «cho tôi hỏi xíu đó là cái supervisor của ta ví dụ như tôi co thể kiểu trao toàn quyền cho nó để nso tự trả lời tự quyết định k á?» (10-20 L1657).
- **#22 Inbox.** Được dùng làm chuẩn: «tôi đề xuát dùng ngôn gnwux của inbonx Image 1 bạn thấy clena chứ» (10-22 L1798). Lỗi từ dùng thật: «cái mark all reax không haojt động khi tôi bấm nó vẫn thế» (10-31 71013f97 L2186), «tôi vào check thấy need you nhưng khi tôi mơ rachawngr biêt need you ở đâu á?» (10-23 L1859).
- **#23 PR và Git.** Xây: «Design lại cáo pr page một chút!» (10-07 a096c9a2 L76). Dùng thật: «Image 1 fix cái này khi mở diff ở git commit trang này +scroll ở đây bị lag» (10-13 0beef256 L468). Điều cô cần sau này nhỏ hơn: «tôi rất hay dùng worktree á mà wortree thì cái nhánh chỗ này không uodate» (11-02 05892bf7 L2255).
- **#24 Home.** «giữ» trước câu hỏi giữ hay bỏ 5 widget (10-30 71013f97 L2151).
- **#25 sidecar.** «cái sidecar của zeron á khi collapse á màu này tệ quá» (10-07 7582f08f L48). Tin ít nhưng cột này nhìn là đọc, có thể đếm thiếu nhiều.
- **#26 terminal.** Nhu cầu ban đầu: «tôi có thể mơ thêm 1 new tab bằng full terminal để chạy các cli á?» (10-10 6304d0b3 L312).
- **#27 annotate.** «cái take over của ta tôi thấy không có tác dụng gì hết á» (10-17 1bd79a90 L1120).
- **#28 split.** «cái này là sao? ... which option for split view?» là câu hỏi lúc merge (10-11 80d46764 L412). Nhu cầu tương lai trong L2250: «drag để split á mockup cho tôi».

### Nhóm D: nghi thức phát hành, hoặc không được dùng

| # | Tính năng | Tin | Tính chất | zgx |
|---|---|---|---|---|
| 29 | What's New | 16, Xây | Cô đòi đều mỗi bản, để giới thiệu; không phải đọc hằng ngày | Không |
| 30 | Docs | 12, Xây | Không thấy tin nào cô đọc Docs. Muốn agent đọc được | Không; `crates/docs` dùng lại được |
| 31 | Voice, dictation | 2 | Chỉ sửa icon và một ý tưởng companion | Một phần / Không |
| 32 | Device panel | 1 | Thử một lần | Không |

- **#29.** «à phần what new á từ bây giờ thì những gì như fix lỗi impriveemtn thì cho vào 1 kiểu implemen đại lạii vậy còn cái nào mới thì vẫn có naiktion nhá save cho tương lai luôn» (10-24 8ce48ab7 L2057).
- **#30.** «tạo 1 tool để agent festc doc trực tiếp khi user hỏi gì» (10-20 8ce48ab7 L1655).
- **#31.** «Fix cái voice icon chỗ này bị lệch nè» (10-24 8ce48ab7 L1966). Văn gõ của cô đầy lỗi gõ nên ít khả năng cô đọc chính tả nhiều, nhưng đây là suy luận yếu.
- **#32.** «Bạn chạy app demo mobile cho tôi xem đi bạn mở và debug qua devie của zeron á» (10-07 9824c2ca L59). Số đo `device_*` khoảng 2 lần.

### Ngoài danh sách nhưng nổi

- **Build & install từ head, bản Dev.** 32 tin rebuild, 14 tin đòi mở Dev. «rebuild bản chính tư mới nhất tôi sẽ vừa dùng vừa test» (10-22 8ce48ab7 L1806). «sau khi relsea xong hết trên github thì rebuild hoặc tạo 1 cái action build ios app từ head + build app từ head cho tôi khi toi cần tự bấm nhé!» (10-24 L2048). Port cần giữ được đường này.
- **Companion.** 35 tin, tất cả xây, nhánh riêng, không phải việc hằng ngày.
- **Chat / Work toggle, Mermaid.** Xây hoặc thử trong một ngày, sau đó không nhắc.
- **Đổi provider, Add provider, harness.** «tôi để ý nó rất thay dùng model của chính claude mà không dùng của harness khác» (10-20 L1694).

## 2. Cô phàn nàn gì nhiều nhất

1. **Quá nhiều cửa, cồng kềnh, rối.** «hiện tại ị quá cồng kềnh ? + nhiefu strep cùng chuwnsc năng etc á» (10-30 71013f97 L2148). «khi nhìn vào 2 cái này so sánh vói mison và superviosor thì 2 cái sau khá rối và phức tạp đúng chứ?» (10-22 8ce48ab7 L1783). «tôi nhìn vào cảm giác thông tin bị quá nhiều! tôi không thể focus vào những gì cần focus» (10-22 L1808). «nó bị phần mảnh á» (11-01 578aeab6 L2221).
2. **Cảm giác kém cao cấp so với T3, Synara.** «Tôi muốn thảo luận với bạn 1 chút đó lafsidebar của t3 về tổng thẻ aniaktjoin slectr khi hover font etc sao tôi thấy nó premium hơn của ta vajaay nhỉ» (10-16 d12597c3 L1099). «bạn thấy chứ nhìn clean hơn hẵn tôi k biết do sao ? do rust khác ts hay sao?» (10-16 L1095). «mấy cái viền đồ của ta sáng quá» (10-17 bdb3c17d L1241). «cái này trông như kiểu ai slop vậy á» (10-20 8ce48ab7 L1661). «tôi đã thử app mới và nhìn vào thì nó không được liền mạch á» (11-02 f1963c75 L2302).
3. **Animation thiếu, giật, nặng.** «khi chuyển sang không có animation á» (10-06 9133f077 L13). «nos bị nhảy dựt khi back về gây khó chịu» (10-19 8ce48ab7 L1530). «ok cái animation chỗ này tôi vẫn tháy chậm và nặng 1 chút! không nhẹ và nhanh» (10-23 L1857). «có naimtion mở nhưng thiếu animaiton đóng thoat etc» (11-02 82d36c85 L2274). «nó không được đồng nhất animation không được mượt cái thì có khung cái thì không có khung đen» (11-01 71013f97 L2228).
4. **Chậm và ăn máy.** «mac tôi là m1 max 64 ram nhưng khi tôi chạy các thread agent trên zron thì luôn roi vào tình trạng full load 100% cpu + hết ssd thường xuyên» (10-16 04c7b461 L990). «Khoang hot fix khi tôi scroll và tương tác nó rất lag!» (10-16 7915ccc4 L1076). «Audit zeron issue Image 1  write 145gb on ssd» (10-23 73d36de2 L1852). «xong thfi rebuild app luôn nhá app đang tôi tôi tháy bực quá» (10-22 dc8866d4 L1815).
5. **Không biết trạng thái.** «khi mà thread chạy! nó không chuyển sang tranjgthasi working tới khi tôi mở thread đó!» (10-22 L1770). «vì thế tôi kông biết là ddnag làm wỏ đâu và ddaxmerge chưa á?» (11-02 05892bf7 L2255). L2061 về compaction ở trên cũng thuộc loại này.
6. **Crash.** «check log tại sao zeron bị quit đột ngột» (10-08 0a35c17f L130). «zeron vừa bị tư quit check issue này và fix» (11-02 ec482b0e L2294). «zeron vừa bị crash pls resusme job mà các sun aegnt có thể bị huiyr» (11-04 b9c87aed L2325).
7. **Agent viết test bừa.** «nó bị 1 cái ván đề là viết test vô tội vạ fix 1 cái đơn giản cũng fix etc nói chung lf spam test» (10-11 7aca1812 L399).

## 3. Sở thích rewrite phải giữ

Tương tác:

- Gõ để focus và dán: «khi ở zeron á mà bấm bấm kỳ chữ gì sẽ auto focus và có chữ đó trong composer luôn á» (10-07 c12a2ebc L94). «làm cho nó cmd + v hay crtrl trên win cũng auto focus paste» (10-14 9a4eabbd L588).
- Steer không cắt ngang: «đoạn đó thì phải cho model sinh xong thì seter mới được chứ k huỷ ngay lúc đó» (10-17 de9b89d9 L1286).
- `/btw`: «làm cho /btw khi gõ xong tab t cái là vào luoon thay vì tab rồi enter» (10-17 d1544345 L1268). «có cho phép dùng /btw và /sidechat cùng 1 level» (L1277).
- Lệnh kiểu `/config` đi thẳng: «làm nó như /config có thể gửi trực tiếp như config trong lúc model đang trả lời mà không steer hay queue» (10-24 8ce48ab7 L2005).
- Stop không giết sub-agent: «khi tôi stop bạn thì sub agent bị dừng luôn ! Image 1  lẽ ra sub agent phải làm tiếp chứ?» (10-20 8ce48ab7 L1686).
- Agent tự compact là chạy ngay: «ta nên là khi agent call thì compact luôn và theo vơi scontinew with để suppoer?» (10-18 fec66d66 L1444).
- Context riêng từng chat: «khi ở chat khác tôi chọn context thì chat này cũng bị ảnh hưởng lẻ ra nó chỉ chat đó only thôi chứ!» (10-10 e423721e L382).
- Câu hỏi của chat con phải lên chat chính: «nó hỏi tôi không thấy dudowjd lẽ ra nó phải hỏi tool này lên main chat dudnsgc chứ!» (10-09 859c4e85 L276).
- Pill Answer đặt cạnh pill sub-agent: «+ như này đem cái gì pill anser lại đi» (10-31 71013f97 L2174), «hm bạn thấy sao nếu cho nó cùng type với pill sub agent và kế bên nó như cái command á?» (L2190).
- Thứ tự sidebar kiểu T3: «tôi nhớ bên t3 là done sẽ được đẩy lên đầu nếu có còn không thì working lên đầu» (10-16 47ab59b1 L1024). Có dòng thu gọn: «làm 1 cái dòng như Woking Image 2 này để tôi quick collapes» (10-16 d12597c3 L1101).
- Tab kiểu Dia: «Okay về cái tab tôi đề xuát làm như này giống tình duyệt dia của tôi á» (10-22 8ce48ab7 L1774). «khi click vào đó nó sẽ thu vào và mở ra các tba Lead và thread Lead is alway show» (L1809). Kéo tab: «khi tôi kéo github qua lại» theo tab thật (11-01 L2250).
- Sidechat luôn hiện và không che: «tôi đề xuất ăn vào sát trên mép của composer phía trên?» (10-14 aeb2ba92 L594).
- Bấm ra ngoài để đóng: «ảnh 1 thì khi bấm ra ngoài nó không đóng» (10-15 bb2ea354 L974).
- Hover thay chuột phải: «hover cái pin chat ênn chỗ khi hover thay vì phải chuột phải» (10-17 7e83b84e L1170). Nhưng sửa task thì phải có nút: «phải thêm cái edit chứ chuột phải để edit oke chứ?» (10-19 8ce48ab7 L1522).
- Tìm trong Settings chỉ đổi ở sidebar: «đó là searcht thì nó thay đổi bên sidebar search thôi á không phải bên chính như bây giờ» (11-02 05892bf7 L2251).
- Dán prompt dài thành đính kèm như Codex: «ủa bấm vào chip thì vẫn là attecment chứ codex họ làm thế mà» (10-18 11ba4394 L1366).
- Tên skill hiện ra và bấm được: L910 ở trên, «làm cái kiểu bấm vào thì mở dược skill bên side pane» (10-18 5e869fac L1378).

Hiển thị và mặc định:

- Token thay vì tiền: «à và mây cái chỗ $ Image 1  ta đổi thành token count nhé» (10-19 8ce48ab7 L1555).
- Mặc định đầy đủ: «Đầy đủ mặc định muốn tắt mở gì thì vào setting tắt» (10-30 4c517f5a L2128).
- Không trong suốt khó đọc: «chỉnh cho đừng trong suốt rất khó nhìn» (10-19 8ce48ab7 L1481). Chỉnh được: «cho điều chỉnh cái độ để nhìn chữ ở tab á» (10-24 L1959).
- Icon Zeron: «Bộ nút này dùng nút natvie của zeron» (10-19 19a308ba L1455). Icon theo harness và model: «dùng icon của model á» (10-08 59aba3ee L161).
- Composer không nhảy: «vị trí của composer bị đẩy lên cao hơn á?» (10-06 9133f077 L23).
- Thread hơn sub-agent cho việc lớn: L1474 ở trên.
- Model picker một loại: «dùng slider của 2 cái model picker á» (10-14 7ebf6185 L578).
- Quick note đủ sức như composer: «phải support full như composer» (11-02 b9c87aed L2278).

Quy trình:

- Mockup trước khi làm: «trước khi làm thì mocup tôi xem nhá» (10-17 364c2c29 L1125). Từng cái một: «mockup từng cái một» và «tôi bị rối quá bạn hỏi cái gì á» (10-15 bb2ea354 L980, L981). Mockup phải bấm được: «mock tôi k click được với toàn 1 màu đen» (10-08 69caa194 L219).
- Lặp lại tín hiệu chủ đạo: cô lấy T3 và Synara làm chuẩn, Codex cho computer use, Dia cho tab, Paseo cho điều phối. «làm y chang t3» (10-16 47ab59b1 L1020).

## 4. Về zgx và hướng upstream

Toàn bộ về zgx nằm trong ngày 11-04, 11-05, session `b9c87aed`:

- «Cái zgx là cái họ tự phát triển mới?» (L2315)
- «Thêm 1 câu nữa là nếu ta dùng zgx thì mọi thứ custom của ta phải viết lại theo họ?» (L2321)
- «Vậy nếu là họ có thể chuyển giữa zgx và goui qua setting?» (L2324)
- «Okay nãy bạn prefer option c đúng chứ tôi nghĩ là tôi chọn nó và đem zgx làm song song trong lab beta như họ để sẵn sàng bạn thấy sao đem plugin token đồ?» (L2318)
- «Okay giờ làm rõ cho tôi nhá tức là giờ cái plugin templates tôi tạm gọi là 1 là beta cần migrate qua zgx? Cái token tạm gọi là 2 thì tôi nghĩ ta nên làm nhưng mặc định là của fork bây giờ baj thấy sao» (L2317)
- «Vậy làm như bên upstream luôn, và cái này ta có thể custom không nhỉ?, còn về việc zgx tôi cần bạn list chi tiết để tôi xem» (L2331)
- «làm 1 2 3, còn về zgx là ta cần làm cả ui lẫn backend luôn hay sao» (L2337)
- «Okay đo toàn bộ làm chi tiết đây là 1 thay đổi lớn nên tôi cần bạn làm cần thận tôi cần overview để xem xét» (L2330)

Đọc lại: cô chọn chạy zgx song song trong Lab beta, chưa nói bỏ gpui, và vẫn đang hiểu chi phí. Câu hỏi mở trong `PROPOSAL.md` (thay hẳn hay hai app) chưa được cô trả lời trực tiếp trong dữ liệu này.

Về upstream nói chung:

- Muốn tách danh nghĩa nhưng vẫn bám sát: «tôi muốn tạo mới để không hiện forked nữa á ta ghi nguồn là okay , còn merge thì tôi hay kêu bạn mergre local» (10-17 f1ee250d L1302). «orign đồ thì tương lai ta vẫn merge và theo sát họ» (L1301).
- Lấy có chọn lọc: «lấy mấy cái này thôi» (10-29 8ce48ab7 L2106). So rồi thay nếu hơn: «hello bên remote có làm cái visual html á bạn mở 1 banrdev để so sanhs với fork của ta đi để tôi xem thử nếu ổn thì tôi sẽ thay cái đó» (10-16 7915ccc4 L1078).
- Trùng chức năng do merge: «sidechat là dô tôi dev còn fork là do orign dev và khi merge tôi có lẽ đã quên chú ý cái này?» (10-17 d1544345 L1267).
- Merge upstream là việc thường kỳ: «Merge lastes from origin» (10-06 6163672d L8), «Bên remote mới có bản mới interagter» (11-01 71013f97 L2226).

## 5. Về `zeron ui`, `ui_driver` và cách agent test

Chỉ đạo mới nhất, quan trọng nhất cho port:

> «CÓ, cái này bạn đọc các thread của tôi để hiểu rõ sau đó back lại với tôi nhá cho phép dọn để chuẩn bị đường,  cái zeron driver đồ của ta để bạn dirve á! cho nó là kiểu private api để ta test và điều phối app nội bộ chỉnh qua bản mới thành như vậy và đổi tên 2 cái đó+ ưu tiên port cái tool đó qua để tăng hiệu suất bạn test» (11-05 b9c87aed L2329)

Vì sao có driver:

- «okay tôi muốn thảo luận với bạn cái này đó là ta có nên làm tool naitve để cho agent dễ hơn khi mà code và debug zeron thay vì dùng cua như các thread tước mất thời guan tốn token và tài nguyên?» (10-18 5fdde4c7 L1422)
- «tôi muốn làm all! nhưng khoan đã cái này ta bật qua seting hay sao?» (L1424)
- «+ fix full toàn bộ đi» kèm trích «Cho Zeron tự chấp nhận yêu cầu duyệt của ui_driver_drive» (L1410)
- «okay còn cả ux ui ax animation etc thì sao + cac complex real task simaute?» (L1421)
- «hmm bạn thấy sao nếu ta cải thiện thêm cái này đó là zeron tool dể agent test native tool của zeron á» (10-23 15302f82 L1825)
- «okay và cải thiện toàn bộ bộ tool ui dirver còn yếu luôn nha cản thiện tăng cường khả năng tối đa cho nó!» (L1827)

Cách agent phải test:

- Mở bản mới và tự test: «okay giờ loop autonomous tới khi xong nhé khi build bản mới thì bạn mở instace mới để có thể autonmous test nhé» (10-13 06a8dd2a L462).
- Test thật, prompt tự nhiên: «tét thật trên zeron app instacne dev để xem hiệu quả và bạn hãy prompt nó tự nhiên như tôi prompt ngắn và clear để agent không bị bias» (10-16 3e8f113f L1008). «kiểu cho nó task thật và real luôn á opus thì med hoặc low là okay rồi» (L1009). «bạn test cái mult steop real work chưa?» (10-17 fec66d66 L1319).
- Model rẻ: «vài khi test e2e luôn luôn tét bằng haiku cho rẻ nhé!» (10-19 8ce48ab7 L1482).
- Bản để cô xem: «mở 1 bản dev cùng backend với bản chính đer tôi xem sidebar mới ra sao» (10-16 47ab59b1 L1021).
- Ảnh sắc nét: «Chụp bản nét nhá đừng có mờ nha» (10-23 8ce48ab7 L1855).
- Đừng đẻ test: L399 ở mục 2.

## Gợi ý thứ tự (suy luận của tôi từ dữ liệu trên, chưa được cô duyệt)

1. Driver nội bộ cho zgx trước, theo L2329.
2. Thứ thiếu trong vòng lõi: `html_render` và thẻ HTML, thẻ compaction và context theo từng chat, pill xuyên thread, link `@thread`, chip profile, nháp lưu được. Đây là chỗ khác `PROPOSAL.md`: `html_render` nên tách khỏi Phase 4.
3. Sidebar nhóm kiểu T3, tab kiểu Dia, gõ để focus, `/btw`, wallpaper sau chat, vuốt.
4. Computer use host và Review. Bền với việc agent cần, nhưng driver đã giảm bớt nhu cầu test.
5. Inbox và Tasks theo bản đã gọn, hỏi cô trước khi đụng Supervisor và mission. Không port nguyên Mission Control cũ.
6. Skills, Usage hạn mức, cây Settings, What's New, Docs (rẻ, cần cho nghi thức phát hành).
7. Sau cùng: Terminal dock, Device panel, Voice. Hỏi lại trước khi bỏ hẳn, vì các phần này có thể dùng im lặng.

## Giới hạn của dữ liệu

- **Chỉ có chữ cô gõ cho phiên Claude Code.** Thứ dùng im lặng bằng chuột bị đếm thiếu: sidecar, terminal, split, Files pane, kéo thả, phím tắt, đọc transcript. Vắng tin không có nghĩa không dùng. Muốn chắc về Terminal, Split, Sidecar, Voice và Device thì cần log thao tác hoặc hỏi thẳng cô.
- **Thread chạy trên harness khác không có mặt.** Lead iOS `ea73f877` gửi rất nhiều tin cho worker và ghi «Reina has answered the open decisions» (10-22 dfebcc51 L1817), nhưng tôi không đọc thấy các câu trả lời đó trong file. Vậy iOS bị đếm thiếu. Cô cũng nói tới Codex («cứ spam codex», 10-14 7ebf6185 L582). Việc qua Codex, OpenCode không thấy được ở đây.
- **Không so được theo id.** 26 id thread được nhắc tới không khớp id session nào, vì id thread Zeron khác id session harness. Ví dụ "Deep Dive Code Review" gửi tới `8ce48ab7` còn "Agent Task Creation Tool" gửi tới `ca2a04f5`. Vì vậy tôi không suy ra thread nào vắng chỉ từ id.
- **Khoảng trống ngày.** Không có tin ngày 10-21, 10-25 đến 10-28, 11-03. Một phần do dính hạn mức: «we hit the limits 3 day ago» (10-29 8ce48ab7 L2112). Phiên cloud ngày 11-02 (L2282 đến L2289) chỉ thấy lời giao việc, không thấy bên trong.
- **Dùng và xây bị trộn.** Cô chạy app từ head và phần lớn việc thật chính là xây Zeron. Một báo lỗi kèm ảnh có thể là dùng thật hoặc đang kiểm bản mới. Tôi tính Dùng khi tính năng không nằm trong đợt xây lúc đó, và đây là phán đoán.
- **Không mở ảnh.** 259 tin có ảnh, tôi chỉ đọc chữ và bối cảnh session, không xem ảnh. Có thể gán nhầm tính năng cho vài tin chỉ có "Image 1".
- **Số là đếm tay.** Danh sách dòng theo từng tính năng nằm trong file nháp của phiên này và không được giữ lại; dấu vết bền là số dòng trong các trích dẫn. Riêng số 103 tin mockup, 259 ảnh, 55 trích đoạn, 32 rebuild, 14 Dev là lọc theo mẫu trên tin đã khử trùng sau khi tôi đã đọc hết, có thể lẫn vài tin không đúng. Thứ hạng đáng tin hơn con số.
- **Inventory có thể cũ.** Cột zgx lấy theo v0.2.136 lúc đo; `8f270d149` đã thêm Usage sau đó.
