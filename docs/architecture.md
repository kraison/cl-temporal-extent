# cl-temporal-extent architecture

Drawn from master at aa247c7, 2026-12-01. Each figure names the files
it rests on. The figures are SVG files drawn by
`docs/architecture/figures.py`, with every box placed by hand, using
the shared helpers in `svgfig.py` (vendored). When a change alters what
a figure shows, edit that figure's function, run
`python3 docs/architecture/figures.py`, look at the result, and update
this page's date and commit.

The library is six files and about 800 lines: values for time that is
only partly known, and the Allen algebra over them. It keeps no state,
opens no file and starts no thread, so there are two figures: how
values flow through the modules, and what the values are.

- [The modules](#the-modules)
- [The data](#the-data)

## The modules

A timestamp from `local-time` becomes a **bound**, the range within
which that timestamp lies. One bound makes an instant and two make an
interval: a **temporal extent**, which also carries a precision, the
caller's semantics label and a standing. The algebra in `allen.lisp`
takes two extents and answers with the set of Allen relations still
possible between them, with a yes or no from one of its tests, or with
a new extent: the part two extents share (`extent-intersection`) or
the smallest extent covering two that touch (`extent-union`).

![The modules](architecture/modules.svg)

Left out: the package definition, which only exports; and the
condition each constructor signals, which the caption states once for
all of them.

*Drawn from:* `cl-temporal-extent.asd` (the load order),
`src/package.lisp`, `src/conditions.lisp`, `src/standing.lisp`,
`src/bound.lisp`, `src/extent.lisp`, `src/allen.lisp`.

## The data

Three structures, all values with read-only slots. A **bound** is an
earliest and a latest timestamp, either of which may be `:unbounded`,
so an exact time, an imprecise one, an open end and total ignorance
are one mechanism. A **temporal-extent** holds a start and an end
bound; for an instant they are the same bound object, which is what
keeps its two ends from moving apart. A **temporal-relation** is what
comparing two extents gives: never one guessed relation, always the
set that their bounds leave possible, from one name when the answer is
definite to all thirteen when nothing is known.

![The data](architecture/data.svg)

Left out: the signature table the interval comparison reads
(`+allen-signatures+`), the inverse table, and the granule
constructors, which build the same structures from a timestamp and a
precision.

*Drawn from:* `src/bound.lisp` (the struct, `bound-compare`),
`src/extent.lisp` (the struct, `+precisions+`, `extent->sexp`),
`src/standing.lisp` (`+standings+`), `src/allen.lisp`
(`+allen-relations+`, the `temporal-relation` struct,
`allen-relations`).
