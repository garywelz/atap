import AtapExport

open Lean

/-- Usage:
  atap_export MODULE TARGET SCOPE_PREFIXES ARGUMENT_ID CITATION EDITION DATE BLIND BLIND_NOTE MANIFEST_OUT
SCOPE_PREFIXES is a comma-separated list of module prefixes inside the scope cut. TARGET
must be a theorem. BLIND is `true` or `false`, set by the operator; BLIND_NOTE says why,
and goes into the encoding's notes. The bundle is printed to standard output; the
dropped-name manifest is written to MANIFEST_OUT. -/
unsafe def main (args : List String) : IO UInt32 := do
  let usage := "usage: atap_export MODULE TARGET SCOPE_PREFIXES ARGUMENT_ID CITATION EDITION DATE BLIND BLIND_NOTE MANIFEST_OUT"
  match args with
  | [modName, target, scope, argId, citation, edition, date, blindStr, blindNote, manifestOut] =>
    let blind ← match blindStr with
      | "true" => pure true
      | "false" => pure false
      | _ => IO.eprintln "BLIND must be true or false"; return 1
    initSearchPath (← findSysroot)
    enableInitializersExecution
    let mod := modName.toName
    let env ← importModules #[{ module := mod }] {} (trustLevel := 1024) (loadExts := true)
    let scopes := (scope.splitOn ",").filter (· ≠ "")
    try
      let (j, man) ← AtapExport.bundle env scopes target.toName argId citation edition date blind blindNote
      IO.FS.writeFile manifestOut (man.pretty ++ "\n")
      IO.println j.pretty
      return 0
    catch e =>
      IO.eprintln s!"atap_export: {e}"
      return 2
  | _ =>
    IO.eprintln usage
    return 1
