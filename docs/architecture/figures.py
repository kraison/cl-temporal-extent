"""docs/architecture/figures.py -- draws the figures in
docs/architecture.md as standalone SVG files beside this script.

Every box and arrow is placed by hand: the coordinates below are the
layout.  After a change the figures show, edit the figure's function,
then run

    python3 docs/architecture/figures.py

and look at the result before committing it.  Python 3, standard
library only, with the shared helpers in svgfig.py (vendored)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True  # no __pycache__ beside the figures
from svgfig import Fig, write_figures  # noqa: E402  (vendored beside us)


# ================================================================ FIG 1
# The modules, left to right in the order values flow: timestamps into
# bounds, bounds into extents, extents into the algebra.  Four columns:
# C0 x 24..204, C1 x 274..514, C2 x 574..814, C3 x 874..1114.  Row 1
# (y 50..146) is the chain; row 2 (y 230..326) is what each column
# leans on or hands back.
C0, W0 = 24, 180
C1, C2, C3, CW = 274, 574, 874, 240
R1, R2, RH = 50, 230, 96


def fig_modules():
    f = Fig("f1", 1138, 400,
            "the library's modules: timestamps become bounds, bounds "
            "become extents, and the Allen algebra relates and combines "
            "extents")
    mid = R1 + RH // 2
    f.box(C0, R1, W0, RH, "local-time",
          ["a third-party library:", "timestamps, to the",
           "nanosecond"], "open")
    f.box(C1, R1, CW, RH, "bound.lisp",
          ["the range one timestamp lies in",
           "make-bound, exact-bound, unknown-bound",
           "bound-compare: before, after, equal, unsure"], "live")
    f.box(C2, R1, CW, RH, "extent.lisp",
          ["an instant, or an interval of two bounds",
           "make-interval, make-instant, the granules",
           "extent->sexp, sexp->extent"], "live")
    f.box(C3, R1, CW, RH, "allen.lisp",
          ["the thirteen relations, as a set",
           "allen-relations, the extent-...-p tests",
           "extent-intersection, extent-union"], "live")
    f.box(C0, R2, W0, RH, "conditions.lisp",
          ["spacetime-error and, under it,",
           "invalid-bound, invalid-extent",
           "and invalid-standing"], "live")
    f.box(C1, R2, CW, RH, "standing.lisp",
          ["how a thing came to be known:",
           "seven standings, four of them the",
           "kinds of absence"], "live")
    f.box(C2, R2, CW, RH, "the sexp form",
          ["a tree of keywords, integers and",
           "timestamps, version 1, for a caller's",
           "store; a bad one is refused"], "store")
    f.box(C3, R2, CW, RH, "what comes back",
          ["a temporal-relation: the relations still",
           "possible; true or false from a test;",
           "a new extent, or NIL"], "note")
    # the chain
    f.edge([(C0 + W0, mid), (C1, mid)])
    f.label((C0 + W0 + C1) / 2, mid - 7, "timestamps", "middle")
    f.edge([(C1 + CW, mid), (C2, mid)])
    f.label((C1 + CW + C2) / 2, mid - 7, "bounds", "middle")
    f.edge([(C2 + CW, mid), (C3, mid)])
    f.label((C2 + CW + C3) / 2, mid - 7, "extents", "middle")
    # a standing rides on every extent
    f.edge([(C1 + 180, R2), (C1 + 180, 190), (C2 + 60, 190),
            (C2 + 60, R1 + RH)])
    f.label((C1 + 180 + C2 + 60) / 2, 184, "a standing on each extent",
            "middle")
    # serialization, both ways
    f.edge([(C2 + 150, R1 + RH), (C2 + 150, R2)], start=True)
    f.label(C2 + 158, 194, "write · read back")
    # answers
    f.edge([(C3 + 120, R1 + RH), (C3 + 120, R2)])
    f.label(C3 + 128, 194, "answers")
    f.text(24, 356, "The files load as one serial chain: package, "
           "conditions, standing, bound, extent, allen. Every module "
           "signals the conditions on a bad value. Nothing here keeps "
           "state, opens a file", "t3")
    f.text(24, 370, "or starts a thread: each function takes values and "
           "returns values. Teal: this library's files. Amber: a third "
           "party's. Heavy ink: what a caller stores. Dotted: what a "
           "call returns.", "t3")
    return f.svg()


# ================================================================ FIG 2
# The three structures and the closed vocabularies they draw on.  Top
# row: bound x 24..274, temporal-extent x 360..650, temporal-relation
# x 740..1030.  Bottom row (y 270): what a comparison answers, then the
# three vocabularies under the slots that hold them.
def fig_data():
    f = Fig("f2", 1060, 440,
            "the library's data: a bound is a range for one timestamp, "
            "an extent holds one or two bounds, and a relation is the "
            "set of Allen relations still possible")
    D = "⇢"
    bound = f.entity(24, 40, "STRUCT · bound.lisp", "bound",
                     "none: a value, compared by content",
                     ["earliest: timestamp | :unbounded",
                      "latest:   timestamp | :unbounded"],
                     "make-bound, exact-bound, unknown-bound", w=250)
    ext = f.entity(360, 40, "STRUCT · extent.lisp", "temporal-extent",
                   "none: a value, its slots read-only",
                   ["kind: :instant | :interval",
                    f"start {D} bound",
                    f"end {D} bound  (an instant: the same)",
                    "precision: one of +precisions+",
                    "semantics: the caller's own label",
                    "standing: one of +standings+"],
                   "make-interval, make-instant, sexp->extent", w=290)
    rel = f.entity(740, 40, "STRUCT · allen.lisp", "temporal-relation",
                   "none: a value, never empty",
                   ["relations: 1 to 13 Allen names",
                    "standings: both extents', once each",
                    "semantics: both extents', once each"],
                   "allen-relations", w=290)
    # an extent holds its bounds
    y = ext["row"](1)
    f.edge([(ext["x"], y), (bound["r"], y)])
    f.label(317, y - 6, "start", "middle")
    y = ext["row"](2)
    f.edge([(ext["x"], y), (bound["r"], y)])
    f.label(317, y + 15, "end", "middle")
    # a relation is computed from two extents
    y = rel["row"](0)
    f.edge([(ext["r"], y), (rel["x"], y)])
    f.label(695, y - 6, "two extents", "middle")
    # the vocabularies
    f.box(24, 270, 250, 100, "bound-compare",
          ["answers :< :> := or :ambiguous: two",
           "ranges that overlap cannot be ordered,",
           "so a relation between two extents is",
           "a set and never a guess"], "note")
    f.box(330, 270, 150, 70, "+precisions+",
          [":year :month :day :hour", ":minute :second :nsec"])
    f.box(510, 270, 210, 86, "+standings+",
          [":observed :inferred :asserted",
           ":searched-empty :determined-empty",
           ":uncovered :indeterminate"])
    f.box(760, 270, 270, 100, "+allen-relations+",
          [":before :meets :overlaps :finished-by",
           ":contains :starts :equals :started-by",
           ":during :finishes :overlapped-by",
           ":met-by :after"])
    f.edge([(400, ext["b"]), (400, 270)], cls="soft")
    f.label(406, 242, "precision")
    f.edge([(600, ext["b"]), (600, 270)], cls="soft")
    f.label(606, 242, "standing")
    f.edge([(885, rel["b"]), (885, 270)], cls="soft")
    f.label(891, 220, "relations")
    f.edge([(790, rel["b"]), (790, 235), (690, 235), (690, 270)],
           cls="soft")
    f.label(740, 229, "standings", "middle")
    f.text(24, 402, "A solid arrow is a slot that holds the value; a "
           "dashed arrow is a slot that holds one of a closed list of "
           "keywords. :unbounded is minus infinity in an earliest and "
           "plus infinity in a latest.", "t3")
    f.text(24, 416, "As a sexp an extent is (:temporal-extent 1 kind "
           "start end precision semantics standing), a bound "
           "(earliest latest); an instant writes one bound and NIL "
           "for its end.", "t3")
    return f.svg()


FIGURES = [("modules", fig_modules), ("data", fig_data)]

if __name__ == "__main__":
    write_figures(FIGURES, os.path.dirname(os.path.abspath(__file__)))
