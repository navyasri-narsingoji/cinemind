# HashMap Benchmark

The benchmark performs 10,000 random lookups for each data size.

| Size | HashMap lookup | dict lookup |
|---:|---:|---:|

  
1,000 items:
  HashMap: 0.000762 s
  dict:    0.000147 s
10,000 items:
  HashMap: 0.000729 s
  dict:    0.000173 s
100,000 items:
  HashMap: 0.001495 s
  dict:    0.000467 s



## Observation

As the number of stored items increases from 1,000 to 100,000,
the average lookup time increases only slightly rather than
increasing proportionally with the number of items.

This demonstrates the expected average O(1) lookup behavior
of the HashMap. Python's built-in dict is faster because it is
highly optimized, but both maintain approximately constant-time
average lookup as the table grows.