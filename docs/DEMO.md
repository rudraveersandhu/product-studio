# CLI walkthrough

[Watch the short walkthrough](demo.mp4). It demonstrates the deterministic local helper using the fictional Weekly Planner workspace. The video is rendered from real command output and simple explanatory title cards; it is **not** a recording of Claude Code or proof that a live model completed the workflow.

The commands are run from the repository root. Use a disposable copy when modifying the example or its recorded gates.

```bash
python3 plugins/product-studio/scripts/studio.py --root examples/weekly-planner-demo status
python3 plugins/product-studio/scripts/studio.py --root examples/weekly-planner-demo check prd
python3 plugins/product-studio/scripts/studio.py --root examples/weekly-planner-demo gate G4
python3 plugins/product-studio/scripts/economics.py examples/weekly-planner-demo/product-studio-workspace/economics-input.json
```

The sample is synthetic: all four approvals are example-only conditional records, not decisions by an actual founder. The example contains no genuine interview, acquisition, payment or product performance results.

Regenerate the example in a new empty directory:
```bash
python3 tools/build_example.py /path/to/new-empty-folder
```

The local tool computes fingerprints from exact input files and earlier approval records. A new example has different recording timestamps and potentially different approval hashes; that is expected.

For the actual command transcript and the stale-artifact check, see [demo-transcript.txt](demo-transcript.txt). Follow [SMOKE_TEST.md](SMOKE_TEST.md) to validate the Claude Code integration on your machine.

Optional: reproduce the video from the repository root with `python3 tools/render_demo.py` (requires Pillow, FFmpeg and DejaVu Sans/Mono fonts, unlike the standard-library-only plugin runtime).
