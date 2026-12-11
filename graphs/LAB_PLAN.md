# Laboratory work plan

Each arrow requires the named input in [the packet register](lab-plan.json). The coordinator verifies the artifact before assigning work. Later owners are assigned when their inputs pass review. Three worker slots share the session with the coordinator.

```mermaid
flowchart TD
  open["R00 · open"]
  physics["R00 · physics"]
  open --> physics
  dependencies["R00 · dependencies"]
  open --> dependencies
  review_audits["R00 · review-audits"]
  physics --> review_audits
  dependencies --> review_audits
  workflow["R00 · workflow"]
  review_audits --> workflow
  accept_workflow["R00 · accept-workflow"]
  workflow --> accept_workflow
  freeze["R01 · freeze"]
  accept_workflow --> freeze
  analytic["R01 · analytic"]
  freeze --> analytic
  nonlinear["R01 · nonlinear"]
  freeze --> nonlinear
  pilot["R01 · pilot"]
  analytic --> pilot
  nonlinear --> pilot
  source_scout["R02 · source-scout"]
  pilot --> source_scout
  split_covariance_scenario["R02 · split-covariance-scenario"]
  source_scout --> split_covariance_scenario
  data_access_scout["R02 · data-access-scout"]
  source_scout --> data_access_scout
  split_covariance_scenario --> data_access_scout
  physical_input_audit["R02 · physical source audit"]
  source_scout --> physical_input_audit
  split_covariance_scenario --> physical_input_audit
  data_access_scout --> physical_input_audit
  physical_input_audit --> R02
  physical_input_audit --> R03
  R02["R02 · R02"]
  pilot --> R02
  R03["R03 · R03"]
  pilot --> R03
  R04["R04 · R04"]
  R03 --> R04
  R05["R05 · R05"]
  R03 --> R05
  R06["R06 · R06"]
  R02 --> R06
  R04 --> R06
  R05 --> R06
  R07["R07 · R07"]
  R06 --> R07
  R08["R08 · R08"]
  R06 --> R08
  R09["R09 · R09"]
  R07 --> R09
  R08 --> R09
  R10["R10 · R10"]
  R09 --> R10
  R11["R11 · R11"]
  R10 --> R11
```

Every third iteration reviews earlier claims and negative results. The fixed denominator is 12 stages. Record stage acceptance separately from the availability of each outgoing artifact.

[D6 genealogy](README.md) tracks model ancestry independently. A root has depth zero. Each mutation has one plus the greatest parent depth, capped at six. Reviews, audits and software repairs consume no mutation depth.
