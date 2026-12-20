"""Customer CLI, Python SDK example and stdio MCP entry for the RevB pilot."""
import argparse
import asyncio
import csv
import hashlib
import json
import os
from pathlib import Path
import sys
import time
import uuid

import numpy as np
from scipy.signal import welch
from exg_studio.records import read_record

HOME = Path(__file__).resolve().parent
DATA = Path(os.environ['LOCALAPPDATA']) / 'ExG Studio Pilot'
ROOT = Path(os.environ.get('EXG_STUDIO_HUB_ROOT', DATA / 'Hub'))
ENDPOINT = ROOT / 'service' / 'endpoint.json'


def analyze(record, output):
    meta, counts, indices = read_record(record)
    if len(indices) < 4:
        raise ValueError('At least four samples required')
    settings = meta['settings']
    rate = settings['rate']
    rows = []
    for column, label in zip(settings['columns'], settings['labels'], strict=True):
        x = counts[:, column].astype(float)
        center = x - x.mean()
        f, power = welch(center, fs=rate, nperseg=min(len(x), rate * 2))
        use = f >= 1
        dominant = float(f[use][np.argmax(power[use])]) if use.any() and np.any(power[use]) else None
        rms = float(np.sqrt(np.mean(center**2)))
        rows.append(dict(channel=label, mean_counts=float(x.mean()), ac_rms_counts=rms,
                         peak_to_peak_counts=int(np.ptp(x)), dominant_hz=dominant,
                         nominal_ac_rms_uV=rms*meta['signal']['nominal_vref_v']*1e6/(8388607*settings['gain'])))
    result = dict(record_status=meta['status'], synthetic=bool(meta.get('synthetic')),
                  frames=len(indices), sample_rate=rate, seconds=len(indices)/rate,
                  sha256_manifest=hashlib.sha256((record/'manifest.json').read_bytes()).hexdigest(),
                  methods='Unfiltered ADC counts; RMS after mean removal; Welch Hann peak >=1 Hz; nominal input voltage.',
                  channels=rows)
    output.mkdir(parents=True, exist_ok=False)
    (output/'analysis.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf8')
    with (output/'channels.csv').open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    return result


async def connect(*, start_service=True):
    from exg_chain.launch import ensure_service
    from exg_chain.rpc import call
    if start_service:
        await ensure_service(ENDPOINT)
    else:
        try:
            await call(ENDPOINT, 'task.status')
        except (OSError, ValueError, TimeoutError) as error:
            raise RuntimeError('请先在 Windows 打开 START-HUB-SERVICE.cmd，或在 Studio 连接 Hub USB-C。') from error
    caps = await call(ENDPOINT, 'device.capabilities')
    from exg_chain.capabilities import SERVICE_VERSION
    if caps.get('service_version') != SERVICE_VERSION:
        raise RuntimeError('请在当前任务完成后通过本版 Studio 或 START-HUB-SERVICE.cmd 启动匹配的采集服务。')
    if not caps.get('studio_measurement', {}).get('schema', '').startswith('studio-revb-'):
        raise RuntimeError('Supported RevB Hub required. Select Hub USB-C in Studio.')
    return caps


def default_rate(caps):
    if caps.get('schema') != 'studio-revb-common8-1':
        raise RuntimeError('External reference acquisition requires a supported RevB pair')
    rate = 500 if caps.get('receiver_version') == 111 else 2000
    if rate not in caps.get('rates', []):
        raise RuntimeError('Check device rate capabilities before recording')
    return rate


async def capture(seconds):
    """Short common-reference bench example; use Studio for independent P/N."""
    if type(seconds) is not int or not 1 <= seconds <= 30:
        raise ValueError('Use 1..30 whole seconds for this example')
    from exg_chain.rpc import call
    from revb_acceptance.pilot_long import verify_record
    caps = (await connect())['studio_measurement']
    await call(ENDPOINT, 'device.inspect')
    rate = default_rate(caps)
    settings = await call(ENDPOINT, 'capture.plan', dict(seconds=seconds, rate=rate, preset='revb_common8', gain=1))
    request = uuid.uuid4().hex
    started = await call(ENDPOINT, 'capture.start', dict(seconds=seconds, rate=rate, settings=settings, request_id=request))
    job_id = started['job']['id']
    deadline = time.monotonic() + seconds + 100
    while time.monotonic() < deadline:
        state = await call(ENDPOINT, 'task.status')
        if (state.get('job') or {}).get('id') != job_id:
            raise RuntimeError('Recording owner changed')
        if state['state'] in ('READY', 'HOLD'):
            if state['state'] == 'HOLD':
                raise RuntimeError(str(state['job'].get('result')))
            result = await call(ENDPOINT, 'task.result')
            checked = verify_record(result, seconds * rate, False)
            return dict(rate=rate, frames=checked['frames'], crc32=checked['crc32'], path=checked['path'],
                        replay_verified=checked['replay_verified'], stop_confirmed=checked['quality']['stop_confirmed'])
        await asyncio.sleep(.5)
    raise TimeoutError('Finite recording deadline. Inspect task.status before taking further action.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    a = sub.add_parser('analyze')
    a.add_argument('record', type=Path, nargs='?', default=HOME/'Example')
    a.add_argument('--out', type=Path)
    sub.add_parser('inspect')
    sub.add_parser('service', help='Start the independent shared acquisition service')
    c = sub.add_parser('capture')
    c.add_argument('--seconds', type=int, choices=range(1, 31), metavar='1..30', default=5)
    sub.add_parser('mcp-config')
    mcp = sub.add_parser('mcp')
    mcp.add_argument('--sample-only', action='store_true', help='Expose the synthetic example without opening a device')
    args = parser.parse_args()
    if args.command == 'analyze':
        dest = args.out or DATA/'Analysis'/uuid.uuid4().hex
        result = analyze(args.record, dest)
        print(json.dumps(dict(output=str(dest), **result), indent=2))
    elif args.command == 'service':
        print(json.dumps(asyncio.run(connect()), ensure_ascii=True))
    elif args.command == 'capture':
        print(json.dumps(asyncio.run(capture(args.seconds)), indent=2))
    elif args.command == 'inspect':
        from exg_chain.rpc import call
        asyncio.run(connect())
        print(json.dumps(asyncio.run(call(ENDPOINT, 'device.inspect')), indent=2))
    elif args.command == 'mcp-config':
        print(json.dumps({'mcpServers': {'exg': {'command':sys.executable,
                         'args':[str(Path(__file__).resolve()), 'mcp']}}}, indent=2))
    elif args.command == 'mcp':
        from exg_chain.mcp import create_server
        from mcp.server import MCPServer
        if args.sample_only:
            server = MCPServer('ExG sample')
        else:
            caps = asyncio.run(connect(start_service=False))
            server = create_server(ENDPOINT)
            if not caps['studio_measurement'].get('sd_readonly_recovery', False):
                server.remove_tool('exg_chain_sd_recover')
                server.remove_tool('exg_chain_sd_recovery_status')

        @server.tool()
        def exg_chain_analyze_example():
            """Verify and analyze the bundled synthetic eight-channel record without capturing."""
            output = DATA/'Analysis'/uuid.uuid4().hex
            return dict(output=str(output), **analyze(HOME/'Example', output))

        server.run()


if __name__ == '__main__':
    main()
