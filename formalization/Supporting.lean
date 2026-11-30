import Std

namespace UniformDeletion

/-- Every hit of a list yields a split at a first hit, with all earlier entries excluded. -/
theorem firstHit {α : Type} (hit : α → Prop) [DecidablePred hit]
    (xs : List α) (someHit : ∃ x ∈ xs, hit x) :
    ∃ earlier x later, xs = earlier ++ x :: later ∧
      (∀ y ∈ earlier, ¬ hit y) ∧ hit x := by
  induction xs with
  | nil =>
    simp at someHit
  | cons a tail ih =>
    by_cases ha : hit a
    · exact ⟨[], a, tail, rfl, by simp, ha⟩
    · have tailHit : ∃ x ∈ tail, hit x := by
        obtain ⟨x, hx, hhit⟩ := someHit
        rcases List.mem_cons.mp hx with hsame | htail
        · subst x
          exact False.elim (ha hhit)
        · exact ⟨x, htail, hhit⟩
      obtain ⟨earlier, x, later, splitTail, excluded, hhit⟩ := ih tailHit
      refine ⟨a :: earlier, x, later, ?_, ?_, hhit⟩
      · simp [splitTail]
      · intro y hy
        rcases List.mem_cons.mp hy with hsame | hprevious
        · subst y
          exact ha
        · exact excluded y hprevious

/-- At most one index can meet the first-hit conditions. -/
theorem firstHitIndexUnique (hit : Nat → Prop) {i j : Nat}
    (hi : hit i) (hj : hit j)
    (earlierI : ∀ t < i, ¬ hit t) (earlierJ : ∀ t < j, ¬ hit t) : i = j := by
  rcases Nat.lt_trichotomy i j with h | h | h
  · exact False.elim (earlierJ i h hi)
  · exact h
  · exact False.elim (earlierI j h hj)

#print axioms firstHit
#print axioms firstHitIndexUnique
end UniformDeletion
