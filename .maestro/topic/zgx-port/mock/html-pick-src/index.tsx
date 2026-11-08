import { useEffect, useRef, useState } from 'react'
import { Bar, Check, Collapse, Fly, Stage, Swap, Text, Window, type Act, type Rect } from '../../kit'
import './pick.css'

type G = 'A' | 'B' | 'C'
type S = {
  A: string | null; B: string | null; C: string | null
  order: G[]; landed: G[]
  fly: { id: string; from: Rect; to: Rect; go: boolean } | null
  note: string; sent: boolean
}

const GROUPS: { g: G; name: string; opts: [string, string][] }[] = [
  { g: 'A', name: 'Góc trang', opts: [['A1', 'Bo góc thường'], ['A2', 'Nổi sát đỉnh']] },
  { g: 'B', name: 'Thanh tab', opts: [['B1', 'Có viền'], ['B2', 'Không viền']] },
  { g: 'C', name: 'Rail', opts: [['C1', 'Ảnh sát mép'], ['C2', 'Cùng tông']] },
]
const labelOf = (id: string) => GROUPS.flatMap((g) => g.opts).find((o) => o[0] === id)![1]
const NOTE = '+ header của C2'

const initial: S = { A: null, B: null, C: null, order: [], landed: [], fly: null, note: '', sent: false }
const poster: S = { ...initial, A: 'A2', B: 'B2', C: 'C1', order: ['A', 'B', 'C'], landed: ['A', 'B', 'C'], note: NOTE }

async function choose(a: Act<S>, s: () => S, id: string) {
  const g = id[0] as G
  if (s()[g]) {
    a.put({ [g]: id } as Partial<S>)
    return
  }
  const first = s().order.length === 0
  a.put((c) => ({ [g]: id, order: [...c.order, g] }) as Partial<S>)
  await a.wait(first ? 300 : 200)
  a.put({ fly: { id, from: a.rect(`badge-${id}`), to: a.rect(`code-${g}`), go: false } })
  await a.wait(30)
  a.put((c) => ({ fly: { ...c.fly!, go: true } }))
  await a.wait(500)
  a.put((c) => ({ fly: null, landed: [...c.landed, g] }))
}

function demo() {
  return async function script(a: Act<S>) {
    let cur = initial
    const put = a.put.bind(a)
    a.put = (p) => { const patch = typeof p === 'function' ? p(cur) : p; cur = { ...cur, ...patch }; put(patch) }
    const pick = async (id: string) => {
      a.mark(id)
      await a.click({ at: `tile-${id}`, x: 0.8, y: 0.55 })
      await choose(a, () => cur, id)
      await a.wait(320)
    }
    await a.wait(800)
    await pick('A2')
    await pick('B1')
    await pick('C1')
    await pick('B2')
    a.mark('note')
    await a.move({ at: 'input', x: 0.7, y: 0.5 })
    await a.type('note', NOTE, { interval: 50 })
    await a.wait(500)
    a.mark('send')
    await a.click({ at: 'send', x: 0.5, y: 0.5 })
    a.put({ sent: true })
    await a.move({ x: 672, y: 120 })
    await a.wait(3200)
  }
}

type Ev = { t: 'tile'; id: string } | { t: 'clear'; g: G } | { t: 'note'; v: string } | { t: 'send' }
function live(bus: { current: (e: Ev) => void }) {
  return async function script(a: Act<S>) {
    let cur = initial
    const put = a.put.bind(a)
    a.put = (p) => { const patch = typeof p === 'function' ? p(cur) : p; cur = { ...cur, ...patch }; put(patch) }
    const q: Ev[] = []
    let wake: (() => void) | null = null
    bus.current = (e) => { q.push(e); wake?.() }
    for (;;) {
      if (!q.length) await new Promise<void>((r) => { wake = r })
      wake = null
      const e = q.shift()!
      if (cur.sent && e.t !== 'note') continue
      if (e.t === 'tile') {
        const g = e.id[0] as G
        if (cur[g] === e.id) a.put((c) => ({ [g]: null, order: c.order.filter((x) => x !== g), landed: c.landed.filter((x) => x !== g) }) as Partial<S>)
        else await choose(a, () => cur, e.id)
      } else if (e.t === 'clear') {
        a.put((c) => ({ [e.g]: null, order: c.order.filter((x) => x !== e.g), landed: c.landed.filter((x) => x !== e.g) }) as Partial<S>)
      } else if (e.t === 'note') a.put({ note: e.v })
      else if (cur.order.length || cur.note) a.put({ sent: true })
    }
  }
}

function Code({ id, name, hide }: { id: string; name?: string; hide?: boolean }) {
  return <span className="pk-code" data-target={name} style={hide ? { visibility: 'hidden' } : undefined}>{hide ? id : <Swap id={id}>{id}</Swap>}</span>
}

function Tile({ id, s }: { id: string; s: S }) {
  const on = s[id[0] as G] === id
  return (
    <button type="button" className="pk-tile" data-target={`tile-${id}`} data-cursor="pointer" data-on={on || undefined} data-quiet={(s.sent && !on) || undefined} data-ev={`tile:${id}`}>
      <span className="pk-code" data-target={`badge-${id}`}>{id}</span>
      <span className="pk-tile__label">{labelOf(id)}</span>
      <span className="pk-tile__mark"><Check on={on} size={14} /></span>
    </button>
  )
}

function Card({ s }: { s: S }) {
  const n = s.order.length
  return (
    <div className="pk-card">
      <div className="pk-card__head">
        <span className="pk-card__title">Khung app</span>
        <span className="pk-card__count"><Swap id={s.sent ? 'sent' : String(n)}>{s.sent ? 'Đã gửi' : n === 3 ? 'Đủ 3 mục' : `${n}/3 đã chọn`}</Swap></span>
      </div>
      {GROUPS.map((g) => (
        <div className="pk-group" key={g.g}>
          <span className="pk-group__name">{g.name}</span>
          {g.opts.map(([id]) => <Tile key={id} id={id} s={s} />)}
        </div>
      ))}
    </div>
  )
}

function Slot({ g, s, live: isLive }: { g: (typeof GROUPS)[number]; s: S; live: boolean }) {
  const id = s[g.g]
  return (
    <span className="pk-slot" data-filled={id ? '' : undefined}>
      <span className="pk-slot__empty">{g.name}</span>
      <span className="pk-slot__chip">
        <Code id={id ?? g.opts[0][0]} name={`code-${g.g}`} hide={!s.landed.includes(g.g)} />
        <span className="pk-slot__label"><Swap id={id ?? ''}>{id ? labelOf(id) : ''}</Swap></span>
        {isLive && <button type="button" className="pk-x" aria-label="Bỏ" data-ev={`clear:${g.g}`}>×</button>}
      </span>
    </span>
  )
}

function Composer({ s, isLive }: { s: S; isLive: boolean }) {
  const shown = s.sent ? [] : s.order
  const note = s.sent ? '' : s.note
  const ready = shown.length > 0 || note.length > 0
  const words = isLive
    ? <input className="pk-input" data-input value={note} placeholder={shown.length ? 'Thêm ghi chú hoặc gửi luôn' : 'Hỏi gì đó...'} />
    : note ? <span className="pk-typed">{note}<span className="pk-caret" /></span> : <span className="pk-ph">{shown.length ? 'Thêm ghi chú hoặc gửi luôn' : 'Hỏi gì đó...'}</span>
  return (
    <div className="pk-composer">
      <Collapse open={shown.length > 0}>
        <div className="pk-tray">
          {GROUPS.map((g) => <Slot key={g.g} g={g} s={s} live={isLive} />)}
        </div>
      </Collapse>
      <div className="pk-line" data-target="input" data-cursor="ibeam">
        {words}
      </div>
      <div className="pk-foot">
        <span className="pk-model">Opus 5.5</span>
        <button type="button" className="pk-send" data-target="send" data-cursor="pointer" data-ready={ready || undefined} data-ev="send" aria-label="Gửi">
          <svg width="14" height="14" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" d="M12 19V5M6 11l6-6 6 6" /></svg>
        </button>
      </div>
    </div>
  )
}

function Sent({ s }: { s: S }) {
  return (
    <Collapse open={s.sent} from="below">
      <div className="pk-sent">
        <div className="pk-bubble">
          <div className="pk-sent__chips">
            {s.order.map((g) => (
              <span className="pk-sentchip" key={g}><span className="pk-code">{s[g]}</span>{labelOf(s[g]!)}</span>
            ))}
          </div>
          {s.note && <div className="pk-sent__note">{s.note}</div>}
        </div>
      </div>
    </Collapse>
  )
}

function Scene({ s, isLive }: { s: S; isLive: boolean }) {
  return (
    <Window
      className="pk-win"
      title="Thiết kế khung app"
      sidebarWidth={148}
      sidebar={
        <div className="pk-side">
          <Bar w={70} h={7} r={3} tone={2} />
          <div className="pk-side__row" data-on=""><Text>Thiết kế khung app</Text></div>
          {[92, 64, 104, 78, 58, 88].map((w, i) => <div className="pk-side__row" key={i}><Bar w={w} h={7} r={3} tone={1} /></div>)}
        </div>
      }
    >
      <div className="pk-body">
        <div className="pk-thread">
          {[[150, '84%', '62%'], [210, '70%', '78%'], [190, '76%', '58%']].map(([q, a1, a2], i) => (
            <div className="pk-past" key={i}>
              <Bar w={q as number} h={28} r={14} tone={1} className="pk-past__q" />
              <Bar w={a1 as string} h={7} r={3} tone={2} />
              <Bar w={a2 as string} h={7} r={3} tone={2} />
            </div>
          ))}
          <Text className="pk-say">Ba chỗ cần chọn, bấm thẳng vào thẻ nhé:</Text>
          <Card s={s} />
          <Sent s={s} />
        </div>
        <Composer s={s} isLive={isLive} />
      </div>
    </Window>
  )
}

export default function PickComposer() {
  const q = new URLSearchParams(location.search)
  const [mode, setMode] = useState<'demo' | 'live'>(q.get('mode') === 'live' ? 'live' : 'demo')
  const [nonce, setNonce] = useState(0)
  const bus = useRef<(e: Ev) => void>(() => {})
  const host = useRef<HTMLDivElement>(null)
  useEffect(() => {
    if (mode !== 'live' || !host.current) return
    const el = host.current
    const click = (e: Event) => {
      const t = (e.target as HTMLElement).closest('[data-ev]') as HTMLElement | null
      if (!t) return
      const [k, v] = t.dataset.ev!.split(':')
      if (k === 'tile') bus.current({ t: 'tile', id: v! })
      if (k === 'clear') bus.current({ t: 'clear', g: v as G })
      if (k === 'send') bus.current({ t: 'send' })
    }
    const input = (e: Event) => { const t = e.target as HTMLInputElement; if (t.dataset.input !== undefined) bus.current({ t: 'note', v: t.value }) }
    const key = (e: KeyboardEvent) => { if (e.key === 'Enter' && (e.target as HTMLElement).dataset.input !== undefined) bus.current({ t: 'send' }) }
    el.addEventListener('click', click); el.addEventListener('input', input); el.addEventListener('keydown', key)
    return () => { el.removeEventListener('click', click); el.removeEventListener('input', input); el.removeEventListener('keydown', key) }
  }, [mode])
  const isLive = mode === 'live'
  return (
    <div className="pk-page">
      <div className="pk-bar">
        <div className="pk-seg">
          <button data-sel={!isLive || undefined} id="m-demo" onClick={() => { setMode('demo'); setNonce((n) => n + 1) }}>Xem demo</button>
          <button data-sel={isLive || undefined} id="m-live" onClick={() => { setMode('live'); setNonce((n) => n + 1) }}>Tự bấm</button>
        </div>
        <button className="pk-again" id="again" onClick={() => setNonce((n) => n + 1)}>Làm lại</button>
      </div>
      <div ref={host} id="example">
        <Stage<S>
          key={`${mode}-${nonce}`}
          width={720}
          height={600}
          theme="dark"
          accent="#ec83b7"
          tokens={{ '--ss-success': '#ec83b7' }}
          initial={initial}
          poster={poster}
          play="once"
          script={isLive ? live(bus) : demo()}
          cursor={isLive ? undefined : { at: { x: 660, y: 300 } }}
          className="pk"
        >
          {(s) => (
            <>
              <Scene s={s} isLive={isLive} />
              {s.fly && <Fly from={s.fly.from} to={s.fly.to} go={s.fly.go} held duration={480}><span className="pk-code pk-code--fly">{s.fly.id}</span></Fly>}
            </>
          )}
        </Stage>
      </div>
      <div className="pk-notes">
        <div>
          <h3>Khay trên ô gõ</h3>
          <p>Mỗi nhóm một ô cố định, thấy ngay còn thiếu gì. Chọn lại thì đổi tại chỗ. Ghi chú gõ tự do bên dưới. Dùng lại khay chip mà composer đã có cho annotation.</p>
          <p className="pk-cost">Tốn thêm 34 pt chiều cao composer khi đang chọn.</p>
        </div>
        <div>
          <h3>Chỉ đưa vào, không tự gửi</h3>
          <p>Bấm trong trang chỉ đưa lựa chọn vào composer. Nút gửi nằm ở composer. Gửi xong, thẻ giữ lại lựa chọn và không bấm được nữa.</p>
        </div>
      </div>
      <div className="pk-notes">
        <div>
          <h3>Agent viết</h3>
          <pre>{`<button data-zeron-pick="A2"
  data-zeron-group="A"
  data-zeron-label="Nổi sát đỉnh">`}</pre>
        </div>
        <div>
          <h3>Agent nhận</h3>
          <pre>{`+ header của C2

Đã chọn trong "Khung app":
A = A2 (Nổi sát đỉnh)
B = B2 (Không viền)
C = C1 (Ảnh sát mép)`}</pre>
        </div>
      </div>
    </div>
  )
}
