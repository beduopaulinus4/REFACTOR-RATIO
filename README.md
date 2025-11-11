The function fib_ratio(n, all_ratios=False) calculates the ratio 
𝐹
(
𝑛
)
/
𝐹
(
𝑛
−
1
)
F(n)/F(n−1) from the Fibonacci sequence.

If all_ratios=False, it returns only the latest ratio 
𝐹
(
𝑛
)
/
𝐹
(
𝑛
−
1
)
F(n)/F(n−1).

If all_ratios=True, it returns a list of ratios from 
𝐹
(
2
)
/
𝐹
(
1
)
F(2)/F(1) up to 
𝐹
(
𝑛
)
/
𝐹
(
𝑛
−
1
)
F(n)/F(n−1).

It builds Fibonacci numbers iteratively and computes each ratio along the way.
