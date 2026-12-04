# Changelog

Notable changes to `cl-temporal-extent`. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); this library
follows [semantic versioning](https://semver.org/spec/v2.0.0.html); each
release is tagged `vX.Y.Z`.

## [Unreleased]

## [0.5.0] - 2026-12-04

### Added

- **`extent-difference`** (#9): `(extent-difference a b &key (gap-nsec 0)
  precision semantics standing) => list of extents`, the parts of A
  outside B's envelope, in time order. Cuts use B's earliest start and
  latest end; an unknown end in A stays unknown. The default keeps cut
  points under closed-interval semantics; `:gap-nsec 1` excludes them.
  Offsets use exact integer nanoseconds, never floats. PRECISION
  defaults to the coarser input, SEMANTICS and STANDING to A's.
  System version bumped to 0.5.0 so a consumer can declare the floor.

- **`extent-union`** (#8): `(extent-union a b &key (gap-nsec 0) precision
  semantics standing) => extent or NIL`, the mirror of
  `extent-intersection`: the smallest extent covering both arguments
  when they touch, NIL when they do not. Intervals are closed, so meeting
  intervals share their boundary instant and come back as one extent. A
  `:gap-nsec` tolerance merges a pair separated by at most that many
  nanoseconds -- for stores whose convention ends one value a granule
  before the next begins -- measured exactly in integer nanoseconds,
  never through floats. An unknown end stays unknown: the result's end
  is `(unknown-bound)`, the form an open extent already has, rather than
  the range intersection's end would become. PRECISION defaults to the
  coarser of the two inputs', SEMANTICS and STANDING to the first
  argument's. System version bumped to 0.4.0 so a consumer can declare
  the floor.

- **`extent-intersection`** (#5): `(extent-intersection a b &key precision
  semantics standing) => extent or NIL`, the constructor
  `extents-intersect-p` implied but never provided. NIL when the pair is
  certainly disjoint; meeting closed intervals intersect in their
  boundary instant; a point on either side narrows to where it can lie
  inside the other extent; fuzzy bounds combine coordinate-wise, and the
  result is normalised so an end's earliest is never before the start's
  earliest. An unknown end is unknown, not infinite -- intersecting an
  open-ended interval with a bounded one gives a *range* for the shared
  end, not a point, unless the other side pins it exactly. PRECISION
  defaults to the coarser of the two inputs', SEMANTICS and STANDING to
  the first argument's. System version bumped to 0.3.0 so a consumer can
  declare the floor.

- **`extents-disjoint-p` and `extents-intersect-p`** (#1), moved in from
  graph-db/spacetime: "certainly share no instant" (every possible
  relation is `:before` or `:after` -- so `:meets` is not disjoint, and an
  ambiguous pair is not disjoint) and its possibility counterpart. Both
  take two extents; a NIL-overlaps-everything convention stays with the
  caller. System version bumped to 0.2.0 so a consumer can declare the
  floor.

### Fixed

- **An interval's endpoints are compared as a pair, not independently
  (#2).** The Allen computation now takes each interval's *effective*
  bounds -- an end no earlier than its start, a start no later than its
  end -- so `[s, unknown)` against a point before `s` yields `(:before)`
  from the point's side instead of `(:before :finishes :after)`, and an
  open-ended interval no longer reads as possibly overlapping anything
  that precedes its start. Stored bounds are untouched: `unknown-bound`
  still means unknown, and `extent->sexp` is unchanged. Every consumer
  that asks "what held at t" through the algebra (`extents-disjoint-p`,
  `claims-touching :at` in graph-db/spacetime) gets the corrected answer.

- `sexp->extent` leaked raw errors on malformed input, so a caller reading
  untrusted data could see a `program-error` from `destructuring-bind` (a
  too-short sexp), a `type-error` from `length` (a dotted list), a
  `case-failure` from `ecase` (a bad kind), or a `type-error` from
  `(first s)` (a non-list bound) — none of them the documented condition.
  The shape checks walk the list with a hard element cap rather than
  calling `length`, so they terminate on a circular list too.
  Found by cl-llm#13 unit 2, whose facet reader decodes extents straight
  out of chunk metadata.

### Changed

- **The licence is stated as it is** (kraison/vivace-graph#526). The
  `.asd` and the README said "MIT", but `LICENSE` has always added an
  X11-style clause on promoting the software with the copyright
  holder's name. Both now say so, and `LICENSE` opens with a standard
  copyright line. The terms are unchanged.

- **`sexp->extent` rejects more malformed input than it used to.** It now
  validates the sexp's shape before destructuring it, and every rejection
  is a `spacetime-error`. Three inputs that previously got through, or got
  through differently, now signal `invalid-extent`:
  - a bound position that is not a proper two-element list — previously a
    non-list raised a raw `type-error` from `(first s)`, and a wrong-arity
    list reached `make-bound` and came back as `invalid-bound`;
  - a bound sexp of **more** than two elements, previously accepted with
    its tail silently ignored;
  - an unknown `kind`, previously a raw `case-failure` from `ecase`.

  Valid input is unaffected: everything `extent->sexp` writes round-trips
  exactly as before.

- **Catch `spacetime-error`, not `invalid-extent` alone.** The guarantee
  `sexp->extent` now makes is that no *raw* error escapes it — not that
  every rejection is one condition. A bad endpoint stays an
  `invalid-bound` and a bad standing an `invalid-standing`, each keeping
  the diagnostics that flattening them into `invalid-extent` would lose.
  Callers narrowed to `invalid-extent` will miss those two.

## 0.1.0

Extracted from vivace-graph (vivace-graph#159): bounds, temporal extents,
the Allen relations over imprecise time, and the standing vocabulary.
