method ArrayMax(a: array<int>) returns (m: int)
  requires a.Length > 0
  ensures forall j :: 0 <= j < a.Length ==> a[j] <= m
  ensures exists j :: 0 <= j < a.Length && a[j] == m
