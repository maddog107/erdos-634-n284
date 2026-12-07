/*
 * w3x4_cbj.c -- SEEDED certificate-producing tiling search (agent block 520-529, prefix w3x4).
 * A copy of w3e4_cbj.c (agent E4) with three additions, all on the search side (untrusted):
 *   (a) FIXED TILES: after the symmetry block the input carries "nfix" and nfix lines
 *       "x0 y0 x1 y1 x2 y2 d0 d1 d2" (ccw vertices, d_e = direction index of V_e -> V_{e+1}).
 *       They are placed at depths 0..nfix-1 before the search starts; the search starts at
 *       depth nfix.  The final conflict set is then a subset of the fixed tiles, and the
 *       certificate ends with "FINAL g" for a record g whose set lists only fixed tiles.
 *   (b) PRESCRIBED SIDE PARTITIONS: "nw" and nw lines "side nb x y x y ..." (breakpoints of the
 *       side P_side -> P_side+1 in order).  A candidate one of whose edges lies on that side and
 *       is not a segment between consecutive breakpoints is refuted with reason "W side".
 *   (c) on FOUND the tiling is printed to stdout as lines "TILE x0 y0 x1 y1 x2 y2".
 * Symmetry images (sym=1) are refused when nfix > 0 or nw > 0 (they would not preserve the case).
 * The checker of these certificates is compute/w3x4_certcheck.py (with --case).
 *
 * ---- original header of w3e4_cbj.c follows ----
 * w3e4_cbj.c -- certificate-producing tiling search, Wave 3 agent E4, Erdos 634 workspace.
 *
 * A copy of A9's a9_cbj.c (findings/F-190) reduced to its certificate mode and changed in three
 * ways.  NOTHING HERE IS TRUSTED: a "no tiling" answer of this program counts only through the
 * certificate it writes, which compute/w3e4_certcheck.py checks against the instance.
 *
 *  1. Coordinates can be 128-bit (compile with -DWIDE); every decision is the sign of a 2x2
 *     determinant, computed in 256 bits.  a9_cbj is limited to 64-bit coordinates, which
 *     forces a small direction table for tiles with long sides, and its certificate mode then
 *     stops with "direction table overflow".
 *  2. Only the rules that have a certificate record are present: corner filling (record P),
 *     the angle rule (record A), learned nogoods (reason N).  Tight chains and integer
 *     alignment (rules 4b, 4c of F-190) are removed.
 *  3. Optional (argument sym=1, only without -DWIDE): every learned nogood is also stored in
 *     its images under the symmetries of T given in the input; a candidate forbidden by an
 *     image gets the reason "S 8*g+j" (record g, symmetry number j).
 *
 * Input: as a9_cbj, followed by "nsym" and nsym lines "j kind ux uy tx ty" (the map
 * z -> u*z/S + t for kind 0, z -> u*conj(z)/S + t for kind 1, in scaled coordinates).
 * Usage: w3e4_cbj CERTFILE [sym=1]  < instance
 * Build: gcc -O2 -o w3e4_cbj w3e4_cbj.c ; gcc -O2 -DWIDE -o w3e4_cbj128 w3e4_cbj.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

typedef __int128 i128;
typedef unsigned __int128 u128;
typedef int64_t i64;
typedef uint64_t u64;

#ifdef WIDE
typedef i128 co;
/* |a| * |b| as (hi, lo) */
static inline void umul(u128 a, u128 b, u128 *hi, u128 *lo) {
    u128 a0 = (u64)a, a1 = a >> 64, b0 = (u64)b, b1 = b >> 64;
    u128 p00 = a0 * b0, p01 = a0 * b1, p10 = a1 * b0, p11 = a1 * b1;
    u128 mid = (p00 >> 64) + (u64)p01 + (u64)p10;
    *lo = (mid << 64) | (u64)p00;
    *hi = p11 + (p01 >> 64) + (p10 >> 64) + (mid >> 64);
}
/* sign of a*d - b*c */
static inline int sgn_det(co a, co b, co c, co d) {
    int s1 = ((a > 0) - (a < 0)) * ((d > 0) - (d < 0));
    int s2 = ((b > 0) - (b < 0)) * ((c > 0) - (c < 0));
    if (s1 != s2) return s1 > s2 ? 1 : -1;
    if (s1 == 0) return 0;
    u128 h1, l1, h2, l2;
    umul(a < 0 ? -(u128)a : (u128)a, d < 0 ? -(u128)d : (u128)d, &h1, &l1);
    umul(b < 0 ? -(u128)b : (u128)b, c < 0 ? -(u128)c : (u128)c, &h2, &l2);
    int m = h1 != h2 ? (h1 > h2 ? 1 : -1) : (l1 != l2 ? (l1 > l2 ? 1 : -1) : 0);
    return s1 * m;
}
#else
typedef i64 co;
static inline int sgn_det(co a, co b, co c, co d) {
    i128 v = (i128)a * d - (i128)b * c;
    return (v > 0) - (v < 0);
}
#endif

#define MAXD 4096
#define MAXSEG 8192
#define MAXDEPTH 20000

typedef struct { co px, py, qx, qy; int d; int own; } Seg;

static int D, nd;
static co ux[MAXD], uy[MAXD];
static int neg_[MAXD], rotp[MAXD][3], rotm[MAXD][3];
static signed char *turn_;
static unsigned char *angok_;
#define TURN(a,b) turn_[(a)*nd+(b)]
#define ANGOK(a,b) angok_[(a)*nd+(b)]
static i64 side[3];
static i64 wx, wy;             /* small sweep vector */
static int rule = 0, tie = 1, order = 0, use_angle = 1;
static co fail_px, fail_py; static int fail_e, fail_r;
static double time_limit = 60.0;
static u64 node_limit = 0;
static int Ntiles, W;
static co Sscale;
static u64 nodes = 0, prune_cnt = 0, dead_cnt = 0, jumps = 0, place_tests = 0;
static int aborted = 0;
static clock_t t0;
static int maxdepth_seen = 0, maxseg_seen = 0;

/* sign of the cross product (ax,ay) x (bx,by) */
static inline int crs(co ax, co ay, co bx, co by) { return sgn_det(ax, ay, bx, by); }
/* a coordinate that increases along direction d (for points of one line of direction d) */
static inline co lin(co x, co y, int d) { return ux[d] != 0 ? (ux[d] > 0 ? x : -x) : (uy[d] > 0 ? y : -y); }
/* compare f(P) = wx*x + D*wy*y, then g(P) = wx*y - wy*x */
static inline int cmp_f(co px, co py, co qx, co qy) { return sgn_det(px - qx, -(py - qy), (co)D * wy, (co)wx); }
static inline int cmp_fg(co px, co py, co qx, co qy) {
    int c = cmp_f(px, py, qx, qy);
    if (c) return c;
    return sgn_det((co)wx, (co)wy, px - qx, py - qy);
}

static inline void cs_set(u64 *cs, int own) { if (own >= 0) cs[own >> 6] |= 1ULL << (own & 63); }
static inline int cs_has(const u64 *cs, int k) { return (cs[k >> 6] >> (k & 63)) & 1; }

static inline int seg_hits_open_tri(const Seg *s, co V[3][2], co bx0, co by0, co bx1, co by1) {
    co sx0 = s->px < s->qx ? s->px : s->qx, sx1 = s->px < s->qx ? s->qx : s->px;
    if (sx1 <= bx0 || sx0 >= bx1) return 0;
    co sy0 = s->py < s->qy ? s->py : s->qy, sy1 = s->py < s->qy ? s->qy : s->py;
    if (sy1 <= by0 || sy0 >= by1) return 0;
    for (int i = 0; i < 3; i++) {
        int j = (i + 1) % 3;
        co ex = V[j][0] - V[i][0], ey = V[j][1] - V[i][1];
        int cp = crs(ex, ey, s->px - V[i][0], s->py - V[i][1]);
        if (cp > 0) continue;
        int cq = crs(ex, ey, s->qx - V[i][0], s->qy - V[i][1]);
        if (cq <= 0) return 0;
    }
    co dx = s->qx - s->px, dy = s->qy - s->py;
    int pos = 0, ng = 0;
    for (int i = 0; i < 3; i++) {
        int c = crs(dx, dy, V[i][0] - s->px, V[i][1] - s->py);
        if (c > 0) pos = 1; else if (c < 0) ng = 1;
    }
    return pos && ng;
}

/* -2 if the open triangle meets no boundary piece; otherwise the owner of a blocking piece
 * (full = 1: the oldest one) */
static int blocker(const Seg *s, int n, co V[3][2], int full) {
    co bx0 = V[0][0], bx1 = V[0][0], by0 = V[0][1], by1 = V[0][1];
    for (int i = 1; i < 3; i++) {
        if (V[i][0] < bx0) bx0 = V[i][0];
        if (V[i][0] > bx1) bx1 = V[i][0];
        if (V[i][1] < by0) by0 = V[i][1];
        if (V[i][1] > by1) by1 = V[i][1];
    }
    place_tests++;
    int best = -2;
    for (int j = 0; j < n; j++)
        if (seg_hits_open_tri(&s[j], V, bx0, by0, bx1, by1)) {
            if (!full) return s[j].own;
            if (best == -2 || s[j].own < best) { best = s[j].own; if (best == -1) return -1; }
        }
    return best;
}

static inline int dup_cand(int v, int ch) {
    if (ch == 1 && side[(v + 1) % 3] == side[(v + 2) % 3]) return 1;
    for (int w = 0; w < v; w++) if (side[w] == side[v]) return 1;
    return 0;
}

/* returns 0 if a direction is outside the table */
static int make_tile(co px, co py, int d, int v, int chir, co V[3][2], int ed[3]) {
    int i1 = (v + 1) % 3, i2 = (v + 2) % 3;
    int x = chir ? i2 : i1, y = chir ? i1 : i2;
    int d2 = rotp[d][v]; if (d2 < 0) return 0;
    int dm = rotm[d][y]; if (dm < 0) return 0;
    int d1 = neg_[dm];
    V[0][0] = px; V[0][1] = py;
    V[1][0] = px + side[x] * ux[d];  V[1][1] = py + side[x] * uy[d];
    V[2][0] = px + side[y] * ux[d2]; V[2][1] = py + side[y] * uy[d2];
    ed[0] = d; ed[1] = d1; ed[2] = neg_[d2];
    if (V[1][0] + side[v] * ux[d1] != V[2][0] || V[1][1] + side[v] * uy[d1] != V[2][1]) {
        fprintf(stderr, "FATAL: direction table inconsistency\n"); exit(3);
    }
    return 1;
}

/* ---------- nogood store (a9's counter scheme, extended to sets with absent members) -------- */
static int learn = 1, ng_maxsize = 10, use_sym = 0;
static FILE *cert = NULL;
static u64 rec_n = 0, *cs_rec = NULL, *ng_rec = NULL;
static unsigned char *ng_symj = NULL;
static int last_forbid_g = -1;
static u64 ng_learned = 0, ng_forbids = 0, ng_cap = 0, ng_images = 0, ng_stale = 0;
typedef struct { co k[6]; } TKey;
static TKey *tkeys; static int *thash; static u64 thash_mask; static int ntid = 0, tid_cap = 0;
static int *tdepth;          /* depth at which tile id is placed, -1 if absent */
static int *nforb;           /* number of stored nogoods that are unit on this (absent) tile */
static int **occ; static int *occ_n, *occ_cap;
static int *ng_off, *ng_target; static unsigned char *ng_size, *ng_cnt; static int *ng_pool;
static u64 ng_n = 0, ng_pool_top = 0, ng_pool_cap = 0;
static int *tid_at;
static int nviol = 0;        /* number of stored nogoods all of whose members are placed */
static int viol_g = -1;

typedef struct { int j, kind; co ux, uy, tx, ty; } Sym;
static Sym syms[8]; static int nsym = 0;

static void tile_key(co V[3][2], TKey *k) {
    int o[3] = {0, 1, 2};
    for (int a = 0; a < 2; a++) for (int b = 0; b < 2 - a; b++) {
        int x = o[b], y = o[b + 1];
        if (V[x][0] > V[y][0] || (V[x][0] == V[y][0] && V[x][1] > V[y][1])) { o[b] = y; o[b + 1] = x; }
    }
    for (int i = 0; i < 3; i++) { k->k[2 * i] = V[o[i]][0]; k->k[2 * i + 1] = V[o[i]][1]; }
}
static inline u64 mix64(u64 x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    x ^= x >> 31; return x;
}
static inline u64 key_hash(const TKey *k) {
    u64 h = 0x9e3779b97f4a7c15ULL;
    for (int i = 0; i < 6; i++) {
        h = mix64(h ^ (u64)k->k[i]);
#ifdef WIDE
        h = mix64(h ^ (u64)((u128)k->k[i] >> 64));
#endif
    }
    return h;
}
static int tile_lookup(const TKey *k, int insert) {
    u64 i = key_hash(k) & thash_mask;
    for (;;) {
        int id = thash[i];
        if (id < 0) {
            if (!insert || ntid >= tid_cap) return -1;
            id = ntid++;
            tkeys[id] = *k; thash[i] = id; tdepth[id] = -1; nforb[id] = 0;
            occ[id] = NULL; occ_n[id] = 0; occ_cap[id] = 0;
            return id;
        }
        if (memcmp(&tkeys[id], k, sizeof(TKey)) == 0) return id;
        i = (i + 1) & thash_mask;
    }
}
static void ng_init(int ntiles) {
    tid_cap = 1 << 22; thash_mask = ((u64)1 << 24) - 1;
    tkeys = malloc(sizeof(TKey) * (size_t)tid_cap);
    thash = malloc(sizeof(int) * (thash_mask + 1));
    for (u64 i = 0; i <= thash_mask; i++) thash[i] = -1;
    tdepth = malloc(sizeof(int) * (size_t)tid_cap); nforb = malloc(sizeof(int) * (size_t)tid_cap);
    occ = malloc(sizeof(int *) * (size_t)tid_cap); occ_n = malloc(sizeof(int) * (size_t)tid_cap);
    occ_cap = malloc(sizeof(int) * (size_t)tid_cap);
    if (!ng_cap) ng_cap = 20000000ULL;
    ng_off = malloc(sizeof(int) * ng_cap); ng_target = malloc(sizeof(int) * ng_cap);
    ng_size = malloc(ng_cap); ng_cnt = malloc(ng_cap);
    ng_pool_cap = ng_cap * 6; ng_pool = malloc(sizeof(int) * ng_pool_cap);
    ng_rec = malloc(sizeof(u64) * ng_cap); ng_symj = malloc(ng_cap);
    tid_at = malloc(sizeof(int) * (size_t)(ntiles + 3));
    for (int i = 0; i < ntiles + 3; i++) tid_at[i] = -1;
}
static inline int ng_absent(int g) {
    for (int j = 0; j < ng_size[g]; j++) { int t = ng_pool[ng_off[g] + j]; if (tdepth[t] < 0) return t; }
    return -1;
}
static void ng_place(co V[3][2], int depth) {
    TKey k; tile_key(V, &k);
    int id = tile_lookup(&k, use_sym);   /* with images every placed tile needs an id */
    tid_at[depth] = id;
    if (id < 0) return;
    tdepth[id] = depth;
    for (int i = 0; i < occ_n[id]; i++) {
        int g = occ[id][i];
        int c = ++ng_cnt[g];
        if (c == ng_size[g] - 1) { int m = ng_absent(g); ng_target[g] = m; nforb[m]++; }
        else if (c == ng_size[g]) { fprintf(stderr, "FATAL: a forbidden tile was placed\n"); exit(3); }
    }
}
static void ng_unplace(int depth) {
    int id = tid_at[depth];
    tid_at[depth] = -1;
    if (id < 0) return;
    tdepth[id] = -1;
    for (int i = 0; i < occ_n[id]; i++) {
        int g = occ[id][i];
        int c = ng_cnt[g];
        ng_cnt[g] = (unsigned char)(c - 1);
        if (c == ng_size[g]) { nviol--; ng_target[g] = id; nforb[id]++; }
        else if (c == ng_size[g] - 1) { nforb[ng_target[g]]--; ng_target[g] = -1; }
    }
}
/* store the set of tile ids (some may be absent) */
static void ng_store(const int *ids, int sz, u64 recid, int symj) {
    if (ng_n >= ng_cap || ng_pool_top + (u64)sz > ng_pool_cap) return;
    int g = (int)ng_n++;
    ng_off[g] = (int)ng_pool_top; ng_size[g] = (unsigned char)sz; ng_target[g] = -1;
    ng_rec[g] = recid; ng_symj[g] = (unsigned char)symj;
    int c = 0;
    for (int i = 0; i < sz; i++) {
        int id = ids[i];
        ng_pool[ng_pool_top++] = id;
        if (tdepth[id] >= 0) c++;
        if (occ_n[id] == occ_cap[id]) {
            occ_cap[id] = occ_cap[id] ? occ_cap[id] * 2 : 4;
            occ[id] = realloc(occ[id], sizeof(int) * (size_t)occ_cap[id]);
        }
        occ[id][occ_n[id]++] = g;
    }
    ng_cnt[g] = (unsigned char)c;
    if (c == sz - 1) { int m = ng_absent(g); ng_target[g] = m; nforb[m]++; }
    else if (c == sz) { nviol++; viol_g = g; }
}
#ifndef WIDE
static int sym_apply(const Sym *g, co x, co y, co *ox, co *oy) {
    i128 rx, ry;
    if (g->kind == 0) { rx = (i128)g->ux * x - (i128)D * ((i128)g->uy * y); ry = (i128)g->ux * y + (i128)g->uy * x; }
    else { rx = (i128)g->ux * x + (i128)D * ((i128)g->uy * y); ry = (i128)g->uy * x - (i128)g->ux * y; }
    if (rx % Sscale != 0 || ry % Sscale != 0) return 0;
    *ox = (co)(rx / Sscale) + g->tx; *oy = (co)(ry / Sscale) + g->ty;
    return 1;
}
#endif
static co (*sol)[3][2];
/* store the conflict set cs (bits = depths of placed tiles) and its symmetry images */
static void ng_learn(const u64 *cs, int maxdepth, u64 recid) {
    int sz = 0;
    for (int k = 0; k < W; k++) sz += __builtin_popcountll(cs[k]);
    if (sz == 0 || sz > ng_maxsize) return;
    if (ntid + 8 * sz > tid_cap) return;
    int ids[64], n = 0;
    for (int d = 0; d <= maxdepth; d++) {
        if (!cs_has(cs, d)) continue;
        int id = tid_at[d];
        if (id < 0) {
            TKey k; tile_key(sol[d], &k);
            id = tile_lookup(&k, 1);
            if (id < 0) return;
            tid_at[d] = id; tdepth[id] = d;
        }
        ids[n++] = id;
    }
    ng_store(ids, n, recid, 0);
    ng_learned++;
#ifndef WIDE
    if (use_sym) for (int g = 0; g < nsym; g++) {
        int im[64], ok = 1;
        for (int i = 0; i < n && ok; i++) {
            const TKey *k = &tkeys[ids[i]];
            co U[3][2];
            for (int v = 0; v < 3 && ok; v++) ok = sym_apply(&syms[g], k->k[2 * v], k->k[2 * v + 1], &U[v][0], &U[v][1]);
            if (!ok) break;
            TKey k2; tile_key(U, &k2);
            im[i] = tile_lookup(&k2, 1);
            if (im[i] < 0) ok = 0;
        }
        if (!ok) continue;
        int same = 1;       /* skip an image equal to the set itself */
        for (int i = 0; i < n && same; i++) { int f = 0; for (int j = 0; j < n; j++) if (im[i] == ids[j]) f = 1; same = f; }
        if (same) continue;
        ng_store(im, n, recid, syms[g].j);
        ng_images++;
    }
#endif
}
/* is candidate V forbidden by a stored nogood?  if so add a reason to acc */
static int ng_forbidden(co V[3][2], u64 *acc) {
    TKey k; tile_key(V, &k);
    int id = tile_lookup(&k, 0);
    if (id < 0 || nforb[id] == 0) return 0;
    if (acc) {
        int bestg = -1, bestd = 1 << 30;
        for (int i = 0; i < occ_n[id]; i++) {
            int g = occ[id][i];
            if (ng_cnt[g] != ng_size[g] - 1 || ng_target[g] != id) continue;
            int md = -1;
            for (int j = 0; j < ng_size[g]; j++) { int t = ng_pool[ng_off[g] + j]; if (t != id && tdepth[t] > md) md = tdepth[t]; }
            if (md < bestd) { bestd = md; bestg = g; }
        }
        if (bestg < 0) { fprintf(stderr, "FATAL: forbidden tile without a unit nogood\n"); exit(3); }
        last_forbid_g = bestg;
        for (int j = 0; j < ng_size[bestg]; j++) { int t = ng_pool[ng_off[bestg] + j]; if (t != id) cs_set(acc, tdepth[t]); }
    }
    ng_forbids++;
    return 1;
}

/* ---------- (b) prescribed side partitions ---------- */
#define MAXW 3
#define MAXBRK 512
static int nw = 0, w_side[MAXW], w_nb[MAXW];
static co w_ax[MAXW], w_ay[MAXW], w_bx[MAXW], w_by[MAXW]; static int w_d[MAXW];
static co w_t[MAXW][MAXBRK];
static int last_w_side = -1;
static u64 w_forbids = 0;
/* 1 if some edge of V lies on a prescribed side (closed segment) and is not a prescribed piece */
static int w_forbidden(co V[3][2]) {
    for (int s = 0; s < nw; s++) {
        co ex = w_bx[s] - w_ax[s], ey = w_by[s] - w_ay[s];
        int on[3];
        for (int v = 0; v < 3; v++) on[v] = crs(ex, ey, V[v][0] - w_ax[s], V[v][1] - w_ay[s]) == 0;
        for (int e = 0; e < 3; e++) {
            int f = (e + 1) % 3;
            if (!on[e] || !on[f]) continue;
            co t1 = lin(V[e][0], V[e][1], w_d[s]), t2 = lin(V[f][0], V[f][1], w_d[s]);
            if (t1 > t2) { co z = t1; t1 = t2; t2 = z; }
            co lo = w_t[s][0], hi = w_t[s][w_nb[s] - 1];
            if (t1 < lo || t2 > hi) continue;          /* not inside the closed side: left to T */
            int ok = 0;
            for (int j = 0; j + 1 < w_nb[s]; j++) if (w_t[s][j] == t1 && w_t[s][j + 1] == t2) { ok = 1; break; }
            if (!ok) { last_w_side = w_side[s]; w_forbids++; return 1; }
        }
    }
    return 0;
}

typedef struct { co x0, y0, x1, y1, t0, t1; } Piece;

static void place(Seg *s, int *n, co V[3][2], const int ed[3], int own) {
    for (int e = 0; e < 3; e++) {
        int f = (e + 1) % 3, d = ed[e];
        co ax = V[e][0], ay = V[e][1], bx = V[f][0], by = V[f][1];
        co tA = lin(ax, ay, d), tB = lin(bx, by, d);
        Piece pc[64]; int np = 1;
        pc[0].x0 = ax; pc[0].y0 = ay; pc[0].x1 = bx; pc[0].y1 = by; pc[0].t0 = tA; pc[0].t1 = tB;
        for (int j = 0; j < *n; j++) {
            if (s[j].d != d) continue;
            if (crs(ax - s[j].px, ay - s[j].py, ux[d], uy[d]) != 0) continue;
            co tP = lin(s[j].px, s[j].py, d), tQ = lin(s[j].qx, s[j].qy, d);
            co lo = tA > tP ? tA : tP, hi = tB < tQ ? tB : tQ;
            if (lo >= hi) continue;
            co lox, loy, hix, hiy;
            if (tP >= tA) { lox = s[j].px; loy = s[j].py; } else { lox = ax; loy = ay; }
            if (tQ <= tB) { hix = s[j].qx; hiy = s[j].qy; } else { hix = bx; hiy = by; }
            int np0 = np;
            for (int k = 0; k < np0; k++) {
                if (pc[k].t1 <= lo || pc[k].t0 >= hi) continue;
                int hasL = pc[k].t0 < lo, hasR = pc[k].t1 > hi;
                Piece R = pc[k];
                if (hasL) { pc[k].x1 = lox; pc[k].y1 = loy; pc[k].t1 = lo; }
                if (hasR) {
                    R.x0 = hix; R.y0 = hiy; R.t0 = hi;
                    if (hasL) { if (np >= 64) { fprintf(stderr, "FATAL: pieces\n"); exit(3); } pc[np++] = R; }
                    else pc[k] = R;
                }
                if (!hasL && !hasR) { pc[k].t0 = pc[k].t1 = 0; pc[k].x0 = pc[k].x1; pc[k].y0 = pc[k].y1; }
            }
            int left = tP < tA, right = tQ > tB;
            if (left && right) {
                Seg r = s[j]; r.px = bx; r.py = by;
                s[j].qx = ax; s[j].qy = ay;
                if (*n >= MAXSEG) { fprintf(stderr, "FATAL: MAXSEG exceeded\n"); exit(3); }
                s[(*n)++] = r;
            } else if (left) { s[j].qx = ax; s[j].qy = ay; }
            else if (right) { s[j].px = bx; s[j].py = by; }
            else { s[j] = s[*n - 1]; (*n)--; j--; }
        }
        for (int k = 0; k < np; k++) {
            if (pc[k].x0 == pc[k].x1 && pc[k].y0 == pc[k].y1) continue;
            if (*n >= MAXSEG) { fprintf(stderr, "FATAL: MAXSEG exceeded\n"); exit(3); }
            Seg *t = &s[(*n)++];
            t->px = pc[k].x1; t->py = pc[k].y1; t->qx = pc[k].x0; t->qy = pc[k].y0; t->d = neg_[d]; t->own = own;
        }
    }
}

static int vin[MAXSEG], vleft[MAXSEG];

static void pr(FILE *f, co v) {
    char buf[48]; int n = 0;
    u128 u = v < 0 ? -(u128)v : (u128)v;
    if (u == 0) buf[n++] = '0';
    while (u) { buf[n++] = (char)('0' + (int)(u % 10)); u /= 10; }
    fputc(' ', f);
    if (v < 0) fputc('-', f);
    while (n) fputc(buf[--n], f);
}

static u64 cert_head(const u64 *cs, int depth) {
    u64 id = ++rec_n;
    int k = 0;
    for (int w = 0; w < W; w++) k += __builtin_popcountll(cs[w]);
    fprintf(cert, "R %llu %d", (unsigned long long)id, k);
    for (int d = 0; d < depth; d++) if (cs_has(cs, d)) {
        fprintf(cert, " %d", d);
        for (int v = 0; v < 3; v++) { pr(cert, sol[d][v][0]); pr(cert, sol[d][v][1]); }
    }
    return id;
}

/* angle rule; also fills vin[], vleft[] */
static int feasible(const Seg *s, int n, u64 *cs) {
    for (int i = 0; i < n; i++) {
        const Seg *e = &s[i];
        int cin = 0, cout = 0, h = -1, junction = -1, left = -1;
        for (int j = 0; j < n; j++) {
            if (s[j].qx == e->px && s[j].qy == e->py) {
                cin++; h = j;
                if (s[j].d == e->d) junction = j;
                else if (TURN(s[j].d, e->d) > 0) left = j;
            }
            if (j != i && s[j].px == e->px && s[j].py == e->py) cout++;
        }
        vin[i] = junction; vleft[i] = left;
        if (use_angle && junction < 0 && cin == 1 && cout == 0) {
            if (!ANGOK(e->d, neg_[s[h].d])) {
                memset(cs, 0, sizeof(u64) * W);
                cs_set(cs, e->own); cs_set(cs, s[h].own);
                fail_px = e->px; fail_py = e->py; fail_e = e->d; fail_r = neg_[s[h].d];
                return 0;
            }
        }
    }
    return 1;
}

static Seg *arena; static size_t arena_cap, arena_top;
static u64 *csbuf;

static void check_time(void) {
    if ((nodes & 0x3ff) == 0) {
        double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
        if (el > time_limit) aborted = 1;
    }
    if (node_limit && nodes >= node_limit) aborted = 1;
}

typedef struct { co V[3][2]; int ed[3]; int slot; } Cand;

static int admissible(const Seg *s, int n, co V[3][2]) {
    return blocker(s, n, V, 0) == -2 && !(nw && w_forbidden(V)) && !(learn && ng_forbidden(V, NULL));
}

static int solve(Seg *s, int n, int depth) {
    u64 *cs = csbuf + (size_t)depth * W;
    if (n == 0) {
        if (depth != Ntiles) { fprintf(stderr, "FATAL: region empty after %d tiles, expected %d\n", depth, Ntiles); exit(3); }
        return 1;
    }
    if (depth >= Ntiles) { fprintf(stderr, "FATAL: depth exceeds N with nonempty region\n"); exit(3); }
    nodes++;
    if (depth > maxdepth_seen) maxdepth_seen = depth;
    if (n > maxseg_seen) maxseg_seen = n;
    check_time();
    if (aborted) return 0;
    if (!feasible(s, n, cs)) {
        prune_cnt++;
        cs_rec[depth] = cert_head(cs, depth);
        fputs(" A", cert); pr(cert, fail_px); pr(cert, fail_py); pr(cert, ux[fail_e]); pr(cert, uy[fail_e]);
        pr(cert, ux[fail_r]); pr(cert, uy[fail_r]); fputc('\n', cert);
        return 0;
    }
    int best = -1, bestc = 99;
    if (rule == 0 || rule == 2) {
        for (int i = 0; i < n; i++)
            if (best < 0 || cmp_fg(s[i].px, s[i].py, s[best].px, s[best].py) < 0) best = i;
    }
    if (rule == 2) {
        for (int i = 0; i < n; i++) {
            if (vin[i] >= 0 || vleft[i] < 0) continue;
            int c = 0; co V[3][2]; int ed[3], ovf = 0;
            for (int v = 0; v < 3 && !c; v++) for (int ch = 0; ch < 2 && !c; ch++) {
                if (dup_cand(v, ch)) continue;
                if (!make_tile(s[i].px, s[i].py, s[i].d, v, ch, V, ed)) { ovf = 1; continue; }
                if (admissible(s, n, V)) c++;
            }
            if (!c && !ovf) { best = i; break; }
        }
    }
    if (rule == 1) {
        int bown = -2, bi = -1;
        for (int i = 0; i < n; i++) {
            if (vin[i] >= 0 || vleft[i] < 0) continue;
            int c = 0; co V[3][2]; int ed[3], ovf = 0;
            for (int v = 0; v < 3 && c < bestc + 1; v++) for (int ch = 0; ch < 2; ch++) {
                if (dup_cand(v, ch)) continue;
                if (!make_tile(s[i].px, s[i].py, s[i].d, v, ch, V, ed)) { ovf = 1; continue; }
                if (admissible(s, n, V)) c++;
            }
            if (ovf) c += 50;       /* avoid corners whose candidates leave the direction table */
            int better = 0;
            if (c < bestc) better = 1;
            else if (c == bestc) {
                if (tie == 1) {
                    int o = s[i].own > s[vleft[i]].own ? s[i].own : s[vleft[i]].own;
                    if (o > bown) better = 1;
                } else if (cmp_f(s[i].px, s[i].py, s[bi].px, s[bi].py) < 0) better = 1;
            }
            if (better) {
                bestc = c; best = i; bi = i;
                bown = s[i].own > s[vleft[i]].own ? s[i].own : s[vleft[i]].own;
                if (c == 0) break;
            }
        }
        if (best < 0) { fprintf(stderr, "FATAL: no convex corner\n"); exit(3); }
    }
    u64 acc[W]; memset(acc, 0, sizeof(acc));
    Cand cand[6]; int ncand = 0;
    co px = s[best].px, py = s[best].py; int bd = s[best].d;
    char rtype[6]; unsigned long long rval[6]; int rv[6], rch[6], nr = 0;
    for (int v = 0; v < 3; v++) for (int ch = 0; ch < 2; ch++) {
        if (dup_cand(v, ch)) continue;
        rv[nr] = v; rch[nr] = ch; rtype[nr] = '?'; rval[nr] = 0;
        cand[ncand].slot = nr++;
        if (!make_tile(px, py, bd, v, ch, cand[ncand].V, cand[ncand].ed)) {
            fprintf(stderr, "FATAL: direction table overflow; raise K\n"); exit(5);
        }
        int b = blocker(s, n, cand[ncand].V, 1);
        if (b != -2) { cs_set(acc, b); rtype[nr - 1] = b >= 0 ? 'O' : 'T'; rval[nr - 1] = b >= 0 ? (unsigned long long)b : 0; continue; }
        if (nw && w_forbidden(cand[ncand].V)) { rtype[nr - 1] = 'W'; rval[nr - 1] = (unsigned long long)last_w_side; continue; }
        if (learn && ng_forbidden(cand[ncand].V, acc)) {
            int g = last_forbid_g;
            if (ng_symj[g]) { rtype[nr - 1] = 'S'; rval[nr - 1] = 8ULL * ng_rec[g] + ng_symj[g]; }
            else { rtype[nr - 1] = 'N'; rval[nr - 1] = ng_rec[g]; }
            continue;
        }
        ncand++;
    }
    for (int j = 0; j < n; j++)
        if ((s[j].qx == px && s[j].qy == py) || (s[j].px == px && s[j].py == py)) cs_set(acc, s[j].own);
    if (ncand == 0) dead_cnt++;
    if (ncand > 0) {
        if (arena_top + (size_t)n + 16 > arena_cap) { fprintf(stderr, "FATAL: arena\n"); exit(3); }
        Seg *t = arena + arena_top;
        size_t base = arena_top;
        u64 *ccs = csbuf + (size_t)(depth + 1) * W;
        for (int c = 0; c < ncand; c++) {
            /* nogoods learned while earlier candidates were explored may forbid this one */
            if (c > 0 && learn && ng_forbidden(cand[c].V, acc)) {
                int g = last_forbid_g;
                if (ng_symj[g]) { rtype[cand[c].slot] = 'S'; rval[cand[c].slot] = 8ULL * ng_rec[g] + ng_symj[g]; }
                else { rtype[cand[c].slot] = 'N'; rval[cand[c].slot] = ng_rec[g]; }
                ng_stale++;
                continue;
            }
            memcpy(t, s, sizeof(Seg) * n);
            int m = n;
            place(t, &m, cand[c].V, cand[c].ed, depth);
            arena_top = base + (size_t)m + 16;
            if (arena_top + 64 > arena_cap) { fprintf(stderr, "FATAL: arena\n"); exit(3); }
            memcpy(sol[depth], cand[c].V, sizeof(cand[c].V));
            if (learn) ng_place(cand[c].V, depth);
            int r = solve(t, m, depth + 1);
            arena_top = base;
            if (r) return 1;
            if (aborted) return 0;
            if (learn) { ng_learn(ccs, depth, cs_rec[depth + 1]); ng_unplace(depth); }
            if (!cs_has(ccs, depth)) {
                memcpy(cs, ccs, sizeof(u64) * W);
                cs_rec[depth] = cs_rec[depth + 1];
                jumps++;
                return 0;
            }
            rtype[cand[c].slot] = 'N'; rval[cand[c].slot] = cs_rec[depth + 1];
            for (int k = 0; k < W; k++) acc[k] |= ccs[k];
        }
    }
    acc[depth >> 6] &= ~(1ULL << (depth & 63));
    memcpy(cs, acc, sizeof(u64) * W);
    cs_rec[depth] = cert_head(acc, depth);
    fputs(" P", cert); pr(cert, px); pr(cert, py); pr(cert, ux[bd]); pr(cert, uy[bd]);
    fprintf(cert, " C %d", nr);
    for (int i = 0; i < nr; i++) {
        if (rtype[i] == '?') { fprintf(stderr, "FATAL: candidate without a reason\n"); exit(3); }
        fprintf(cert, " %d %d %c %llu", rv[i], rch[i], rtype[i], rval[i]);
    }
    fputc('\n', cert);
    return 0;
}

static co rd(void) {
    char buf[64];
    if (scanf("%63s", buf) != 1) { fprintf(stderr, "FATAL: input\n"); exit(2); }
    const char *p = buf; int ng = 0;
    if (*p == '-') { ng = 1; p++; }
    u128 v = 0;
    for (; *p; p++) {
        if (*p < '0' || *p > '9') { fprintf(stderr, "FATAL: input\n"); exit(2); }
        v = v * 10 + (u128)(*p - '0');
    }
#ifndef WIDE
    if (v >> 62) { fprintf(stderr, "FATAL: number too large for 64-bit coordinates (use the WIDE build)\n"); exit(2); }
#else
    if (v >> 122) { fprintf(stderr, "FATAL: number too large for 128-bit coordinates\n"); exit(2); }
#endif
    return ng ? -(co)v : (co)v;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: w3e4_cbj CERTFILE [sym=1] < instance\n"); return 2; }
    for (int i = 2; i < argc; i++) if (!strcmp(argv[i], "sym=1")) use_sym = 1;
    D = (int)rd(); Sscale = rd(); nd = (int)rd();
    if (nd > MAXD) { fprintf(stderr, "FATAL: too many directions\n"); return 2; }
    for (int i = 0; i < nd; i++) {
        ux[i] = rd(); uy[i] = rd(); neg_[i] = (int)rd();
        for (int k = 0; k < 3; k++) rotp[i][k] = (int)rd();
        for (int k = 0; k < 3; k++) rotm[i][k] = (int)rd();
    }
    turn_ = malloc((size_t)nd * nd); angok_ = malloc((size_t)nd * nd);
    for (int i = 0; i < nd; i++) for (int j = 0; j < nd; j++) TURN(i, j) = (signed char)crs(ux[i], uy[i], ux[j], uy[j]);
    for (int i = 0; i < nd; i++) for (int j = 0; j < nd; j++) ANGOK(i, j) = (unsigned char)rd();
    for (int k = 0; k < 3; k++) side[k] = (i64)rd();
    Ntiles = (int)rd();
    int n0 = (int)rd();
    static Seg init[16];
    if (n0 > 16) return 2;
    for (int i = 0; i < n0; i++) { init[i].px = rd(); init[i].py = rd(); init[i].qx = rd(); init[i].qy = rd(); init[i].d = (int)rd(); init[i].own = -1; }
    wx = (i64)rd(); wy = (i64)rd();
    int rule_in = (int)rd(); (void)rd();
    learn = (int)rd() ? 1 : 0;
    (void)rd();
    int mb = (int)rd();
    if (mb >= 1 && mb <= 60) ng_maxsize = mb;
    time_limit = (double)rd(); node_limit = (u64)rd();
    rule = rule_in % 10; tie = (rule_in / 10) % 10; order = (rule_in / 100) % 10;
    nsym = (int)rd();
    if (nsym > 8) return 2;
    for (int i = 0; i < nsym; i++) {
        syms[i].j = (int)rd(); syms[i].kind = (int)rd();
        syms[i].ux = rd(); syms[i].uy = rd(); syms[i].tx = rd(); syms[i].ty = rd();
    }
    /* (a) fixed tiles and (b) prescribed side partitions */
    int nfix = (int)rd();
    if (nfix < 0 || nfix > Ntiles) { fprintf(stderr, "FATAL: nfix\n"); return 2; }
    static co fixV[MAXDEPTH][3][2]; static int fixE[MAXDEPTH][3];
    for (int i = 0; i < nfix; i++) {
        for (int v = 0; v < 3; v++) { fixV[i][v][0] = rd(); fixV[i][v][1] = rd(); }
        for (int e = 0; e < 3; e++) { fixE[i][e] = (int)rd(); if (fixE[i][e] < 0 || fixE[i][e] >= nd) { fprintf(stderr, "FATAL: fixed tile direction\n"); return 2; } }
    }
    nw = (int)rd();
    if (nw < 0 || nw > MAXW) { fprintf(stderr, "FATAL: nw\n"); return 2; }
    for (int s = 0; s < nw; s++) {
        int si = (int)rd(); w_side[s] = si;
        if (si < 0 || si >= n0) { fprintf(stderr, "FATAL: side index\n"); return 2; }
        w_ax[s] = init[si].px; w_ay[s] = init[si].py; w_bx[s] = init[si].qx; w_by[s] = init[si].qy; w_d[s] = init[si].d;
        w_nb[s] = (int)rd();
        if (w_nb[s] < 2 || w_nb[s] > MAXBRK) { fprintf(stderr, "FATAL: breakpoints\n"); return 2; }
        for (int j = 0; j < w_nb[s]; j++) {
            co x = rd(), y = rd();
            if (crs(w_bx[s] - w_ax[s], w_by[s] - w_ay[s], x - w_ax[s], y - w_ay[s]) != 0) { fprintf(stderr, "FATAL: breakpoint off the side\n"); return 2; }
            w_t[s][j] = lin(x, y, w_d[s]);
            if (j && w_t[s][j] <= w_t[s][j - 1]) { fprintf(stderr, "FATAL: breakpoints not increasing\n"); return 2; }
        }
    }
    if (nfix > 0 || nw > 0) use_sym = 0;
#ifdef WIDE
    use_sym = 0;
#endif
    if (Ntiles + 2 > MAXDEPTH) { fprintf(stderr, "FATAL: N too large\n"); return 2; }
    W = (Ntiles + 64) / 64;
    csbuf = calloc((size_t)(Ntiles + 3) * W, sizeof(u64));
    arena_cap = (size_t)1 << 22;
    arena = malloc(arena_cap * sizeof(Seg));
    sol = malloc(sizeof(*sol) * (Ntiles + 2));
    cert = fopen(argv[1], "w");
    if (!cert) { fprintf(stderr, "FATAL: cannot open certificate file\n"); return 2; }
    static char cbuf[1 << 20];
    setvbuf(cert, cbuf, _IOFBF, sizeof(cbuf));
    use_angle = getenv("W3E4_NOANGLE") ? 0 : 1;
    cs_rec = calloc((size_t)Ntiles + 3, sizeof(u64));
    fprintf(cert, "H %d", D); pr(cert, Sscale);
    fprintf(cert, " %lld %lld %lld %d", (long long)side[0], (long long)side[1], (long long)side[2], Ntiles);
    for (int i = 0; i < n0; i++) { pr(cert, init[i].px); pr(cert, init[i].py); }
    fputc('\n', cert);
    if (learn) ng_init(Ntiles);
    memcpy(arena, init, sizeof(Seg) * n0); arena_top = n0 + 16;
    int nreg = n0;
    for (int i = 0; i < nfix; i++) {
        co (*V)[2] = fixV[i];
        if (crs(V[1][0] - V[0][0], V[1][1] - V[0][1], V[2][0] - V[0][0], V[2][1] - V[0][1]) <= 0) { fprintf(stderr, "FATAL: fixed tile %d not ccw\n", i); return 4; }
        for (int e = 0; e < 3; e++) {
            int f = (e + 1) % 3, len = -1;
            for (int k = 0; k < 3; k++) if (V[e][0] + side[k] * ux[fixE[i][e]] == V[f][0] && V[e][1] + side[k] * uy[fixE[i][e]] == V[f][1]) len = k;
            if (len < 0) { fprintf(stderr, "FATAL: fixed tile %d edge %d inconsistent\n", i, e); return 4; }
        }
        int b = blocker(arena, nreg, V, 1);
        if (b != -2) { fprintf(stderr, "FATAL: fixed tile %d is blocked by %d (fixed set inconsistent?)\n", i, b); return 4; }
        place(arena, &nreg, V, fixE[i], i);
        memcpy(sol[i], V, sizeof(co) * 6);
        if (learn) ng_place(V, i);
    }
    arena_top = nreg + 16;
    t0 = clock();
    int r = solve(arena, nreg, nfix);
    double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
    if (!r && !aborted) {
        const u64 *rc = csbuf + (size_t)nfix * W;
        for (int d = nfix; d < 64 * W; d++) if (cs_has(rc, d)) { fprintf(stderr, "FATAL: root conflict set has a non-fixed tile\n"); return 3; }
        fprintf(cert, "FINAL %llu\n", (unsigned long long)cs_rec[nfix]);
    } else fprintf(cert, "INCOMPLETE\n");
    fclose(cert);
    if (r) {
        for (int d = 0; d < Ntiles; d++) {
            printf("TILE");
            for (int v = 0; v < 3; v++) { pr(stdout, sol[d][v][0]); pr(stdout, sol[d][v][1]); }
            printf("\n");
        }
    }
    printf("status %s\n", r ? "FOUND" : (aborted ? "TIMEOUT" : "NONE"));
    printf("nfix %d\n", nfix);
    printf("w_forbids %llu\n", (unsigned long long)w_forbids);
    printf("nodes %llu\n", (unsigned long long)nodes);
    printf("pruned %llu\n", (unsigned long long)prune_cnt);
    printf("dead %llu\n", (unsigned long long)dead_cnt);
    printf("jumps %llu\n", (unsigned long long)jumps);
    printf("nogoods %llu\n", (unsigned long long)ng_learned);
    printf("images %llu\n", (unsigned long long)ng_images);
    printf("ng_forbids %llu\n", (unsigned long long)ng_forbids);
    printf("stale %llu\n", (unsigned long long)ng_stale);
    printf("cert_records %llu\n", (unsigned long long)rec_n);
    printf("maxdepth %d\n", maxdepth_seen);
    printf("seconds %.3f\n", el);
    return 0;
}
