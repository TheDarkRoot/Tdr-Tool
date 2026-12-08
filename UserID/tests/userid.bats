#!/usr/bin/env bats

setup() {
  DIR="$( cd "$( dirname "$BATS_TEST_FILENAME" )/.." && pwd )"
}

@test "version prints v2.2.0" {
  run bash "$DIR/UserID.sh" --version
  [ "$status" -eq 0 ]
  [[ "$output" == *"v2.2.0"* ]]
}

@test "help exits 0 and shows usage" {
  run bash "$DIR/UserID.sh" --help
  [ "$status" -eq 0 ]
  [[ "$output" == *"Usage"* ]]
}

@test "unknown option fails" {
  run bash "$DIR/UserID.sh" --bogus
  [ "$status" -ne 0 ]
}

@test "csv row count equals sites.txt entry count" {
  expected=$(grep -cvE '^\s*#|^\s*$' "$DIR/sites.txt")
  run bash -c "bash '$DIR/UserID.sh' testuser --csv 2>/dev/null | wc -l"
  [ "$status" -eq 0 ]
  [ "$output" -eq "$expected" ]
}

@test "json output is valid" {
  bash "$DIR/UserID.sh" testuser -j > "$BATS_TMPDIR/u.json" 2>/dev/null
  run python3 -c "import json,sys; d=json.load(open('$BATS_TMPDIR/u.json')); sys.exit(0 if len(d)>0 else 1)"
  [ "$status" -eq 0 ]
}

@test "marker-absent means found" {
  run bash -c "echo 'hello world' | grep -q 'not found'"
  [ "$status" -ne 0 ]   # marker yok -> profil var mantigi
}
