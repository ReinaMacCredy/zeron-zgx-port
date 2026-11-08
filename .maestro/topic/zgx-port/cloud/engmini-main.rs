// Stand-in for apps/zeron's zeron-engine bin (which links gpui): the
// background engine from env, plus the probes the zgx host asks it.
fn main() -> anyhow::Result<()> {
    let args: Vec<String> = std::env::args().collect();
    match args.get(1).map(String::as_str) {
        Some("--noop-browser") => Ok(()),
        Some("--version" | "-V") => {
            println!("zeron-engine {}", zeron_update::current_version());
            Ok(())
        }
        Some("--build-id") => {
            println!("{}", zeron_engine::build_id());
            Ok(())
        }
        None | Some("engine") | Some("headless") => {
            let _ = tracing_subscriber::fmt()
                .with_env_filter(tracing_subscriber::EnvFilter::from_default_env())
                .with_writer(std::io::stderr)
                .try_init();
            let edge_token = std::env::var("ZERON_EDGE_TOKEN").ok();
            let harness = match std::env::var("ZERON_HARNESS").as_deref().map(str::trim) {
                Ok("mock") => zeron_engine::HarnessId::Mock,
                _ => zeron_engine::HarnessId::Mock,
            };
            let config = zeron_engine::EngineConfig {
                data_dir: zeron_cli::paths::data_dir(),
                edge_url: zeron_cli::edge_url_from_env(),
                ipc_port: zeron_cli::ipc_port_from_env(),
                default_harness: harness,
                org_id: std::env::var("ZERON_ORG_ID").ok(),
                workos_client_id: zeron_cli::workos_client_id_from_env(&edge_token),
                edge_token,
            };
            let runtime = tokio::runtime::Runtime::new()?;
            if args.get(1).map(String::as_str) == Some("headless") {
                runtime.block_on(zeron_engine::Engine::new(config).run())
            } else {
                runtime.block_on(zeron_engine::Engine::new(config).run_managed())
            }
        }
        Some(other) => anyhow::bail!("engmini: `{other}` is not served here (no gpui-free zeron_app)"),
    }
}
