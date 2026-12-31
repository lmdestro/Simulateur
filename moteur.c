/* Rejoue une stratégie bougie par bougie, avec un ordre d'entrée placé à l'avance. Gains en fraction du prix, coûts déduits. */
#include <math.h>
#define TRAVERSE 0.0001     /* un ordre placé n'est servi que si le prix le dépasse nettement : on est dernier de la file */
int rejouer(int n, const double *o, const double *h, const double *l, const double *c,
            const float *f, double seuil, int sens, const float *tend, double tmin, const float *vol, double vmin,
            const float *conf, double cmin, const float *sortie, double smin,
            double st, double ob, double su, double act, int dur, double cout, double cout_place, double surcout, double recul, int attente, double liq,
            int debut, int rythme, int maxi, int *quand, double *gain, double *mieux, int *raison, int *signal)
{
    int k = 0, t = debut;
    while (t < n - 3 && k < maxi) {
        if ((t - debut) % rythme) { t += rythme - (t - debut) % rythme; continue; }   /* recherche d'ouverture aux heures d'analyse seulement */
        float x = f[t];
        int cote = x >= seuil ? 1 : (x <= -seuil ? -1 : 0);
        if (!cote) { t++; continue; }
        cote *= sens;
        if ((tend && !(tend[t] * cote >= tmin)) || (vol && !(vol[t] >= vmin)) || (conf && !(conf[t] * cote >= cmin))) { t++; continue; }
        int tout_de_suite = recul < 0;                            /* entrée immédiate : plus chère, mais toujours servie */
        double p = tout_de_suite ? o[t + 1] : c[t] * (1 - cote * recul), som = 0, g = 0;
        int e = t + 1, i, r = 3, bout = t + attente < n - 2 ? t + attente : n - 2;
        while (!tout_de_suite && e <= bout && !(cote > 0 ? l[e] < p * (1 - TRAVERSE) : h[e] > p * (1 + TRAVERSE))) e++;
        if (e > bout) { t++; continue; }                          /* jamais servi : ordre annulé, aucun frais */
        int fin = e + dur < n ? e + dur : n - 1;
        for (i = e; i < fin; i++) {
            double haut = (cote > 0 ? h[i] / p - 1 : 1 - l[i] / p), bas = (cote > 0 ? l[i] / p - 1 : 1 - h[i] / p);
            double ouv = i == e ? 0 : (o[i] / p - 1) * cote, niv = -st;
            r = 0;
            if (som >= su + act && som - su > niv) { niv = som - su; r = 1; }
            if (bas <= niv) { g = ouv < niv ? ouv : niv; break; }
            r = 3;
            if (i == e && !tout_de_suite) continue;                                 /* minute d'entrée : le plus haut a pu venir avant l'achat, on ne le compte pas */
            if (haut >= ob + TRAVERSE) { g = ob; r = 2; break; }
            if (haut > som) som = haut;
            if (sortie && i + 1 < n && sortie[i] * cote <= -smin) { r = 5; i++; break; }
        }
        if (r == 3 || r == 5) g = (o[i] / p - 1) * cote;
        g -= (r == 2 ? cout_place : cout) + (tout_de_suite ? surcout : 0) + (r <= 1 ? 0.0001 : 0) + (i - e) * 0.0001 / 2880;
        if (g > 0) g *= 0.98;                                     /* part de la plateforme sur les gains */
        if (g <= -liq) { g = -liq; r = 4; }
        quand[k] = e; gain[k] = g; mieux[k] = som; raison[k] = r; signal[k] = t; k++;
        t = i + 1;
    }
    return k;
}
void moyenne_expo(int n, const double *x, double a, double *r)
{
    double v = x[0];
    for (int i = 0; i < n; i++) { v += a * (x[i] - v); r[i] = v; }
}
