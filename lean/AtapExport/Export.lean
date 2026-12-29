/-
ATAP exporter, version 0.1.0 (draft).

Turns the declaration dependency graph of one Lean theorem into an atlas bundle
(schema 0.1.0). It is a further encoding to compare with the blind encodings, not a
ground truth.

Scope cut: declarations whose module starts with one of the `scopeModules` prefixes
are inside the scope. A theorem inside the scope is a derived node (the target is the
`conclusion`, the others are `assertion`s), and the exporter follows its uses.
Everything it uses from outside the scope becomes a `premise` node and is not
followed: an `axiom` for an axiom, an `imported_theorem` for a theorem, and a
`definition` for any other constant. Definitions inside the scope are `premise`
nodes with subtype `definition` too.

Logical and notational infrastructure (equality, connectives, numerals, arithmetic
operator classes, instances, internal and auxiliary names) is dropped, never drawn;
the encoding's notes count what was dropped. Which constants count as infrastructure
is a choice of this exporter, recorded here and in the output, and is itself an
encoding decision.
-/
import Lean

open Lean

namespace AtapExport

/-- First name components treated as infrastructure and dropped. -/
def infraRoots : List String :=
  ["Eq", "HEq", "Iff", "And", "Or", "Not", "True", "False", "Exists", "Subtype",
   "PProd", "Prod", "PUnit", "Unit", "id", "inferInstance", "inferInstanceAs",
   "OfNat", "HAdd", "HMul", "HSub", "HDiv", "HMod", "HPow", "Add", "Mul", "Sub",
   "Div", "Mod", "Pow", "Neg", "LE", "LT", "GE", "GT", "Ne", "Decidable",
   "propext", "Classical", "Quot", "funext", "absurd", "congrArg", "congrFun",
   "congr", "rfl", "Function", "outParam", "semiOutParam", "letFun", "of_eq_true",
   "eq_self", "eq_true", "eq_false", "Bool", "BEq", "Lean", "Std", "Init",
   "trivial", "id_eq", "ite", "dite", "cast", "Exists.intro", "Nat.rec",
   "Nat.casesOn", "Membership", "Dvd", "Max", "Min", "Ord", "instDecidableEqNat"]

def isInfra (env : Environment) (n : Name) : Bool :=
  let s := n.toString
  let root := (n.components.headD Name.anonymous).toString
  infraRoots.contains root || infraRoots.contains s ||
  s.startsWith "inst" || (n.components.any fun c => c.toString.startsWith "inst") ||
  n.isInternalDetail || isAuxRecursor env n || isNoConfusion env n ||
  (n.components.any fun c => c.toString.startsWith "_" || c.toString.startsWith "match_"
    || c.toString.startsWith "proof_" || c.toString == "eq_1" || c.toString == "eq_def")

def moduleOf (env : Environment) (n : Name) : Name :=
  match env.getModuleIdxFor? n with
  | some idx => env.header.moduleNames[idx.toNat]!
  | none => `_main

def inScope (env : Environment) (scope : List String) (n : Name) : Bool :=
  let m := (moduleOf env n).toString
  scope.any fun p => m == p || m.startsWith (p ++ ".")

def directConsts (ci : ConstantInfo) : Array Name :=
  let fromType := ci.type.getUsedConstants
  let fromValue := match ci with
    | .thmInfo t => t.value.getUsedConstants
    | .defnInfo d => d.value.getUsedConstants
    | .opaqueInfo o => o.value.getUsedConstants
    | _ => #[]
  fromType ++ fromValue

/-- An auxiliary declaration that Lean generates while elaborating a proof
(for example `foo._proof_1` or `foo.match_1`). It is not drawn; its uses are
attributed to the declaration that uses it. -/
def isAuxDecl (n : Name) : Bool :=
  n.isInternalDetail || (n.components.any fun c =>
    let s := c.toString
    s.startsWith "_" || s.startsWith "match_" || s.startsWith "proof_")

/-- The constants a declaration uses, seeing through auxiliary declarations. -/
partial def usedConsts (env : Environment) (ci : ConstantInfo) : Array Name := Id.run do
  let mut out : Array Name := #[]
  let mut seen : Std.HashSet Name := {}
  let mut stack : Array Name := directConsts ci
  while !stack.isEmpty do
    let c := stack.back!
    stack := stack.pop
    if seen.contains c then continue
    seen := seen.insert c
    if isAuxDecl c then
      if let some aci := env.find? c then
        stack := stack ++ directConsts aci
    else
      out := out.push c
  return out

def ppType (env : Environment) (e : Expr) : IO String := do
  let ctx : Core.Context := { fileName := "<atap_export>", fileMap := default }
  let st : Core.State := { env }
  let (fmt, _) ← (Meta.MetaM.run' (PrettyPrinter.ppExpr e)).toIO ctx st
  return (toString fmt).replace "\n" " "

structure Node where
  id : String
  name : Name
  role : String
  subtype : Option String
  deriving Inhabited

def premiseSubtype (ci : ConstantInfo) : String :=
  match ci with
  | .axiomInfo _ => "axiom"
  | .thmInfo _ => "imported_theorem"
  | _ => "definition"

/-- Walk the dependency graph from `target`. Returns nodes, edges (from, to) by
name, and the number of distinct constants dropped as infrastructure. -/
def walk (env : Environment) (scope : List String) (target : Name) :
    Except String (Array Node × Array (Name × Name) × Nat) := Id.run do
  let some _ := env.find? target | return .error s!"unknown declaration {target}"
  let mut nodes : Array Node := #[{ id := "n1", name := target, role := "conclusion", subtype := none }]
  let mut index : Std.HashMap Name String := ({} : Std.HashMap Name String).insert target "n1"
  let mut edges : Array (Name × Name) := #[]
  let mut queue : Array Name := #[target]
  let mut dropped : Std.HashSet Name := {}
  let mut i := 0
  while h : i < queue.size do
    let cur := queue[i]
    i := i + 1
    let some ci := env.find? cur | continue
    for c in usedConsts env ci do
      if c == cur then continue
      if isInfra env c then
        dropped := dropped.insert c
        continue
      let some cci := env.find? c | continue
      if !index.contains c then
        let nid := s!"n{nodes.size + 1}"
        let isLocal := inScope env scope c
        let node : Node :=
          match cci, isLocal with
          | .thmInfo _, true => { id := nid, name := c, role := "assertion", subtype := none }
          | _, true => { id := nid, name := c, role := "premise", subtype := some "definition" }
          | _, false => { id := nid, name := c, role := "premise", subtype := some (premiseSubtype cci) }
        nodes := nodes.push node
        index := index.insert c nid
        if node.role == "assertion" then queue := queue.push c
      if !edges.contains (c, cur) then edges := edges.push (c, cur)
  return .ok (nodes, edges, dropped.size)

def safeId (s : String) : String :=
  String.map (fun ch => if ch.isAlphanum || ch == '.' || ch == '_' || ch == '-' then ch else '_') s

/-- Build the bundle JSON. -/
def bundle (env : Environment) (scope : List String) (target : Name)
    (argumentId citation edition date : String) : IO Json := do
  match walk env scope target with
  | .error e => throw <| IO.userError e
  | .ok (nodes, edges, dropped) =>
    let index : Std.HashMap Name String := nodes.foldl (fun m n => m.insert n.name n.id) {}
    let mut jnodes : Array Json := #[]
    for n in nodes do
      let some ci := env.find? n.name | continue
      let stmt ← ppType env ci.type
      let base : List (String × Json) :=
        [("id", n.id), ("role", n.role), ("label", n.name.toString),
         ("statement", if stmt.isEmpty then n.name.toString else stmt),
         ("notes", s!"Lean declaration {n.name} (module {moduleOf env n.name}).")]
      let fields := match n.subtype with
        | some st => base ++ [("premise_subtype", Json.str st)]
        | none => base
      jnodes := jnodes.push (Json.mkObj fields)
    let jedges : Array Json := edges.filterMap fun (a, b) =>
      match index.get? a, index.get? b with
      | some x, some y => some (Json.mkObj [("from", x), ("to", y)])
      | _, _ => none
    let encId := safeId s!"{argumentId}.lean-export.enc1"
    let tci := (env.find? target).get!
    let tstmt ← ppType env tci.type
    let theoremId := safeId s!"{argumentId}.theorem"
    let scopeStr := ", ".intercalate scope
    let encoding := Json.mkObj [
      ("encoding_id", encId), ("argument_id", argumentId), ("provenance", "new"),
      ("blind", Json.bool true),
      ("encoder", Json.mkObj [("model_family", "lean"),
        ("model", s!"Lean {Lean.versionString}, declaration dependency graph"),
        ("prompt_version", "atap_export 0.1.0"), ("date", date)]),
      ("status", "encoded"),
      ("pi_informed_review", Json.null),
      ("blinded_independent_review", Json.null),
      ("graph", Json.mkObj [("nodes", Json.arr jnodes), ("edges", Json.arr jedges),
        ("capsules", Json.arr #[]), ("assumptions", Json.arr #[])]),
      ("notes", s!"Exported from Lean by atap_export 0.1.0. Scope cut: modules {scopeStr}. Target {target}. {nodes.size} nodes, {jedges.size} edges; {dropped} distinct infrastructure constants dropped (see AtapExport/Export.lean, infraRoots). Edges come from the constants used in each declaration's type and proof term; tactic structure inside a proof is not seen. blind is true because the exporter is a program that reads only the Lean environment; it has seen no other encoding.")]
    return Json.mkObj [
      ("atlas_schema_version", "0.1.0"), ("record_type", "bundle"),
      ("theorems", Json.arr #[Json.mkObj [("theorem_id", theoremId), ("statement", tstmt),
        ("domain", "lean-export")]]),
      ("arguments", Json.arr #[Json.mkObj [("argument_id", argumentId), ("theorem_id", theoremId),
        ("method", s!"Lean proof of {target}"),
        ("source", Json.mkObj [("citation", citation), ("edition", edition),
          ("pages", "n/a (Lean declaration)"), ("public_domain", false)]),
        ("text_policy", "citation-only")]]),
      ("encodings", Json.arr #[encoding]),
      ("scopes", Json.arr #[Json.mkObj [("scope_id", safeId s!"{encId}.scope"),
        ("encoding_id", encId), ("target_node_id", "n1"), ("target_kind", "conclusion"),
        ("description", s!"Whole Lean proof of {target}, within the scope cut.")]])]

end AtapExport
