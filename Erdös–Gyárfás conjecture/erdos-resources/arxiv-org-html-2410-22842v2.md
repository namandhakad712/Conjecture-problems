[License: CC BY 4.0](https://info.arxiv.org/help/license/index.html#licenses-available)

arXiv:2410.22842v2 \[math.CO\] 11 Feb 2025

11institutetext: Department of Computer Science and Engineering, Indian Institute of Technology Dharwad, Dharwad, India

11email: {cs20bt058.alum24, sandeeprb, cs20bt048.alum24}@iitdh.ac.in

22institutetext: Arista Networks, Bengaluru, India

# Erdős-Gyárfás conjecture on graphs without long induced paths††thanks: A major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.

Report issue for preceding element

Anand Shripad Hegde
1122R. B. Sandeep
11P. Shashank
1122

Report issue for preceding element

###### Abstract

Report issue for preceding element

Erdős and Gyárfás conjectured in 1994 that every graph with minimum degree at least 3333 has a cycle of length a power of 2222. In 2022, Gao and Shan (Graphs and Combinatorics) proved that the conjecture is true for P8subscript𝑃8P\_{8}italic\_P start\_POSTSUBSCRIPT 8 end\_POSTSUBSCRIPT-free graphs, i.e., graphs without any induced copies of a path on 8888 vertices. In 2024, Hu and Shen (Discrete Mathematics)
improved this result by proving that the conjecture is true for P10subscript𝑃10P\_{10}italic\_P start\_POSTSUBSCRIPT 10 end\_POSTSUBSCRIPT-free graphs. With the aid of a computer search, we improve this further by proving that the conjecture is true for P13subscript𝑃13P\_{13}italic\_P start\_POSTSUBSCRIPT 13 end\_POSTSUBSCRIPT-free graphs.

Report issue for preceding element

###### Keywords:

Report issue for preceding elementErdős-Gyárfás conjecture Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free graphs Computer-aided proof.

In 1994, Erdős and Gyárfás \[ [3](https://arxiv.org/html/2410.22842v2#bib.bib3 "")\]111In a paper published in 1997 \[ [3](https://arxiv.org/html/2410.22842v2#bib.bib3 "")\], Erdős wrote: “About three years ago, Gyárfás and I thought at first that if G𝐺Gitalic\_G is any graph every vertex of which has degree ≥3absent3\\geq 3≥ 3 then our G𝐺Gitalic\_G has a cycle of length 2ksuperscript2𝑘2^{k}2 start\_POSTSUPERSCRIPT italic\_k end\_POSTSUPERSCRIPT for some k𝑘kitalic\_k. We are convinced now that this is false and no doubt there are graphs for every r𝑟ritalic\_r every vertex of which has degree ≥rabsent𝑟\\geq r≥ italic\_r and which contains no cycle of length 2ksuperscript2𝑘2^{k}2 start\_POSTSUPERSCRIPT italic\_k end\_POSTSUPERSCRIPT, but we never found a counterexample even for r=3𝑟3r=3italic\_r = 3.”
conjectured that every graph with minimum degree at least 3333 has a cycle of length a power of 2222. The conjecture has been verified for the following classes of graphs - 3333-connected cubic planar graphs \[ [6](https://arxiv.org/html/2410.22842v2#bib.bib6 "")\], claw-free planar graphs \[ [2](https://arxiv.org/html/2410.22842v2#bib.bib2 "")\], K1,msubscript𝐾1𝑚K\_{1,m}italic\_K start\_POSTSUBSCRIPT 1 , italic\_m end\_POSTSUBSCRIPT-free graphs with some additional degree constraints \[ [12](https://arxiv.org/html/2410.22842v2#bib.bib12 "")\], and some families of Cayley graphs \[ [5](https://arxiv.org/html/2410.22842v2#bib.bib5 "")\].
Liu and Montgomery \[ [9](https://arxiv.org/html/2410.22842v2#bib.bib9 "")\] proved that there exists a large constant such that every graph with average degree at least the constant has a cycle with length a power of 2.
This disproved Erdős’ later conviction that the conjecture is false for every minimum degree at least 3 \[ [3](https://arxiv.org/html/2410.22842v2#bib.bib3 "")\].
Extensive computer searches have been done to show that a counterexample has at least 17171717 vertices, a cubic counterexample has at least 30303030 vertices \[ [10](https://arxiv.org/html/2410.22842v2#bib.bib10 "")\], and a bipartite counterexample has at least 30303030 vertices \[ [11](https://arxiv.org/html/2410.22842v2#bib.bib11 "")\].

Report issue for preceding element

In 2022, Gao and Shan \[ [4](https://arxiv.org/html/2410.22842v2#bib.bib4 "")\] proved that the conjecture is true for P8subscript𝑃8P\_{8}italic\_P start\_POSTSUBSCRIPT 8 end\_POSTSUBSCRIPT-free graphs, i.e., graphs without any induced copies of a path on 8888 vertices. Very recently, Hu and Shen \[ [8](https://arxiv.org/html/2410.22842v2#bib.bib8 "")\] proved that the conjecture is true for P10subscript𝑃10P\_{10}italic\_P start\_POSTSUBSCRIPT 10 end\_POSTSUBSCRIPT-free graphs. Inspired by a case analysis in \[ [4](https://arxiv.org/html/2410.22842v2#bib.bib4 "")\], we prove with the aid of a computer search that the conjecture is true for P13subscript𝑃13P\_{13}italic\_P start\_POSTSUBSCRIPT 13 end\_POSTSUBSCRIPT-free graphs.
We prove a stronger statement for P12subscript𝑃12P\_{12}italic\_P start\_POSTSUBSCRIPT 12 end\_POSTSUBSCRIPT-free graphs that every P12subscript𝑃12P\_{12}italic\_P start\_POSTSUBSCRIPT 12 end\_POSTSUBSCRIPT-free graphs with minimum degree at least 3 has a 4-cycle or an 8-cycle. This improves upon the similar result obtained for P10subscript𝑃10P\_{10}italic\_P start\_POSTSUBSCRIPT 10 end\_POSTSUBSCRIPT-free graphs \[ [8](https://arxiv.org/html/2410.22842v2#bib.bib8 "")\].

Report issue for preceding element

The key backtracking algorithm that we implemented is shown in Figure [1](https://arxiv.org/html/2410.22842v2#S0.F1 "Figure 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692."). The implementation is available at  \[ [7](https://arxiv.org/html/2410.22842v2#bib.bib7 "")\]. The algorithm explore takes two inputs: a graph G𝐺Gitalic\_G and an integer k≥3𝑘3k\\geq 3italic\_k ≥ 3. The vertices of G𝐺Gitalic\_G are assumed to be v0,v1,…,vn−1subscript𝑣0subscript𝑣1…subscript𝑣𝑛1v\_{0},v\_{1},\\ldots,v\_{n-1}italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT. It outputs False,
if G𝐺Gitalic\_G can be extended to a Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free counterexample, i.e., if there exists a Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free counterexample G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT to Erdős-Gyárfás conjecture with a vertex labeling v0,v1,…,vn∗−1subscript𝑣0subscript𝑣1…subscript𝑣superscript𝑛1v\_{0},v\_{1},\\ldots,v\_{n^{\*}-1}italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT - 1 end\_POSTSUBSCRIPT (where n∗≥nsuperscript𝑛𝑛n^{\*}\\geq nitalic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT ≥ italic\_n) such that {vi,vj}subscript𝑣𝑖subscript𝑣𝑗\\{v\_{i},v\_{j}\\}{ italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT italic\_j end\_POSTSUBSCRIPT }, for 0≤i<j≤n−20𝑖𝑗𝑛20\\leq i<j\\leq n-20 ≤ italic\_i < italic\_j ≤ italic\_n - 2, is an edge in G𝐺Gitalic\_G if and only if it is an edge in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT, and the set of neighbors of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT in G𝐺Gitalic\_G is a subset of
its neighbors in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT. The algorithm returns True otherwise. We say that a subset S𝑆Sitalic\_S of {v0,v1,…,vn−2}subscript𝑣0subscript𝑣1…subscript𝑣𝑛2\\{v\_{0},v\_{1},\\ldots,v\_{n-2}\\}{ italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n - 2 end\_POSTSUBSCRIPT } is a set of potential safe neighbors of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT if {vi,vn−1}subscript𝑣𝑖subscript𝑣𝑛1\\{v\_{i},v\_{n-1}\\}{ italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT } is not an edge (for vi∈Ssubscript𝑣𝑖𝑆v\_{i}\\in Sitalic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT ∈ italic\_S) in G𝐺Gitalic\_G and making all vertices in S𝑆Sitalic\_S neighbors of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT
does not create any forbidden cycles (a cycle is forbidden if it is of length a power of 2222). For each such set S𝑆Sitalic\_S of safe potential neighbors of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT, we add the corresponding edges, and then check whether the new graph is a counterexample or not. If a Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free counterexample is found, we return False. If the updated graph G𝐺Gitalic\_G is
not a counterexample and it is Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free, then we find a vertex, anchor\_node with degree less than 3333, and make it adjacent to a new vertex vnsubscript𝑣𝑛v\_{n}italic\_v start\_POSTSUBSCRIPT italic\_n end\_POSTSUBSCRIPT. We call explore with this updated graph G𝐺Gitalic\_G and k𝑘kitalic\_k and return the result if it is False. If the recursive calls return True for each set of potential safe neighbors, then
return True at the end. We run explore with Pk,ksubscript𝑃𝑘𝑘P\_{k},kitalic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT , italic\_k for k≥3𝑘3k\\geq 3italic\_k ≥ 3.
If we obtain that the function returns True for every 3≤k≤t3𝑘𝑡3\\leq k\\leq t3 ≤ italic\_k ≤ italic\_t, then we claim that the conjecture is true for Ptsubscript𝑃𝑡P\_{t}italic\_P start\_POSTSUBSCRIPT italic\_t end\_POSTSUBSCRIPT-free graphs.

Report issue for preceding element

The function get\_largest\_low\_degree\_vertex returns the vertex with largest index having a degree less than 3333. It returns −11-1\- 1 if the minimum degree is at least 3333. By G⁢\[A\]𝐺delimited-\[\]𝐴G\[A\]italic\_G \[ italic\_A \], where A𝐴Aitalic\_A is a subset of vertices of G𝐺Gitalic\_G, we denote the graph induced by A𝐴Aitalic\_A in G𝐺Gitalic\_G. If A={u1,u2,…,up}𝐴subscript𝑢1subscript𝑢2…subscript𝑢𝑝A=\\{u\_{1},u\_{2},\\ldots,u\_{p}\\}italic\_A = { italic\_u start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , italic\_u start\_POSTSUBSCRIPT 2 end\_POSTSUBSCRIPT , … , italic\_u start\_POSTSUBSCRIPT italic\_p end\_POSTSUBSCRIPT }, then G⁢\[u1,u2,…,up\]𝐺subscript𝑢1subscript𝑢2…subscript𝑢𝑝G\[u\_{1},u\_{2},\\ldots,u\_{p}\]italic\_G \[ italic\_u start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , italic\_u start\_POSTSUBSCRIPT 2 end\_POSTSUBSCRIPT , … , italic\_u start\_POSTSUBSCRIPT italic\_p end\_POSTSUBSCRIPT \] denotes the graph G⁢\[A\]𝐺delimited-\[\]𝐴G\[A\]italic\_G \[ italic\_A \].
A graph is a minimal counterexample, if none of its proper induced subgraphs are counterexamples.

Report issue for preceding element

Figure 1: The algorithm

1:functionexplore(G,k𝐺𝑘G,kitalic\_G , italic\_k)
▷▷\\triangleright▷V⁢(G)={v0,v1,…,vn−1}𝑉𝐺subscript𝑣0subscript𝑣1…subscript𝑣𝑛1V(G)=\\{v\_{0},v\_{1},\\ldots,v\_{n-1}\\}italic\_V ( italic\_G ) = { italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT }

2:for each set S𝑆Sitalic\_S of potential safe neighbors of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPTdo

3:         Add edge {vi,vn−1}subscript𝑣𝑖subscript𝑣𝑛1\\{v\_{i},v\_{n-1}\\}{ italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT } to G𝐺Gitalic\_G, for each vi∈Ssubscript𝑣𝑖𝑆v\_{i}\\in Sitalic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT ∈ italic\_S.

4:if there is an induced Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT in G𝐺Gitalic\_Gthen

5:              continue

6:endif

7:         anchor\_node ←←\\leftarrow←get\_largest\_low\_degree\_vertex(G𝐺Gitalic\_G)

8:if anchor\_node ==absent=== = -1 then

9:              return False▷▷\\triangleright▷ G is a counterexample.

10:endif

11:         Add a node vnsubscript𝑣𝑛v\_{n}italic\_v start\_POSTSUBSCRIPT italic\_n end\_POSTSUBSCRIPT and the edge {vn,a⁢n⁢c⁢h⁢o⁢r⁢\_⁢n⁢o⁢d⁢e}subscript𝑣𝑛𝑎𝑛𝑐ℎ𝑜𝑟\_𝑛𝑜𝑑𝑒\\{v\_{n},anchor\\\_node\\}{ italic\_v start\_POSTSUBSCRIPT italic\_n end\_POSTSUBSCRIPT , italic\_a italic\_n italic\_c italic\_h italic\_o italic\_r \_ italic\_n italic\_o italic\_d italic\_e } to G𝐺Gitalic\_G

12:if not explore(G,k𝐺𝑘G,kitalic\_G , italic\_k) then

13:              return False

14:endif

15:         Remove node vnsubscript𝑣𝑛v\_{n}italic\_v start\_POSTSUBSCRIPT italic\_n end\_POSTSUBSCRIPT from G𝐺Gitalic\_G.

16:         Remove edge {vi,vn−1}subscript𝑣𝑖subscript𝑣𝑛1\\{v\_{i},v\_{n-1}\\}{ italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT } from G𝐺Gitalic\_G, for each vi∈Ssubscript𝑣𝑖𝑆v\_{i}\\in Sitalic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT ∈ italic\_S.

17:endfor

18:     return True

19:endfunction

Report issue for preceding element

###### Lemma 1

Report issue for preceding element

Let G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT be a minimal counterexample to Erdős-Gyárfás conjecture, such that G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT is Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free for an integer k≥3𝑘3k\\geq 3italic\_k ≥ 3. Let {v0,v1,…,vn∗−1}subscript𝑣0subscript𝑣1…subscript𝑣superscript𝑛1\\{v\_{0},v\_{1},\\ldots,v\_{n^{\*}-1}\\}{ italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT - 1 end\_POSTSUBSCRIPT } be the set of vertices of G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT. Let G𝐺Gitalic\_G be a graph with the vertex set {v0,v1,…,vn−1}subscript𝑣0subscript𝑣1…subscript𝑣𝑛1\\{v\_{0},v\_{1},\\ldots,v\_{n-1}\\}{ italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT }, where 3≤n≤n∗3𝑛superscript𝑛3\\leq n\\leq n^{\*}3 ≤ italic\_n ≤ italic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT, such that the following conditions are satisfied.

Report issue for preceding element

1. i.


The pair {vi,vj}subscript𝑣𝑖subscript𝑣𝑗\\{v\_{i},v\_{j}\\}{ italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT italic\_j end\_POSTSUBSCRIPT }, for 0≤i<j≤n−20𝑖𝑗𝑛20\\leq i<j\\leq n-20 ≤ italic\_i < italic\_j ≤ italic\_n - 2,
is an edge in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT if and only if it an edge in G𝐺Gitalic\_G.

Report issue for preceding element

2. ii.


If visubscript𝑣𝑖v\_{i}italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT, for 0≤i≤n−20𝑖𝑛20\\leq i\\leq n-20 ≤ italic\_i ≤ italic\_n - 2, is a neighbor of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT in G𝐺Gitalic\_G, then so is in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT.

Report issue for preceding element


Then explore(G,k𝐺𝑘G,kitalic\_G , italic\_k) returns False.

Report issue for preceding element

###### Proof

Report issue for preceding element

We prove by induction on n∗−nsuperscript𝑛𝑛n^{\*}-nitalic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT - italic\_n. For the base case, assume that n∗−n=0superscript𝑛𝑛0n^{\*}-n=0italic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT - italic\_n = 0. Let S𝑆Sitalic\_S be the set of neighbors in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT which are not neighbors of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT in G𝐺Gitalic\_G. This set S𝑆Sitalic\_S is discovered in one iteration of the for loop (line 2). Then G𝐺Gitalic\_G is updated (line 3) with the corresponding edges and the updated graph becomes isomorphic to G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT. Since G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT has no induced Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT and has minimum degree at least 3, the if condition in line 4 fails and that in line 8 succeeds and the algorithm returns False.

Report issue for preceding element

Now, assume that n∗−n>0superscript𝑛𝑛0n^{\*}-n>0italic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT - italic\_n > 0. As before, let S𝑆Sitalic\_S be the set of neighbors among {v0,v1,…,vn−2}subscript𝑣0subscript𝑣1…subscript𝑣𝑛2\\{v\_{0},v\_{1},\\ldots,v\_{n-2}\\}{ italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n - 2 end\_POSTSUBSCRIPT } of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT which are not neighbors of vn−1subscript𝑣𝑛1v\_{n-1}italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT in G𝐺Gitalic\_G. This set S𝑆Sitalic\_S is discovered in one iteration of the for loop and the graph G𝐺Gitalic\_G is updated with the corresponding edges. Therefore, {vi,vj}subscript𝑣𝑖subscript𝑣𝑗\\{v\_{i},v\_{j}\\}{ italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT italic\_j end\_POSTSUBSCRIPT }, for 0≤i<j≤n−10𝑖𝑗𝑛10\\leq i<j\\leq n-10 ≤ italic\_i < italic\_j ≤ italic\_n - 1,
is an edge in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT if and only if it an edge in G𝐺Gitalic\_G. Since G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT is Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free and G𝐺Gitalic\_G is an induced subgraph of G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT,
the if condition in line 4 fails. Since G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT is a minimal counterexample, G𝐺Gitalic\_G must have a vertex with degree less than 3. Let i𝑖iitalic\_i be the largest index such that visubscript𝑣𝑖v\_{i}italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT is a vertex of degree at most 2 in G∗⁢\[v0,v1,…,vn−1\]superscript𝐺subscript𝑣0subscript𝑣1…subscript𝑣𝑛1G^{\*}\[v\_{0},v\_{1},\\ldots,v\_{n-1}\]italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT \[ italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n - 1 end\_POSTSUBSCRIPT \]. Then visubscript𝑣𝑖v\_{i}italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT is returned as the anchor\_node in line 7. Clearly,
visubscript𝑣𝑖v\_{i}italic\_v start\_POSTSUBSCRIPT italic\_i end\_POSTSUBSCRIPT must have a neighbor vjsubscript𝑣𝑗v\_{j}italic\_v start\_POSTSUBSCRIPT italic\_j end\_POSTSUBSCRIPT in G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT such that vj∈{vn,vn+1,…,vn∗−1}subscript𝑣𝑗subscript𝑣𝑛subscript𝑣𝑛1…subscript𝑣superscript𝑛1v\_{j}\\in\\{v\_{n},v\_{n+1},\\ldots,v\_{n^{\*}-1}\\}italic\_v start\_POSTSUBSCRIPT italic\_j end\_POSTSUBSCRIPT ∈ { italic\_v start\_POSTSUBSCRIPT italic\_n end\_POSTSUBSCRIPT , italic\_v start\_POSTSUBSCRIPT italic\_n + 1 end\_POSTSUBSCRIPT , … , italic\_v start\_POSTSUBSCRIPT italic\_n start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT - 1 end\_POSTSUBSCRIPT }.
Without loss of generality, assume that j=n𝑗𝑛j=nitalic\_j = italic\_n. Now, the vertex vnsubscript𝑣𝑛v\_{n}italic\_v start\_POSTSUBSCRIPT italic\_n end\_POSTSUBSCRIPT and the edge {vn,anchor\_node}subscript𝑣𝑛anchor\_node\\{v\_{n},\\text{anchor\\\_node}\\}{ italic\_v start\_POSTSUBSCRIPT italic\_n end\_POSTSUBSCRIPT , anchor\_node } are added to G𝐺Gitalic\_G (line 11). Hence the number of vertices in G𝐺Gitalic\_G got incremented by one. Further, G𝐺Gitalic\_G trivially satisfies both the conditions in the statement of the lemma. Now the proof follows from the induction hypothesis.

Report issue for preceding element

Corollary [1](https://arxiv.org/html/2410.22842v2#Thmcorollary1 "Corollary 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.") follows from Lemma [1](https://arxiv.org/html/2410.22842v2#Thmlemma1 "Lemma 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.").

Report issue for preceding element

###### Corollary 1

Report issue for preceding element

Let G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT be a minimal counterexample to Erdős-Gyárfás conjecture and let k𝑘kitalic\_k be the smallest integer such that G∗superscript𝐺G^{\*}italic\_G start\_POSTSUPERSCRIPT ∗ end\_POSTSUPERSCRIPT is Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free but has an
induced Pk−1subscript𝑃𝑘1P\_{k-1}italic\_P start\_POSTSUBSCRIPT italic\_k - 1 end\_POSTSUBSCRIPT. Let G𝐺Gitalic\_G be the path v0⁢v1⁢…⁢vk−1subscript𝑣0subscript𝑣1…subscript𝑣𝑘1v\_{0}v\_{1}\\ldots v\_{k-1}italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT … italic\_v start\_POSTSUBSCRIPT italic\_k - 1 end\_POSTSUBSCRIPT.
Then explore(G,k𝐺𝑘G,kitalic\_G , italic\_k) returns False.

Report issue for preceding element

###### Theorem 0.1

Report issue for preceding element

Every P13subscript𝑃13P\_{13}italic\_P start\_POSTSUBSCRIPT 13 end\_POSTSUBSCRIPT-free graph with minimum degree at least 3333 has a cycle of length a power of 2222.

Report issue for preceding element

###### Proof

Report issue for preceding element

We implemented explore and ran it with G,k𝐺𝑘G,kitalic\_G , italic\_k, where
G𝐺Gitalic\_G is the path v0⁢v1⁢…⁢vk−1subscript𝑣0subscript𝑣1…subscript𝑣𝑘1v\_{0}v\_{1}\\ldots v\_{k-1}italic\_v start\_POSTSUBSCRIPT 0 end\_POSTSUBSCRIPT italic\_v start\_POSTSUBSCRIPT 1 end\_POSTSUBSCRIPT … italic\_v start\_POSTSUBSCRIPT italic\_k - 1 end\_POSTSUBSCRIPT, for k𝑘kitalic\_k from 3333 to 13131313.
In all the executions, the program returned True. Now, the statement follows from Corollary [1](https://arxiv.org/html/2410.22842v2#Thmcorollary1 "Corollary 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.") and the fact that P2subscript𝑃2P\_{2}italic\_P start\_POSTSUBSCRIPT 2 end\_POSTSUBSCRIPT-free graphs have no edges.

Report issue for preceding element

We have a different implementation of the algorithm in which only cycles of lengths 4 and 8 are forbidden (see the branch ‘4-8-cycles’ in the repository \[ [7](https://arxiv.org/html/2410.22842v2#bib.bib7 "")\]). Using this, we obtain a stronger result for P12subscript𝑃12P\_{12}italic\_P start\_POSTSUBSCRIPT 12 end\_POSTSUBSCRIPT-free graphs.

Report issue for preceding element

###### Theorem 0.2

Report issue for preceding element

Every P12subscript𝑃12P\_{12}italic\_P start\_POSTSUBSCRIPT 12 end\_POSTSUBSCRIPT-free graph with minium degree at least 3333 has a 4-cycle or an 8-cycle.

Report issue for preceding element

This improves upon the result by Hu and Shen \[ [8](https://arxiv.org/html/2410.22842v2#bib.bib8 "")\] that every P10subscript𝑃10P\_{10}italic\_P start\_POSTSUBSCRIPT 10 end\_POSTSUBSCRIPT-free graph with minimum degree at least 3 has a 4-cycle or an 8-cycle.

Report issue for preceding element

We implemented \[ [7](https://arxiv.org/html/2410.22842v2#bib.bib7 "")\] the algorithm222There are slight differences between the algorithm in Figure [1](https://arxiv.org/html/2410.22842v2#S0.F1 "Figure 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.") and the implemented algorithm. The differences are trivial and have no implications on the correctness. For example, the implemented algorithm prints a counterexample, if exists, and exits, instead of returning False. In the implemented algorithm, the arguments passed to explore are G𝐺Gitalic\_G and an anchor\_node, instead of G𝐺Gitalic\_G and k𝑘kitalic\_k. This is because, k𝑘kitalic\_k is available as part of the graph object and passing anchor\_node helps in efficient execution.
in C++. We also have a faster but memory-intensive parallel implementation using Cilk \[ [1](https://arxiv.org/html/2410.22842v2#bib.bib1 "")\] (see ‘cilk’ branch of the repository). The time taken by these implementations when ran on a server (2.62.62.62.6 GHz CPU, 72 cores) is shown in Table [1](https://arxiv.org/html/2410.22842v2#S0.T1 "Table 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692."). The parallel execution was terminated due to out of memory error when ran for k=14𝑘14k=14italic\_k = 14. A serial execution of the modified implementation used for Theorem [0.2](https://arxiv.org/html/2410.22842v2#S0.Thmtheorem2 "Theorem 0.2 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.") took 1 minute 39 seconds for k=11𝑘11k=11italic\_k = 11, and 3 hours 9 minutes for k=12𝑘12k=12italic\_k = 12. We conducted extensive tests to obtain evidences for the correctness of the implementation. The details are given in the appendix.

Report issue for preceding element

| k𝑘kitalic\_k | ≤9absent9\\leq 9≤ 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- |
| Time taken (C++) | <<<0.2s | 2s | 32s | 31m 32s | 11h 56m |
| Time taken (Cilk) | <<<0.05s | 0.1s | 1.4s | 29s | 17m 17s |

Table 1: Time taken by an implementation of Algorithm [1](https://arxiv.org/html/2410.22842v2#S0.F1 "Figure 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.") for various values of k𝑘kitalic\_k. Seconds, minutes, and hours are represented by ‘s’, ‘m’, and ‘h’ respectively.Report issue for preceding element

The technique that we used is not helpful for proving the conjecture for H𝐻Hitalic\_H-free graphs when H𝐻Hitalic\_H is not a path. Assume that H𝐻Hitalic\_H has a cycle. Since an infinite tree with minimum degree at least 3 neither has H𝐻Hitalic\_H as an induced subgraph nor has a cycle of length a power of 2 as a subgraph, the algorithm will run for ever.
If H𝐻Hitalic\_H is a tree but not a path, then we can come up with an H𝐻Hitalic\_H-free infinite graph by replacing each vertex of an infinite tree (where every vertex has degree 3) with a clique of 3 vertices and making each such vertex adjacent to exactly one vertex in the clique formed for a neighbor. Since this graph is claw-free, every induced tree in it is a path. We end with the following question: Is Algorithm [1](https://arxiv.org/html/2410.22842v2#S0.F1 "Figure 1 ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.") capable of resolving the conjecture for Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free graphs for every integer k≥14𝑘14k\\geq 14italic\_k ≥ 14? In other words, is there an infinite graph with minimum degree at least 3 neither having an induced Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT nor having a cycle of length a power of 2?

Report issue for preceding element

Acknowledgement. We thank Nikhil Hegde for suggesting ways to boost the performance of our code. We thank Paweł Rzążewski for helpful comments on an initial draft of this paper.

Report issue for preceding element

## References

Report issue for preceding element

- \[1\]↑
Robert D Blumofe, Christopher F Joerg, Bradley C Kuszmaul, Charles E Leiserson, Keith H Randall, and Yuli Zhou.

Cilk: An efficient multithreaded runtime system.

ACM SigPlan Notices, 30(8):207–216, 1995.

- \[2\]↑
Dale Daniel and Stephen E Shauger.

A result on the Erdős-Gyárfás conjecture in planar graphs.

Congressus Numerantium, pages 129–140, 2001.

- \[3\]↑
Paul Erdös.

Some old and new problems in various branches of combinatorics.

Discret. Math., 165-166:227–231, 1997.

- \[4\]↑
Yuping Gao and Songling Shan.

Erdős-Gyárfás conjecture for P8subscript𝑃8{P}\_{8}italic\_P start\_POSTSUBSCRIPT 8 end\_POSTSUBSCRIPT-free graphs.

Graphs Comb., 38(6):168, 2022.

- \[5\]↑
Mohammad Hossein Ghaffari and Zohreh Mostaghim.

Erdős–Gyárfás conjecture for some families of cayley graphs.

Aequationes mathematicae, 92:1–6, 2018.

- \[6\]↑
Christopher Carl Heckman and Roi Krakovski.

Erdös-Gyárfás conjecture for cubic planar graphs.

Electron. J. Comb., 20(2):7, 2013.

- \[7\]↑
Anand Shripad Hegde, R. B. Sandeep, and P. Shashank.

Verifier for Erdős–Gyárfás conjecture on Pksubscript𝑃𝑘P\_{k}italic\_P start\_POSTSUBSCRIPT italic\_k end\_POSTSUBSCRIPT-free graphs, October 2024.

https://github.com/rbsandeep/Erdos-Gyarfas.

- \[8\]↑
Zhiquan Hu and Changlong Shen.

The Erdős-Gyárfás conjecture holds for P10subscript𝑃10{P}\_{10}italic\_P start\_POSTSUBSCRIPT 10 end\_POSTSUBSCRIPT-free graphs.

Discret. Math., 347(12):114175, 2024.

- \[9\]↑
Hong Liu and Richard Montgomery.

A solution to Erdős and Hajnal’s odd cycle problem.

Journal of the American Mathematical Society, 36(4):1191–1234, 2023.

- \[10\]↑
Klas Markström.

Extremal graphs for some problems on cycles in graphs.

University of Umeå, Department of Mathematics, 2002.

- \[11\]↑
P Salehi Nowbandegani and H Esfandiari.

An experimental result on the Erdős-Gyárfás conjecture in bipartite graphs.

In 14th Workshop on Graph Theory CID, pages 18–23, 2011.

- \[12\]↑
Stephen E Shauger.

Results on the Erdős-Gyárfás conjecture in K1,msubscript𝐾1𝑚{K}\_{1,m}italic\_K start\_POSTSUBSCRIPT 1 , italic\_m end\_POSTSUBSCRIPT-free graphs.

Congressus Numerantium, pages 61–66, 1998.


## Appendix: Correctness testing

Report issue for preceding element

The C++ program implementing the algorithm can be found at \[ [7](https://arxiv.org/html/2410.22842v2#bib.bib7 "")\].
We conducted various tests to verify the correctness of the implementation. They are listed below. The outcome of the tests were as expected and we believe that it provides strong evidences for the correctness of the implementation.

Report issue for preceding element

1. 1.


The output of our program is in accordance with the result obtained in  \[ [8](https://arxiv.org/html/2410.22842v2#bib.bib8 "")\] for P10subscript𝑃10P\_{10}italic\_P start\_POSTSUBSCRIPT 10 end\_POSTSUBSCRIPT-free graphs.

Report issue for preceding element

2. 2.


By introducing logs and visualization of intermediate graphs, we manually verified the execution of the program for 3≤k≤53𝑘53\\leq k\\leq 53 ≤ italic\_k ≤ 5. The output was as expected. More details can be found in the ‘logs’ branch of the repository.

Report issue for preceding element

3. 3.


We conducted unit tests for major functions in the program. For each such functions, we tested with inputs where the corresponding outputs are known to us. More details can be found in the ‘tests’ branch of the repository.

Report issue for preceding element

4. 4.


We obtained all the four cubic graphs with minimum number (24) of vertices (found by Markström  \[ [10](https://arxiv.org/html/2410.22842v2#bib.bib10 "")\]) having no 4-cycle and no 8-cycle but having a 16-cycle by guiding the execution with proper values of k𝑘kitalic\_k and by restricting the degree to be 3. Only one of them, known as Markström graph (see Figure [2](https://arxiv.org/html/2410.22842v2#Pt0.Ax1.F2 "Figure 2 ‣ Appendix: Correctness testing ‣ Erdős-Gyárfás conjecture on graphs without long induced pathsA major part of this work was done when the first and the last authors were at IIT Dharwad. This project is supported by ANRF (SERB) MATRICS grant MTR/2022/000692.")), is planar. It is P18subscript𝑃18P\_{18}italic\_P start\_POSTSUBSCRIPT 18 end\_POSTSUBSCRIPT-free but has an induced P17subscript𝑃17P\_{17}italic\_P start\_POSTSUBSCRIPT 17 end\_POSTSUBSCRIPT. More details can be found in the ‘special-graphs’ branch of the repository.

Report issue for preceding element


Report issue for preceding element

Figure 2: Markström graph: the unique smallest cubic planar graph having no 4-cycle and no 8-cycle, but having a 16-cycle. The bold (purple) edges show a 16-cycle.Report issue for preceding element

Report IssueReport Issue for Selection

Generated by
[L\\
A\\
T\\
Exml![[LOGO]](<Base64-Image-Removed>)](https://math.nist.gov/~BMiller/LaTeXML/)