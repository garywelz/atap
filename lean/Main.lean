import AtapExport

open Lean

/-- Usage: atap_export MODULE TARGET SCOPE_PREFIXES ARGUMENT_ID CITATION EDITION DATE
SCOPE_PREFIXES is a comma-separated list of module prefixes inside the scope cut. -/
unsafe def main (args : List String) : IO UInt32 := do
  match args with
  | [modName, target, scope, argId, citation, edition, date] =>
    initSearchPath (← findSysroot)
    enableInitializersExecution
    let mod := modName.toName
    let env ← importModules #[{ module := mod }] {} (trustLevel := 1024) (loadExts := true)
    let scopes := (scope.splitOn ",").filter (· ≠ "")
    let j ← AtapExport.bundle env scopes target.toName argId citation edition date
    IO.println j.pretty
    return 0
  | _ =>
    IO.eprintln "usage: atap_export MODULE TARGET SCOPE_PREFIXES ARGUMENT_ID CITATION EDITION DATE"
    return 1
