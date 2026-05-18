arXiv:1109.5398v3 \[math.CO\] 7 Feb 2013

4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
arXiv:1109.5398v3 \[math.CO\] 7 Feb 2013
22
23
24
25
26
27
28
29
30
31
32
33

1 Discussiones Mathematicae
2 Graph Theory xx (xxxx) 1–7

ON THE ERDOS-GY ˝ ARF ´ AS CONJECTURE IN CLAW-FREE ´
GRAPHS

Pouria Salehi Nowbandegani

Department of Mathematics,
Shiraz University,
Shiraz 71454, Iran

e-mail: [pouria.salehi@gmail.com](mailto:pouria.salehi@gmail.com)

Hossein Esfandiari

Department of Computer Science,
University of Maryland College Park,
College Park, MD 20742,
e-mail: [hossein@cs.umd.edu](mailto:hossein@cs.umd.edu)

Mohammad Hassan Shirdareh Haghighi

and

e-mail: [shirdareh@susc.ac.ir](mailto:shirdareh@susc.ac.ir)

The Erd˝os-Gy´arf´as conjecture states that every graph with minimum
degree at least three has a cycle whose length is a power of 2. Since this
conjecture has proven to be far from reach, Hobbs asked if the Erd˝os-Gy´arf´as
conjecture holds in claw-free graphs. In this paper, we obtain some results
on this question, in particular for cubic claw-free graphs.
Keywords: Erd˝os-Gy´arf´as Conjecture, Claw-Free Graphs, Cycles.

Abstract

Department of Combinatorics and Optimization,
University of Waterloo,
Waterloo, Ontario, Canada N2L 3G1
e-mail: [kbibak@uwaterloo.ca](mailto:kbibak@uwaterloo.ca)

Khodakhast Bibak
arXiv:1109.5398v3 \[math.CO\] 7 Feb 2013

Keywords: Erd˝os-Gy´arf´as Conjecture, Claw-Free Graphs, Cycles.
2010 Mathematics Subject Classification: C5038, C5038.

* * *

2 P. Salehi, H. Esfandiari, M. H. Shirdareh and Kh. Bibak

34 1. Introduction

35 All graphs in this paper are assumed to be simple, that is, without any loops and 36 multiple edges. Let us first recall here briefly some notation and terminology we 37 will need in this paper. We denote by δ = δ(G) the minimum degree of the the 38 vertices in the graph G = (V, E). A uv-path is a path having the vertices u and 39 v as its ends. The length of a path P (or a cycle C) is denoted by l(P) (resp. 40 l(C)). Also, we denote the distance between the vertices u and v by d(u, v), that 41 is the length of a shortest uv-path. A graph that does not contain a particular 42 graph H as an induced subgraph is called H-free. The complete bipartite graph 43 K1,3is referred to as a claw; so a graph is called claw-free if it does not have K1,3 44 as an induced subgraph. A triangle is a cycle of length three. A chord of a cycle 45 C is an edge between two vertices of C which are not adjacent in C. By a hole 46 we mean a chordless cycle of length at least four. A hole of length n is called an 47 n-hole. 48 Several questions on cycles in graphs have been posed by Erd˝os and his 49 colleagues (see, e.g., \[1\]). In particular, in 1995 Erd˝os and Gy´arf´as \[4\] asked: 50 If G is a graph with minimum degree at least three, does G have a cycle whose 51 length is a power of 2? 52 This is known as the Erd˝os-Gy´arf´as conjecture. In fact, Erd˝os and Gy´arf´as 53 \[4\] said that “we are convinced now that this is false and no doubt there are 54 graphs for every r every vertex of which has degree ≥ r and which contain no 55 cycle of length 2 k , but we never found a counterexample even for r = 3”. 56 There seems to be very little published on the Erd˝os-Gy´arf´as conjecture. 57 Markstr¨om \[5\] (via computer searches) asserted that any cubic counterexample 58 must have at least 30 vertices. Salehi Nowbandegani and Esfandiari \[6\] prove 59 that any bipartite counterexample must have at least 32 vertices. 60 More generally, Erd˝os asked does there exist an integer sequence a1, a2, a3, · · · 61 with zero density, and a constant c such that every graph with average degree 62 at least c contains a cycle of length aifor some i. This question is answered 63 affirmatively by Verstra¨ete \[8\]. 64 Hobbs asked if the Erd˝os-Gy´arf´as conjecture holds in claw-free graphs \[3\]. 65 Shauger \[7\] proved the conjecture for K1,m-free graphs having minimum degree 66 at least m + 1 or maximum degree at least 2m − 1. Also, Daniel and Shauger 67 \[3\] proved it for planar claw-free graphs. In this paper, we investigate claw-free 68 graphs with δ ≥4 and cubic claw-free graphs.

69 2. Two-power Cycle Lengths in Claw-free Graphs

Our first theorem concerns claw-free graphs with δ ≥ 3.

* * *

71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106

\\delta\\geq3

71 Theorem 1. Suppose that G is a claw-free graph with δ ≥ 3. Then G has a cycle
k k
72 whose length is 2, or 3 · 2, for some positive integer k.

2^{k}

3\\cdot2^{k}

To prove Theorem 1 we need the following lemma.

C\_{4}

\\delta\\geq3

74 Lemma 2. Let G be a graph with δ ≥ 3. If G does not have C4 as a subgraph,
75 then for some n ≥ 5, it has an n-hole.

n\\geq5

n\_{1}\\geq5

\\delta\\geq2

n>5

76 Proof. It is known that every graph with δ ≥ 2 contains a cycle of length at
77 least δ + 1 (see, e.g., \[2, Exercise 2.1.5\]). Thus G has a cycle D1 of length n1 ≥ 5.
78 If n = 5, D1 must clearly be chordless. If n > 5, and D1 has no chord, we are
79 finished, so suppose D1 has a chord. The chord separates D1 into two shorter
80 cycles, non of which have length 4, by assumption. Thus at least one of these
81 two cycles, say D2, must have length 5≤ n2 < n1. Since G is finite, we must by
82 repeating this argument eventually find a chordless cycle Dkof length nk≥5.

D\_{1}

D\_{1}

{\\mathrm{I ~~I~~}}n=5,,D\_{1}

D\_{1}

5{\\leq}n\_{2}<n\_{1}

D\_{2}

D\_{k}

83 Definition. We call an edge of a graph triangulated if it is contained in a triangle.
84 Also if such a triangle is unique, we call the edge uniquely triangulated.

Now we are ready to prove Theorem 1.

86 Proof of Theorem 1. If G has a cycle of length four, the theorem holds, with
87 k =2. We may therefore assume that G does not contain any C4. Thus, by
88 Lemma 2, for some n ≥ 5, G has an n-hole. Let C : a1a2. . . asa1, s ≥ 5, be a
89 smallest hole in G. Since δ ≥ 3 and C is a hole, each vertex of C has a neighbour
90 in G − V (C). For i, (1 ≤ i ≤ s), suppose that aibi∈ E(G), where ai∈ C and
91 bi∈ V (G) \ V (C). Then either ai−1bi∈ E(G), or ai+1bi∈ E(G), because G is
92 claw-free. Now we show that bi6= bjif \|j − i\| ≥ 2. To get a contradiction, fix i
93 and let ajbe the first vertex of C after aisuch that bi= bj= b, \|j − i\| ≥ 2. If
94 j − i = 2, then we get the C4 : aiai+1ai+2bai, which is absurd. If \|j − i\| > 2, then
95 we get the hole ai+1. . . ajbai+1which is certainly smaller than C (note that we
96 don’t reject the case that this hole may be a C4).
Therefore, it follows that every other edge of C is uniquely triangulated;

G

k,2

n\\geq5

\ :;a\_{1}a\_{2}\\ldots a\_{s}a\_{1},,s\\geq5

\\delta\\geq3

a\_{i}\\in C

a\_{i}b\_{i}\\in E(G)

G-V({\\mathcal{C}})

i,,(1\\leq i\\leq s).

G

a\_{i-1}b\_{i}\\in E(G)

i

b\_{i}\\in V(G)\\setminus^{'}V(C)

\\left\|j-i\\right\|\\geq2

a\_{i}

2^{k}

1,\\ldots,\\frac{3}{2}s

C\_{4}

Therefore, it follows that every other edge of C is uniquely triangulated;
we mark them. Moreover, the third vertices of the corresponding triangles are
disjoint. Note also that s is even. Consequently, we find cycles of lengths s, s +
3
1, . . . , s by traversing C such that as we reach a marked edge, we pass it directly
2
or through the third vertex of its corresponding triangle. Since either there exists
k k−1 3
a 2 or a 3 · 2 between s and s, the proof is complete.
2

a\_{i+1}\\dots a\_{j}b a\_{i+1}

* * *

4 P. Salehi, H. Esfandiari, M. H. Shirdareh and Kh. Bibak

107 Proposition 3. In a 4-regular claw-free graph which does not contain C4, every 108 edge is uniquely triangulated.

109 Lemma 4. Let G be a 4-regular claw-free graph which does not contain C4 and v 110 be a vertex of G. Let C be a smallest n-hole in G containing v, n ≥ 5. Then for 111 every edge xy of C, the third vertex z = z(xy) of the corresponding triangle of xy 112 is out of C. Furthermore, if uw 6= xy are two edges of C, then z(uw) 6= z(xy).

113 Proof. First note that since C is a hole, for every edge xy in C, z = z(xy) ∈/ C. 114 Let uw and wx be two consecutive edges in C. If z = z(uw) = z(wx), then we get 115 the C4 : uwxzu. Hence z(uw) 6= z(wx). Suppose that uw and xy are two non- 116 consecutive edges in C and suppose C traverses the vertices in order u, w, x, y, 117 and then v. Let Q be the yvu segment of C. Now if z = z(uw) = z(xy), then 118 the cycle uQyzu is a smaller hole containing v; unless u and y are adjacent in C 119 (and hence v is one of them). But in this case, we see that uzxyu is a C4 in G. 120 This contradiction shows that z(uw) = z(xy) for uw 6= xy is impossible.

121 Theorem 5. Let G be a claw-free graph with δ ≥ 4, which does not contain C4. 122 Then every non-cut vertex of G lies on a cycle whose length is a power of 2.

123 Proof. Since δ ≥ 4 and G is claw-free, if G has a vertex with degree at least 124 5, then this vertex lies on a C4; so we can assume that G is 4-regular. Suppose 125 that v is a non-cut vertex of G and let w, x, y, and u be its neighbours. Hence, 126 G − v is connected. In view of G is claw-free, we can assume that wu, xy ∈ E(G). 127 Let P1, P2, P3, and P4 be the shortest wy-path, wx-path, xu-path, and yu-path 128 in G − v, respectively. Also, without loss of generality assume that l(P1) = 129 min{l(P1), l(P2), l(P3), l(P4)}. The path P1 together with the edges vw and vy 130 make a cycle C. Clearly, l(P1) > 1, otherwise ywuvy will be a C4. Therefore, 131 l(C) = s ≥ 5. Since P1 was the shortest path among P1, P2, P3, and P4, we see 132 that neither x nor u are in P1 and, in fact, C is the shortest non-triangle hole 133 containing the vertex v; for if v lies on another non-triangle shorter hole, then two 134 of its neighbours would have distance less than l(P1) in G − v. By Lemma 4, each 135 edge of C is uniquely triangulated such that the third vertex of its corresponding 136 triangle is not on C and this correspondence is one to one. Since l(C) = s, then 137 G contains cycles of lengths s, s + 1, . . . , 2s. For, as in the proof of theorem 1, 138 when we traverse the vertices of C, we can either pass the two ends of every edge 139 directly or through the third vertex of its corresponding triangle. 140 This implies that G has a cycle containing v whose length is 2 k , for some k ≥ 3.

* * *

On the Erdos-Gy ˝ arf ´ as Conjecture in Claw-free Graphs ´ 5

143 3. The Erdos-Gy ˝ arf ´ as Conjecture in Cubic Claw-free Graphs ´

144 In this section, we investigate the Erd˝os-Gy´arf´as conjecture in cubic claw-free 145 graphs. Indeed, we discuss on the cubic claw-free graphs for which the Erd˝os- 146 Gy´arf´as conjecture possibly does not hold. 147 Suppose that G is a cubic claw-free graph that does not contain C4. Let v be 148 an arbitrary vertex of G, and let its neighbours be x, y, and z. Since G is claw-free, 149 so we can assume that xy ∈ E(G). Thus, xz, yz ∈/ E(G); otherwise a C4 appears. 150 Let x1 and y1 be respectively the other neighbours of x and y. Easily we see that 151 x1 6= y1. Therefore, for every vertex there exists a unique triangle containing 152 it, such that the other neighbours of its vertices are distinct. Hence G consists 153 of some vertex-disjoint triangles which are connected by a perfect matching of 154 G. Furthermore, if two vertices from two triangles are matched, then there is 155 no more link between these two triangles, again because we have no C4 in G. 156 This means if we look locally at the graph, we see a triangle together with three 157 appended edges, such that these edges connect to three disjoint triangles. Now 158 define ˆ(G) to be the graph whose vertices are triangles of G and two vertices 159 are adjacent in Gˆ whenever their corresponding triangles in G are linked by an 160 edge. The graph Gˆ is then a simple cubic graph. We can imagine Gˆ as a graph 161 obtained from G by shrinking each triangle to a vertex. 162 Conversely, we can start from a simple cubic graph Gˆ and replacing each 163 vertex v with a triangle T; linking the three vertices of T to the three triangles 164 corresponding to the three neighbours of v. This procedure results in a cubic 165 claw-free graph G without C4. To sum up, we have the following proposition.

166 Proposition 6. The mapping G ↔ Gˆ is a one to one correspondence between 167 simple cubic graphs and simple cubic claw-free graphs without C4.

168 Corollary 7. If Gˆ contains a cycle of length k, then this cycle provides cycles of 169 lengths 2k, 2k + 1, . . . , 3k in G.

170 Proof. Consider a cycle Cˆ of length k in Gˆ. The subgraph S of G corresponding 171 to Cˆ consists of a cycle of length 2k such that every other edge of it is triangulated. 172 Hence we can find cycles of lengths 2k, 2k + 1, . . . , 3k in S.

173 Based on proposition 6 and Corollary 7, we think the following conjecture is 174 true.

175 Conjecture 8. Every cubic graph contains a cycle of length l such that 2l ≤ 176 2 k < 3l, for some positive integer k.

If this conjecture holds, it will lead to a proof of the Erd˝os-Gy´arf´as conjecture in cubic claw-free graphs. Also note that this conjecture can be easily deduced

* * *

6 P. Salehi, H. Esfandiari, M. H. Shirdareh and Kh. Bibak

179 from the Erd˝os-Gy´arf´as conjecture. But for simplicity, we restrict ourselves to 180 cubic graphs, and the length of the desired cycle has a very wide range. 181 At the end, we investigate minimal cubic claw-free graphs which possibly 182 have no cycle with length a power of 2.

183 Theorem 9. Any counterexample to the Erd˝os-Gy´arf´as conjecture in cubic claw- 184 free graphs must have at least 114 vertices.

Proof. Let G be a claw-free cubic graph of order 3n. Then Gˆ (defined in propo- sition 6) is a cubic graph of order n. By corollary 7, if Gˆ contains a cycle of length l, where l ∈ {2, 3, 4, 6, 7, 8}, then the Erd˝os-Gy´arf´as conjecture holds for

G. So let us assume that Gˆ does not contain such cycles. Let v0 be a vertex of G ˆ. We consider {v0} as level 0, and define level i, i ≥ 1, as the set
Li= {v ∈ V (Gˆ) : d(v, v0) = i}.

185 Clearly, L1 is an independent set. It is easy to see that the subgraph induced by 186 L2 has at most one edge. One can check that if the subgraph induced by L2 has 187 no edge, then the subgraph induced by L3 has at most three edges, and if the 188 subgraph induced by L2 has one edge, then the subgraph induced by L3 has at 189 most one edge. No two elements of L3 have common neighbours in L4, because 190 otherwise, Gˆ contains the cycles of lengths 2, 4, 6, or 8. An easy calculation 191 shows that Gˆ has at least 38 vertices. Consequently, any counterexample for the 192 Erd˝os-Gy´arf´as conjecture must have at least 3 × 38 = 114 vertices.

193 Acknowledgments

194 The authors would like to thank anonymous referees for helpful mathematical 195 and grammatical comments.

196 References

197 \[1\] J. A. Bondy, Extremal problems of Paul Erd˝os on circuits in graphs, In Paul 198 Erd˝os and his Mathematics, II, Bolyai Soc. Math. Stud., 11, Jnos Bolyai 199 Math. Soc., Budapest (2002), 135–156.

200 \[2\] J. A. Bondy and U.S.R. Murty, Graph Theory, Springer-Verlag, New York 201 (2008).

202 \[3\] D. Daniel and S. E. Shauger, A result on the Erd˝os-Gy´arf´as conjecture in 203 planar graphs, Congr. Numer. 153 (2001), 129–140.

\[4\] P. Erd˝os, Some old and new problems in various branches of combinatorics, Discrete Math., 165/166 (1997), 227–231.

* * *

On the Erdos-Gy ˝ arf ´ as Conjecture in Claw-free Graphs ´ 7

206 \[5\] K. Markstr¨om, Extremal graphs for some problems on cycles in graphs, 207 Congr. Numer., 171 (2004), 179-192.

208 \[6\] P. Salehi Nowbandegani and H. Esfandiari, An experimental result on the 209 Erd˝os-Gy´arf´as conjecture in bipartire graphs. 14th Workshop on graph the- 210 ory (CID), September 18-23, 2011, Szklarska Poreba, Poland.

211 \[7\] S. E. Shauger, Results on the Erd˝os-Gy´arf´as conjecture in K1,m-free graphs, 212 Congr. Numer. 134 (1998), 61–65.

213 \[8\] J. Verstra¨ete, Unavoidable cycle lengths in graphs, J. Graph Theory, 49(2) 214 (2005), 151–167.

* * *

215