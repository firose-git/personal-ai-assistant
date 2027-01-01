#!/usr/bin/env bats

setup() {
    TEST_TMPDIR=$(mktemp -d)
    export PERSONALJARVIS_HOME="$TEST_TMPDIR/.personaljarvis"
    mkdir -p "$PERSONALJARVIS_HOME/.state"
    mkdir -p "$PERSONALJARVIS_HOME/src/rust/crates/personaljarvis-python"
    touch "$PERSONALJARVIS_HOME/src/rust/crates/personaljarvis-python/Cargo.toml"
    export UV_STUB_LOG="$TEST_TMPDIR/uv.log"
    : > "$UV_STUB_LOG"
    export PYTHON_STUB_LOG="$TEST_TMPDIR/python.log"
    : > "$PYTHON_STUB_LOG"
    mkdir -p "$PERSONALJARVIS_HOME/.venv/bin"
    cat > "$PERSONALJARVIS_HOME/.venv/bin/python" <<'EOF'
#!/usr/bin/env bash
echo "$0 $*" >> "$PYTHON_STUB_LOG"
exit "${PYTHON_STUB_EXIT:-0}"
EOF
    chmod +x "$PERSONALJARVIS_HOME/.venv/bin/python"
    # A function takes precedence over the script's self-healed PATH, even
    # on developer machines with a real uvx in ~/.local/bin.
    export UVX_STUB="$BATS_TEST_DIRNAME/stubs/uvx"
    uvx() { "$UVX_STUB" "$@"; }
    export -f uvx
    export PATH="$BATS_TEST_DIRNAME/stubs:$PATH"
    export SCRIPT="$BATS_TEST_DIRNAME/../../../scripts/install/build-extension.sh"
}

teardown() {
    [[ -n "${TEST_TMPDIR:-}" ]] && rm -rf "$TEST_TMPDIR"
}

@test "writes extension-built marker on success" {
    UV_STUB_EXIT=0 run bash "$SCRIPT"
    [ "$status" -eq 0 ]
    [ -f "$PERSONALJARVIS_HOME/.state/extension-built" ]
}

@test "writes extension-failed marker on failure" {
    UV_STUB_EXIT=1 run bash "$SCRIPT"
    [ "$status" -ne 0 ]
    [ -f "$PERSONALJARVIS_HOME/.state/extension-failed" ]
    [ -s "$PERSONALJARVIS_HOME/.state/extension-failed" ]
}

@test "removes prior failed marker on success" {
    touch "$PERSONALJARVIS_HOME/.state/extension-failed"
    UV_STUB_EXIT=0 run bash "$SCRIPT"
    [ ! -f "$PERSONALJARVIS_HOME/.state/extension-failed" ]
    [ -f "$PERSONALJARVIS_HOME/.state/extension-built" ]
}

@test "builds and verifies the extension in the runtime venv" {
    UV_STUB_EXIT=0 run bash "$SCRIPT"
    [ "$status" -eq 0 ]
    grep -Fx "VIRTUAL_ENV=$PERSONALJARVIS_HOME/.venv" "$UV_STUB_LOG"
    grep -Fx "maturin develop --uv -m $PERSONALJARVIS_HOME/src/rust/crates/personaljarvis-python/Cargo.toml" "$UV_STUB_LOG"
    grep -Fx "$PERSONALJARVIS_HOME/.venv/bin/python -c import personaljarvis_rust" "$PYTHON_STUB_LOG"
    [ ! -d "$PERSONALJARVIS_HOME/src/.venv" ]
}

@test "builds from a shell with an active conda env" {
    CONDA_PREFIX=/opt/conda CONDA_DEFAULT_ENV=base UV_STUB_EXIT=0 run bash "$SCRIPT"
    [ "$status" -eq 0 ]
    grep -Fx "CONDA_PREFIX=" "$UV_STUB_LOG"
}

@test "reports a failed runtime import and preserves its exit code" {
    touch "$PERSONALJARVIS_HOME/.state/extension-built"
    PYTHON_STUB_EXIT=7 run bash "$SCRIPT"
    [ "$status" -eq 7 ]
    [ ! -f "$PERSONALJARVIS_HOME/.state/extension-built" ]
    grep -q "failed in the serving venv ($PERSONALJARVIS_HOME/.venv)" "$PERSONALJARVIS_HOME/.state/extension-failed"
    grep -q 'exit=7' "$PERSONALJARVIS_HOME/.state/extension-failed"
}

@test "fails before compilation when the runtime venv is missing" {
    touch "$PERSONALJARVIS_HOME/.state/extension-built"
    rm -f "$PERSONALJARVIS_HOME/.venv/bin/python"
    run bash "$SCRIPT"
    [ "$status" -ne 0 ]
    [ ! -s "$UV_STUB_LOG" ]
    [ ! -f "$PERSONALJARVIS_HOME/.state/extension-built" ]
    grep -q "runtime venv not found" "$PERSONALJARVIS_HOME/.state/extension-failed"
}

@test "fails before compilation when the manifest is missing" {
    touch "$PERSONALJARVIS_HOME/.state/extension-built"
    rm -f "$PERSONALJARVIS_HOME/src/rust/crates/personaljarvis-python/Cargo.toml"
    run bash "$SCRIPT"
    [ "$status" -ne 0 ]
    [ ! -s "$UV_STUB_LOG" ]
    [ ! -f "$PERSONALJARVIS_HOME/.state/extension-built" ]
    grep -q "manifest not found" "$PERSONALJARVIS_HOME/.state/extension-failed"
}

@test "atomic rename — no .tmp file left behind" {
    UV_STUB_EXIT=0 run bash "$SCRIPT"
    leftover=$(find "$PERSONALJARVIS_HOME/.state" -name "*.tmp" 2>/dev/null | wc -l)
    [ "$leftover" -eq 0 ]
}
