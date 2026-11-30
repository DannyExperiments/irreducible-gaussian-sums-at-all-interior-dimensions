import Std
namespace FourthMoment
/-- With no singly occupied vertex, the occupied labels in the four
d-edges are bounded by 2d, with equality only without a fourfold label. -/
theorem label_bound (d twice fourfold : Nat)
    (h : 2*twice + 4*fourfold = 4*d) :
    twice+fourfold ≤ 2*d ∧ (twice+fourfold = 2*d ↔ fourfold=0) := by omega
#print axioms label_bound
end FourthMoment
