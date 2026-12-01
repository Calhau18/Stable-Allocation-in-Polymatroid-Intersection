# Finding a Stable Allocation in Polymatroid Intersection

Beamer slides on Iwata & Yokoi (SODA 2016).

## Build

    latexmk -pdf talk.tex          # one build -> talk.pdf
    latexmk -pdf -pvc talk.tex     # rebuild on every save

## Layout

- `talk.tex`: main file; it only includes the sections
- `iystyle.sty`: colors, frame style, boxes, TikZ drawing commands
- `sec-intro.tex`: title, motivation, roadmap
- `sec-matroids.tex`: matroids, examples, matching, rank, circuits, Fleiner
- `sec-poly.tex`: polymatroids and their polytopes
- `sec-satdep.tex`: saturation, dependence, stable allocations
- `sec-matching.tex`: stable matching as a special case
- `sec-algorithm.tex`: the algorithm and its running time
- `sec-end.tex`: takeaways

## Boxes

`\begin{defn}[name]` purple, `\begin{thm}` / `\begin{prop}` orange,
`\begin{lem}` green, `\begin{exmp}` blue, `\begin{remark}` grey, `\begin{observation}` gold (Observation).
