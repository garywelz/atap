/-
ATAP exporter, version 0.1.1 (draft).

Turns the declaration dependency graph of one Lean theorem into an atlas bundle
(schema 0.1.0). It is a further encoding to compare with the blind encodings, not a
ground truth.

Scope cut: declarations whose module starts with one of the `scopeModules` prefixes
are inside the scope. A theorem inside the scope is a derived node (the target is the
`conclusion`, the others are `assertion`s), and the exporter follows its uses.
Everything it uses from outside the scope becomes a `premise` node and is not
followed: an `axiom` for an axiom, an `imported_theorem` for a theorem, and a
`definition` for any other constant. Non-theorems inside the scope are `premise`
nodes too, typed the same way. "definition" here is a pragmatic declaration class
(definitions, structures, constructors, recursors, opaque constants), not a claim
that the proof unfolds the constant. The target must be a theorem.

The exporter is a separately specified formal encoding, not an implementation of the
prose encoder packet: it has no case or assumption nodes, and it draws a premise for
every constant used in a declaration's type or proof term, whether or not the proof
unfolds it. `blind` is set by the operator for each export, as the packet does for
chat encoders.

Logical and notational infrastructure (equality, connectives, numerals, arithmetic
operator classes, instances, internal and auxiliary names) is dropped, never drawn;
the encoding's notes count what was dropped, and a separate manifest lists every
dropped name with the rule that dropped it, whether it came from a type or a proof
term, and the first declaration that used it. Auxiliary declarations that are seen
through are listed apart from dropped ones. Which constants count as infrastructure
is a choice of this exporter, recorded here and in the output, and is itself an
encoding decision. The filter is unchanged from 0.1.0, which is kept as the baseline;
any change to it gets a new version.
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

/-- The rule that drops `n` as infrastructure, if any. The rules and their order are
those of 0.1.0's `isInfra`; only the reason is now reported. -/
def dropReason (env : Environment) (n : Name) : Option String :=
  let s := n.toString
  let root := (n.components.headD Name.anonymous).toString
  if infraRoots.contains root then some s!"infraRoots: first component {root}"
  else if infraRoots.contains s then some "infraRoots: whole name"
  else if s.startsWith "inst" || (n.components.any fun c => c.toString.startsWith "inst") then
    some "instance name (a component starts with inst)"
  else if n.isInternalDetail then some "internal name"
  else if isAuxRecursor env n then some "auxiliary recursor"
  else if isNoConfusion env n then some "noConfusion"
  else if n.components.any fun c => c.toString.startsWith "_" || c.toString.startsWith "match_"
    || c.toString.startsWith "proof_" || c.toString == "eq_1" || c.toString == "eq_def" then
    some "auxiliary or equation-lemma component"
  else none

def isInfra (env : Environment) (n : Name) : Bool := (dropReason env n).isSome

def moduleOf (env : Environment) (n : Name) : Name :=
  match env.getModuleIdxFor? n with
  | some idx => env.header.moduleNames[idx.toNat]!
  | none => `_main

def inScope (env : Environment) (scope : List String) (n : Name) : Bool :=
  let m := (moduleOf env n).toString
  scope.any fun p => m == p || m.startsWith (p ++ ".")

/-- The constants a declaration uses, each with where it occurs: `type` or `proof term`
(the value of a theorem, definition or opaque constant). -/
def directConsts (ci : ConstantInfo) : Array (Name × String) :=
  let fromType := ci.type.getUsedConstants.map (·, "type")
  let fromValue := match ci with
    | .thmInfo t => t.value.getUsedConstants
    | .defnInfo d => d.value.getUsedConstants
    | .opaqueInfo o => o.value.getUsedConstants
    | _ => #[]
  fromType ++ fromValue.map (·, "proof term")

/-- An auxiliary declaration that Lean generates while elaborating a proof
(for example `foo._proof_1` or `foo.match_1`). It is not drawn; its uses are
attributed to the declaration that uses it. -/
def isAuxDecl (n : Name) : Bool :=
  n.isInternalDetail || (n.components.any fun c =>
    let s := c.toString
    s.startsWith "_" || s.startsWith "match_" || s.startsWith "proof_")

/-- The constants a declaration uses, seeing through auxiliary declarations, in the same
order as 0.1.0 (node ids depend on it). Also returns the auxiliary declarations seen
through. -/
partial def usedConsts (env : Environment) (ci : ConstantInfo) : Array Name × Array Name := Id.run do
  let mut out : Array Name := #[]
  let mut aux : Array Name := #[]
  let mut seen : Std.HashSet Name := {}
  let mut stack : Array Name := (directConsts ci).map (·.1)
  while !stack.isEmpty do
    let c := stack.back!
    stack := stack.pop
    if seen.contains c then continue
    seen := seen.insert c
    if isAuxDecl c then
      aux := aux.push c
      if let some aci := env.find? c then
        stack := stack ++ (directConsts aci).map (·.1)
    else
      out := out.push c
  return (out, aux)

/-- Where each used constant occurs: `type` or `proof term`. A constant reached through an
auxiliary declaration counts as occurring where that declaration does. -/
partial def originsOf (env : Environment) (ci : ConstantInfo) : Std.HashMap Name (Array String) := Id.run do
  let mut res : Std.HashMap Name (Array String) := {}
  let mut seen : Std.HashSet (Name × String) := {}
  let mut stack : Array (Name × String) := directConsts ci
  while !stack.isEmpty do
    let (c, o) := stack.back!
    stack := stack.pop
    if seen.contains (c, o) then continue
    seen := seen.insert (c, o)
    if isAuxDecl c then
      if let some aci := env.find? c then
        stack := stack ++ (directConsts aci).map fun (d, _) => (d, o)
    else
      let cur := res.getD c #[]
      if !cur.contains o then res := res.insert c (cur.push o)
  return res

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

/-- One dropped constant: the rule that dropped it, where it occurred, and the first
declaration that used it. -/
structure Dropped where
  name : Name
  reason : String
  origins : Array String
  firstUser : Name
  deriving Inhabited

/-- Walk the dependency graph from `target`, which must be a theorem. Returns nodes,
edges (from, to) by name, the dropped constants, and the auxiliary declarations
seen through. -/
def walk (env : Environment) (scope : List String) (target : Name) :
    Except String (Array Node × Array (Name × Name) × Array Dropped × Array Name) := Id.run do
  let some tci := env.find? target | return .error s!"unknown declaration {target}"
  let .thmInfo _ := tci | return .error s!"{target} is not a theorem; atap_export exports theorems only"
  let mut nodes : Array Node := #[{ id := "n1", name := target, role := "conclusion", subtype := none }]
  let mut index : Std.HashMap Name String := ({} : Std.HashMap Name String).insert target "n1"
  let mut edges : Array (Name × Name) := #[]
  let mut queue : Array Name := #[target]
  let mut dropped : Array Dropped := #[]
  let mut dropIdx : Std.HashMap Name Nat := {}
  let mut auxAll : Array Name := #[]
  let mut i := 0
  while h : i < queue.size do
    let cur := queue[i]
    i := i + 1
    let some ci := env.find? cur | continue
    let (used, aux) := usedConsts env ci
    let origins := originsOf env ci
    for a in aux do
      if !auxAll.contains a then auxAll := auxAll.push a
    for c in used do
      if c == cur then continue
      if let some reason := dropReason env c then
        let os := origins.getD c #[]
        match dropIdx.get? c with
        | some k =>
          let d := dropped[k]!
          let merged := os.foldl (fun acc o => if acc.contains o then acc else acc.push o) d.origins
          dropped := dropped.set! k { d with origins := merged }
        | none =>
          dropIdx := dropIdx.insert c dropped.size
          dropped := dropped.push { name := c, reason, origins := os, firstUser := cur }
        continue
      let some cci := env.find? c | continue
      if !index.contains c then
        let nid := s!"n{nodes.size + 1}"
        let isLocal := inScope env scope c
        let node : Node :=
          match cci, isLocal with
          | .thmInfo _, true => { id := nid, name := c, role := "assertion", subtype := none }
          | _, _ => { id := nid, name := c, role := "premise", subtype := some (premiseSubtype cci) }
        nodes := nodes.push node
        index := index.insert c nid
        if node.role == "assertion" then queue := queue.push c
      if !edges.contains (c, cur) then edges := edges.push (c, cur)
  return .ok (nodes, edges, dropped, auxAll)

/-- The dropped-name manifest, as JSON. -/
def manifestJson (target : Name) (dropped : Array Dropped) (aux : Array Name) : Json :=
  let ds := dropped.qsort (fun a b => a.name.toString < b.name.toString)
  let as := aux.qsort (fun a b => a.toString < b.toString)
  Json.mkObj [
    ("exporter", "atap_export 0.1.1"), ("target", target.toString),
    ("dropped_count", ds.size),
    ("dropped", Json.arr (ds.map fun d => Json.mkObj [
      ("name", d.name.toString), ("reason", d.reason),
      ("origins", Json.arr ((d.origins.qsort (· < ·)).map Json.str)),
      ("first_used_by", d.firstUser.toString)])),
    ("auxiliary_seen_through_count", as.size),
    ("auxiliary_seen_through", Json.arr (as.map fun n => Json.str n.toString))]

def safeId (s : String) : String :=
  String.map (fun ch => if ch.isAlphanum || ch == '.' || ch == '_' || ch == '-' then ch else '_') s

/-- Build the bundle JSON. -/
def bundle (env : Environment) (scope : List String) (target : Name)
    (argumentId citation edition date : String) (blind : Bool) (blindNote : String) :
    IO (Json × Json) := do
  match walk env scope target with
  | .error e => throw <| IO.userError e
  | .ok (nodes, edges, droppedArr, aux) =>
    let dropped := droppedArr.size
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
      ("blind", Json.bool blind),
      ("encoder", Json.mkObj [("model_family", "lean"),
        ("model", s!"Lean {Lean.versionString}, declaration dependency graph"),
        ("prompt_version", "atap_export 0.1.1"), ("date", date)]),
      ("status", "encoded"),
      ("pi_informed_review", Json.null),
      ("blinded_independent_review", Json.null),
      ("graph", Json.mkObj [("nodes", Json.arr jnodes), ("edges", Json.arr jedges),
        ("capsules", Json.arr #[]), ("assumptions", Json.arr #[])]),
      ("notes", s!"Exported from Lean by atap_export 0.1.1, a separately specified formal encoding, not the prose encoder packet. Scope cut: modules {scopeStr}. Target {target}. {nodes.size} nodes, {jedges.size} edges; {dropped} distinct infrastructure constants dropped, each listed with its reason in the dropped-name manifest (see AtapExport/Export.lean, infraRoots). Edges come from the constants used in each declaration's type and proof term, so a premise means the constant occurs there, not that the proof unfolds it; tactic structure inside a proof is not seen, and there are no case or assumption nodes. Node statements are the declarations' Lean signatures. blind ({blind}) was set by the operator: {blindNote}")]
    let b := Json.mkObj [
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
    return (b, manifestJson target droppedArr aux)

end AtapExport
