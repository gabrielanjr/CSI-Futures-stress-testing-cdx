# A-share Index Futures Stress and Reverse Sizing

A Python standard-library CLI for hypothetical stress analysis. All bundled market levels and historical rows are **synthetic examples**, not market observations or trading advice. CLI runs without third-party packages. Python 3.6+ is intended.

## Run on Windows PowerShell

From the project root (`work/ashare_stress`):

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m ashare_stress.cli core-count
python -m ashare_stress.cli --out ..\outputs\forward forward --index IF --tenor M1 --lots 10
python -m ashare_stress.cli --out ..\outputs\reverse reverse --strategy IF_calendar --limit 100000
python -m ashare_stress.cli --out ..\outputs\history-demo history
python -m unittest discover -s ashare_stress -t .
```

`forward` accepts either a single contract (`--index`, `--tenor`, `--lots`) or a named strategy (`--strategy IF_calendar`). Reverse mode uses the same scenario set and reports the continuous unit-loss scale and package count. The `history` command is currently a CLI placeholder; import historical CSVs with the Python API in `historical.py`, where interpolation and window helpers are implemented. `historical_template.csv` gives a wide-table layout; `historical_synthetic.csv` is fabricated input for integration work and must never be described as observed history.

## Configuration

- `market.json`: FX, spot, multipliers, borrow snapshot, and four contract quote records per index. Synthetic quote records identify code, expiry, timestamp, type, and source.
- `strategies.json`: configurable fixed-ratio contract templates.
- `scenarios.json`: editable spot, annualized basis level/curve, joint example vectors, and direct point shock starter.

The run writes `run_manifest.json` with SHA-256 input summaries and `scenarios.csv`. Outputs include CNY and USD P&L; FX is applied once. `core-count` verifies the intended 13,431 scenario universe. The CLI caps evaluation to `--max-scenarios` (default 5,000) for bounded runtime, so its printed run count is distinct from the full configured universe. Increase the cap to run more.

## HTML calculator

Open `index.html` in Edge or Chrome. The page has editable position rows, per-leg relative Spot shocks, absolute basis point shocks (including parallel, curve, butterfly, roll and local-tenor presets), actual DTE calculation, equivalent Borrow bp, Borrow exposure BPV, USD/CNY stress P&L and CSV download. It runs entirely in the browser with no server. Its starter quotes are synthetic; replace them with a consistent market snapshot.

## Absolute basis shock and borrow conversion

Spot shocks remain relative returns in percent (for example `-10` means -10%). The `absolute_basis_shocks` block defines an absolute change in futures-minus-spot basis, in index points (for example +40 means F-S widens by 40 points). It is independent of the spot percentage shock and is designed to combine with spot profiles. Positive basis widening maps to a negative borrow move.

For each contract, with DTE in calendar days and `tau=DTE/365`: `delta_borrow_bp = -delta_basis_points / (spot * tau) * 10000`. The USD exposure proxy is `borrow_exposure_usd_per_bp = -MV_USD * DTE / 365 / 10000`; `borrow_pnl_usd = exposure * delta_borrow_bp`. `MV_USD` uses futures reference price × multiplier × signed lots / USDCNY. Under this convention, long futures benefit from basis widening; short futures lose. The proxy is first order and assumes fixed FX. Direct futures point shocks and basis shocks can describe the same futures repricing, so do not add both for the same movement.

Patterns in `scenarios.json` include parallel levels, front/back shocks, steepener/flattener, butterflies, roll crowding, and localized tenor shocks. The standalone HTML calculator executes the absolute-basis suite. The CLI core runner still uses the legacy annualized-basis loop and does not yet execute this new suite.

## Model and limits

ACT/365: `F_model = S * (1 - borrow * tau)`, with `borrow = -annualized relative basis`. Market quote anchoring uses the model price change from base to stress. Spot and annualized basis shocks are applied together. Annualized basis shocks in percentage points are converted to decimal rates. Each scenario estimates linear first-order futures P&L. This initial deliverable does not implement independent financing/borrow/dividend factor repricing, cash execution costs, margin, actual historical replay, expiry roll paths, or global constrained optimization. The provided history helpers only load rows, interpolate covered nodes without extrapolation, and form same-date windows; the CLI history mode does not claim completed market history results. Validate multipliers, delivery and last-trading-day conventions before live use.

No orders are placed.

---

# A 股股指期货压力与反向规模 CLI

这是一个仅依赖 Python 标准库的假设压力分析工具。内置点位、报价和历史行均为**合成示例**，不是市场观察或交易建议。

## Windows PowerShell 运行

在项目目录（`work/ashare_stress`）运行：

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m ashare_stress.cli core-count
python -m ashare_stress.cli --out ..\outputs\forward forward --index IF --tenor M1 --lots 10
python -m ashare_stress.cli --out ..\outputs\reverse reverse --strategy IF_calendar --limit 100000
python -m ashare_stress.cli --out ..\outputs\history-demo history
python -m unittest discover -s ashare_stress -t .
```

`forward` 可计算单合约，也可通过 `--strategy IF_calendar` 使用固定比例模板。反向模式用同一假设情景集报告连续规模及整数包数。`history` 目前是命令行占位；`historical.py` 提供读取、插值和窗口辅助函数。模板为宽表；合成 CSV 仅用于演示，不能称作历史观察。

每次运行会写入输入文件 SHA-256 摘要和 `scenarios.csv`。CLI 默认最多运行 5,000 条，完整配置情景数为 13,431；可用 `--max-scenarios` 调整。

## 模型与限制

使用 ACT/365 与 `F_model = S * (1 - borrow * tau)`，其中 `borrow = -年化相对基差`。市场报价通过模型基准至受压变动锚定；年化基差百分点转换为小数。当前版本尚未实现独立融资/融券/股息因子重估、执行成本、保证金、真实历史回放、到期换月路径或受约束的全局优化。历史模块目前只有辅助函数，CLI 不声称已完成历史市场结果。实盘前需核验乘数、交割及最后交易日口径。

只做分析，不下单。

