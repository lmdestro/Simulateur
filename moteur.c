/* Rejoue une stratégie minute par minute. Gains en fraction du prix, coûts déduits. */
#include <math.h>
int rejouer(int n, const double *o, const double *h, const double *l, const double *c,
            const float *f, double seuil, int sens, const float *tend, double tmin, const float *vol, double vmin,
            const float *conf, double cmin, const float *sortie, double smin,
            double st, double ob, double su, double act, int dur, double cout, double liq,
            int debut, int rythme, int retard, int maxi, int *quand, double *gain, double *mieux, int *raison)
{
    int k = 0, t = debut;
    while (t < n - retard - 2 && k < maxi) {
        if ((debut - t) % rythme) { t += rythme - (t - debut) % rythme; continue; }   /* il ne cherche une ouverture qu'aux heures d'analyse */
        float x = f[t];
        int cote = x >= seuil ? 1 : (x <= -seuil ? -1 : 0);
        if (!cote) { t++; continue; }
        cote *= sens;
        if ((tend && !(tend[t] * cote >= tmin)) || (vol && !(vol[t] >= vmin)) || (conf && !(conf[t] * cote >= cmin))) { t++; continue; }
        int e = t + retard, i, fin = e + dur < n ? e + dur : n - 1, r = 3;
        double p = o[e], som = 0, g = 0;
        for (i = e; i < fin; i++) {
            double ouv = (o[i] / p - 1) * cote;
            double haut = (cote > 0 ? h[i] / p - 1 : 1 - l[i] / p), bas = (cote > 0 ? l[i] / p - 1 : 1 - h[i] / p);
            double niv = -st; r = 0;                               /* stop */
            if (som >= su + act && som - su > niv) { niv = som - su; r = 1; }   /* suiveur */
            if (bas <= niv) { g = ouv < niv ? ouv : niv; break; }
            if (haut >= ob) { g = ob; r = 2; break; }               /* objectif */
            if (haut > som) som = haut;
            r = 3;
            if (sortie && i > e && i + 1 < n && sortie[i] * cote <= -smin) { r = 5; i++; break; }   /* le marché se retourne */
        }
        if (r == 3 || r == 5) g = (o[i] / p - 1) * cote;                     /* durée */
        g -= cout + (r <= 1 ? 0.0001 : 0) + (i - e) * 0.0001 / 480;   /* stop moins bien exécuté, financement 0,01 % par 8 h */
        if (g <= -liq) { g = -liq; r = 4; }
        quand[k] = e; gain[k] = g; mieux[k] = som; raison[k] = r; k++;
        t = i + 1;
    }
    return k;
}
void moyenne_expo(int n, const double *x, double a, double *r)
{
    double v = x[0];
    for (int i = 0; i < n; i++) { v += a * (x[i] - v); r[i] = v; }
}
