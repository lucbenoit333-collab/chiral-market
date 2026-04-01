Structure du dépôt
text
chiral-market/
├── README.md
├── article.md
├── chiral_market/
│   ├── __init__.py
│   ├── data.py
│   ├── features.py
│   ├── pca_regime.py
│   └── alert.py
├── examples/
│   ├── example_sp500.py
│   └── example_sp500.ipynb
├── tests/
│   └── test_features.py
├── requirements.txt
├── setup.py
└── LICENSE
Fichiers
README.md
markdown
# Modèle chiral stochastique pour l’analyse syntaxique des marchés

Ce dépôt implémente le modèle présenté dans l’article *« Un modèle chiral stochastique pour l’analyse syntaxique des marchés : attracteurs profonds, réduction d’entropie et dynamique à deux couches »* (Luc Benoît, Université du Québec à Trois-Rivières).

## Description

Le modèle analyse les marchés financiers en distinguant une **couche de surface** (rapide, bruitée) et une **couche profonde** (lente, corrélée). Le couplage entre ces couches est assuré par une **chiralité antisymétrique** qui oriente la dynamique et permet de détecter les régimes de marché (hausse, baisse, turbulence) ainsi que les transitions critiques. Le bruit joue un rôle dual : d’abord exploratoire, puis stabilisateur.

Ce dépôt fournit :
- Un package Python modulaire (`chiral_market`) implémentant les calculs de base.
- Un script d’exemple sur les données du S&P 500.
- Un notebook Jupyter avec des graphiques interactifs.
- Une version texte de l’article (`article.md`).

## Installation

```bash
git clone https://github.com/votre-utilisateur/chiral-market.git
cd chiral-market
pip install -e .
Les dépendances sont listées dans requirements.txt (pandas, numpy, scikit-learn, yfinance, matplotlib, jupyter).

Utilisation rapide
python
from chiral_market.data import fetch_data
from chiral_market.features import compute_features, chirality_and_delta
from chiral_market.pca_regime import project_pca, detect_regimes
import pandas as pd

df = fetch_data('SPY', '2020-01-01', '2025-01-01')
df = compute_features(df)
df = chirality_and_delta(df)
proj, _ = project_pca(df)
df = pd.concat([df, proj], axis=1)
df, _ = detect_regimes(df)

print(df[['chirality', 'delta', 'regime']].tail())
Pour générer les graphiques de l’article, exécutez python examples/example_sp500.py ou ouvrez examples/example_sp500.ipynb.

Référence
Benoît, L. (2025). Un modèle chiral stochastique pour l’analyse syntaxique des marchés : attracteurs profonds, réduction d’entropie et dynamique à deux couches. [Prépublication / article à paraître].

Licence
MIT

text

---

### article.md

```markdown
# Un modèle chiral stochastique pour l’analyse syntaxique des marchés : attracteurs profonds, réduction d’entropie et dynamique à deux couches

**Auteur :** Luc Benoît  
**Université du Québec à Trois-Rivières**  
**Email :** luc.benoit@uqtr.ca

## Résumé

Cet article présente un modèle stochastique chiral inscrit dans un cadre syntaxique général pour l’analyse de la structure profonde des marchés financiers. Le modèle repose sur une architecture à deux couches distinguant une surface rapide et bruitée d’une profondeur lente et corrélée, reliées par un couplage antisymétrique générant une dynamique orientée. La projection de cet espace d’état dans une variété réduite met en évidence des attracteurs empiriques correspondant à des régimes de marché, tandis qu’une fonction chirale linéaire permet d’identifier les transitions et d’extraire des signatures directionnelles latentes. Le bruit joue un rôle dual : il favorise d’abord l’exploration et l’émergence d’asymétries structurelles, puis doit être réduit pour stabiliser la synchronisation entre les couches et consolider les régimes. Appliqué à des données réelles, le modèle révèle des phases stables, des zones de turbulence et des changements de régime que les approches linéaires classiques ne détectent pas. Une comparaison avec l’algorithme d’optimisation ALADIN souligne la distinction conceptuelle entre les systèmes dynamiques révélateurs de structure et les cadres déterministes orientés vers la résolution, et propose un couplage hybride pour une analyse décisionnelle. Le modèle proposé offre ainsi une perspective syntaxique nouvelle, où l’intelligibilité émerge de l’interaction entre fluctuation, chiralité et réduction d’entropie.

**Mots‑clés :** modèle chiral stochastique; syntaxique; attracteurs profonds; réduction d’entropie; dynamique à deux couches; chiralité antisymétrique; marchés financiers; régimes de marché; transitions critiques; systèmes complexes; p‑bits; couplage surface‑profondeur; analyse de régime; finance quantitative.

## 1. Introduction

La syntaxique propose une vision unifiée des systèmes complexes : les phénomènes observables ne constituent que la projection d’une structure profonde organisée par des invariants, des chiralités et des dynamiques d’entropie. Les marchés financiers offrent un terrain privilégié pour cette approche, car ils manifestent simultanément des fluctuations rapides, des corrélations profondes, des transitions abruptes, des régimes stables et des comportements chaotiques.

Les modèles linéaires traditionnels capturent certaines propriétés statistiques, mais demeurent incapables de représenter la structure profonde du marché. Ils ne détectent ni les transitions de régime, ni les ruptures de corrélation, ni les attracteurs dynamiques. À l’opposé, les approches d’optimisation déterministe comme ALADIN (Augmented Lagrangian Alternating Direction Inexact Newton) visent à résoudre des problèmes sous contraintes de manière distribuée, mais ne fournissent pas d’interprétation structurelle du marché. Le présent modèle se situe en amont de telles optimisations : il révèle les régimes dans lesquels une optimisation peut ensuite être appliquée de manière adaptative.

Le modèle chiral stochastique proposé ici s’inscrit dans la continuité du cadre syntaxique : il distingue une structure de surface et une structure profonde, les couple par une chiralité antisymétrique, et mobilise la réduction d’entropie comme mécanisme d’émergence d’intelligibilité.

## 2. Structure syntaxique du système

### 2.1. La couche de surface (A)

La couche A regroupe les variables rapides, instables et directement observables : rendements journaliers, volumes, volatilité instantanée, microstructure. Dans le cadre syntaxique, A constitue un champ de phénomènes à haute entropie, dominé par le bruit, les fluctuations locales et les instabilités de court terme.

### 2.2. La couche profonde (B)

La couche B rassemble les variables lentes et structurantes : volatilité roulante, corrélations sectorielles, volatilité implicite, signaux macroéconomiques. Dans ce même cadre, B forme un champ d’invariants où les relations se stabilisent, où les corrélations se réorganisent et où les attracteurs émergent.

### 2.3. Le couplage antisymétrique A ↔ B

La dynamique globale du système résulte de l’interaction entre la surface et la profondeur. Cette interaction est assurée par une chiralité antisymétrique, qui impose une dissymétrie fondamentale entre les deux couches et oriente l’évolution du système. Le couplage A ↔ B constitue un opérateur directionnel qui organise la circulation de l’information, module l’entropie et conditionne l’émergence des régimes.

## 3. Chiralité syntaxique

La chiralité constitue un invariant syntaxique majeur : elle encode une orientation, une asymétrie irréductible dans la dynamique du système. Dans ce modèle, elle est définie par une forme linéaire antisymétrique appliquée à la différence entre les couches A et B. Cette fonction chirale change de signe lors d’une transition de régime, demeure stable au sein d’un attracteur profond et oscille dans les zones de turbulence. Elle agit comme un gradient d’intelligibilité révélant la direction profonde imposée par B à A.

## 4. Attracteurs syntaxiques

Dans la syntaxique, un attracteur correspond à un régime d’intelligibilité : une région de l’espace profond où les corrélations se stabilisent, l’entropie diminue, la chiralité devient cohérente et la dynamique se simplifie. Les marchés financiers présentent typiquement deux attracteurs principaux : un attracteur haussier associé à une structure expansive, et un attracteur baissier associé à une structure contractive. La trajectoire du marché dans l’espace réduit (obtenue par réduction dimensionnelle) forme un attracteur empirique révélant ces régimes.

## 5. Rôle syntaxique du bruit

### 5.1. Phase d’exploration

Le bruit joue d’abord un rôle constructif : il permet d’explorer l’espace syntaxique, de révéler les corrélations profondes, d’activer la chiralité et de faciliter les transitions entre attracteurs.

### 5.2. Phase de stabilisation

Une fois l’attracteur profond identifié, le bruit devient un obstacle. La structure doit réduire son entropie, la chiralité doit se stabiliser et la synchronisation entre A et B doit s’établir.

### 5.3. Interprétation syntaxique

La syntaxique voit dans cette dualité une manifestation du principe : *« L’intelligibilité émerge de la tension entre fluctuation et stabilisation. »*

## 6. Réduction d’entropie et émergence d’intelligibilité

La réduction d’entropie constitue un invariant syntaxique fondamental. Elle correspond au passage d’un état chaotique à un état structuré, médié par une transition chirale. Lorsque la fonction chirale se stabilise, la structure profonde impose son orientation à la surface : c’est l’émergence d’un régime syntaxique.

## 7. Calculs syntaxiques significatifs

Cette section explicite les variables et les opérateurs utilisés dans l’implémentation du modèle.

### 7.1. Variables de surface (couche A)

Les variables de surface sont directement observables et à haute fréquence :

$$R_t = \frac{P_t - P_{t-1}}{P_{t-1}}$$

$$LV_t = \ln(V_t), \quad \widetilde{LV}_t = \frac{LV_t - \overline{LV}}{\sigma_{LV}}$$

où $V_t$ est le volume échangé, $\overline{LV}$ et $\sigma_{LV}$ sont estimés sur une fenêtre historique (par exemple 252 jours). L’état de surface est alors :

$$A(t) = (R_t, \widetilde{LV}_t)$$

### 7.2. Variables de profondeur (couche B)

Les variables profondes intègrent une mémoire plus longue :

$$\sigma_t^{\text{roll}} = \operatorname{std}(R_{t-W+1}, \ldots, R_t)$$

$$\rho_t^{\text{roll}} = \operatorname{corr}(R_{t-W+1}, \ldots, R_t;\; M_{t-W+1}, \ldots, M_t)$$

avec $W$ la largeur de la fenêtre (par exemple 20 jours) et $M_t$ le rendement de l’indice de référence (S&P 500). L’état profond s’écrit :

$$B(t) = (\sigma_t^{\text{roll}}, \rho_t^{\text{roll}})$$

### 7.3. Espace syntaxique et projection

L’espace syntaxique complet est la concaténation : $S(t) = (A(t), B(t)) \in \mathbb{R}^4$. Pour visualiser la dynamique et extraire les attracteurs, on projette cet espace via une analyse en composantes principales (PCA) :

$$R(t) = \mathcal{T}(S(t))$$

où $\mathcal{T}$ est l’opérateur de réduction dimensionnelle. Les deux premières composantes principales suffisent généralement à distinguer les régimes.

### 7.4. Fonction chirale

On définit quatre différences élémentaires :

$$D_1(t) = R_t - \sigma_t^{\text{roll}},\quad D_2(t) = \widetilde{LV}_t - \rho_t^{\text{roll}},\quad D_3(t) = -D_1(t),\quad D_4(t) = -D_2(t)$$

On associe un vecteur de poids $\mathbf{w} = (+1, -1, -1, +1)$. La fonction chirale linéaire est :

$$L(t) = w_1D_1 + w_2D_2 + w_3D_3 + w_4D_4 = 2\bigl(R_t - \sigma_t^{\text{roll}} - (\widetilde{LV}_t - \rho_t^{\text{roll}})\bigr)$$

*Justification des poids :* les signes sont choisis pour que $L(t)$ soit positive dans les configurations typiquement haussières (rendement élevé, volatilité faible, corrélation forte) et négative dans les configurations baissières. Ainsi, un excès de rendement par rapport à la volatilité roulante ($D_1>0$) contribue positivement avec $w_1=+1$ ; un excès de volatilité normalisée par rapport à la corrélation ($D_2>0$) est interprété comme une hausse du bruit relatif et contribue négativement avec $w_2=-1$.

### 7.5. Écart surface‑profondeur

Pour quantifier l’alignement entre les deux couches, on introduit une mesure d’écart euclidien :

$$\Delta(t) = \sqrt{(R_t - \sigma_t^{\text{roll}})^2 + (\widetilde{LV}_t - \rho_t^{\text{roll}})^2}$$

Une valeur faible de $\Delta(t)$ indique que la surface est proche de la profondeur, reflétant une bonne cohérence du système. Dans le texte, cette quantité est appelée *synchronisation syntaxique*.

## 8. Application empirique : S&P 500

L’application du modèle aux données journalières du S&P 500 montre que la trajectoire projetée dans l’espace réduit forme un attracteur à deux lobes correspondant aux phases haussières et baissières. La fonction chirale détecte les transitions : valeurs proches de zéro en période d’incertitude, plateaux en régime stable, oscillations rapides en turbulence. Le modèle révèle ainsi la structure profonde du marché.

## 9. Comparaison syntaxique avec ALADIN et couplage hybride

ALADIN (Krause et al., 2016) est un algorithme d’optimisation déterministe distribué, conçu pour résoudre des problèmes de grande taille avec des contraintes couplées. Il alterne entre résolutions de sous‑problèmes locaux et une coordination globale via un multiplicateur de Lagrange augmenté. Son objectif est la résolution, non l’interprétation.

Le modèle chiral stochastique poursuit une finalité différente : il s’agit d’un système dynamique non linéaire qui exploite le bruit pour explorer l’espace des états, détecte des régimes cohérents (attracteurs) via une fonction chirale, et formalise la réduction d’entropie comme mécanisme d’émergence d’intelligibilité. Là où ALADIN cherche à éliminer le bruit pour atteindre une solution précise, le modèle chiral reconnaît au bruit un rôle dual.

Ces deux approches sont orthogonales et potentiellement complémentaires :

- Le modèle chiral peut être utilisé pour caractériser le régime du système (attracteur haussier, baissier, zone de turbulence) et en extraire des signaux de transition.
- Une fois le régime identifié, ALADIN peut être déclenché pour résoudre un problème d’optimisation adapté à ce régime (allocation d’actifs, calibrage de paramètres, exécution optimale).
- Réciproquement, ALADIN peut servir à calibrer les hyperparamètres du modèle chiral (poids $w$, fenêtre $W$, seuils) en minimisant une fonction de coût qui récompense la séparation nette des régimes ou la précision des transitions.

## 10. Synthèse comparative

| **Aspect** | **Modèle chiral stochastique** | **ALADIN** |
|------------|--------------------------------|------------|
| **Nature** | Système dynamique non linéaire, stochastique | Algorithme d’optimisation déterministe distribué |
| **Objectif principal** | Détection de régimes, transitions, attracteurs | Recherche d’une solution optimale sous contraintes |
| **Rôle du bruit** | Ressource (exploration) puis obstacle (stabilisation) | Perturbation à éliminer pour la convergence |
| **Sortie** | Trajectoire réduite, attracteurs, chiralité $L(t)$, écart $\Delta(t)$ | Solution optimale et multiplicateurs de Lagrange |
| **Chiralité** | Centrale : mesure l’asymétrie structurelle | Absente |
| **Entropie** | Variable dynamique, liée à l’émergence de régimes | Non prise en compte |
| **Domaine idéal** | Analyse de structure, marchés, systèmes complexes | Optimisation distribuée, réseaux, ingénierie |

## 11. Limites et perspectives

Le modèle dépend du choix des variables $A$ et $B$. La réduction dimensionnelle pourrait être non linéaire (autoencodeurs, UMAP). La chiralité pourrait être généralisée (formes non linéaires). L’intégration de signaux macroéconomiques renforcerait la profondeur.

Un couplage concret avec ALADIN constitue une perspective privilégiée : le modèle chiral pourrait fonctionner comme un module d’analyse de régime en amont, fournissant à ALADIN des contraintes adaptatives (interdiction de positions courtes en phase baissière, tolérance au risque modulée selon la chiralité) ou déclenchant l’optimisation seulement dans des fenêtres temporelles où la structure profonde est stable. Réciproquement, ALADIN pourrait être utilisé pour optimiser les hyperparamètres du modèle chiral en résolvant un problème de calibration sous contraintes de cohérence dynamique. Une telle architecture hybride – analyse syntaxique suivie d’optimisation conditionnelle – ouvrirait la voie à des systèmes de décision plus robustes.

Par ailleurs, une extension vers des tenseurs syntaxiques ou des architectures p‑bits matérielles permettrait une formalisation computationnelle plus profonde.

## 12. Conclusion

Le modèle chiral stochastique constitue une extension syntaxique puissante pour analyser les marchés financiers. Il révèle des attracteurs, détecte des transitions, extrait une orientation profonde et formalise la réduction d’entropie comme mécanisme d’émergence d’intelligibilité. La complémentarité avec des outils d’optimisation comme ALADIN illustre la possibilité de coupler intelligibilité structurelle et résolution performante, ouvrant des perspectives pour des systèmes hybrides d’aide à la décision en environnement complexe. Il s’inscrit pleinement dans la vision syntaxique : la réalité observable est la projection d’une structure profonde corrélée, chirale et orientée.

## Références

- Krause, T., Engelmann, A., & Ulbig, A. (2016). A distributed optimization framework for large-scale power systems using ALADIN. *IEEE Transactions on Power Systems*, 31(5), 3984–3995.
- Abarbanel, H. D. I. (1996). *Analysis of Observed Chaotic Data*. Springer.
- Albert, R., & Barabási, A.-L. (2002). Statistical mechanics of complex networks. *Reviews of Modern Physics*, 74(1), 47–97.
- Cover, T. M., & Thomas, J. A. (2006). *Elements of Information Theory*. Wiley.
- Kloeden, P. E., & Rasmussen, M. (2011). *Nonautonomous Dynamical Systems*. American Mathematical Society.
- Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal*, 27, 379–423.
chiral_market/init.py
python
"""Chiral market analysis package."""
from .data import fetch_data
from .features import compute_features, chirality_and_delta
from .pca_regime import project_pca, detect_regimes
from .alert import check_transition, send_alert

__all__ = [
    'fetch_data',
    'compute_features',
    'chirality_and_delta',
    'project_pca',
    'detect_regimes',
    'check_transition',
    'send_alert',
]
chiral_market/data.py
python
import yfinance as yf
import pandas as pd

def fetch_data(ticker, start, end, market_ticker='^GSPC'):
    """
    Télécharge les données de prix et de volume pour un ticker et son marché de référence.

    Parameters
    ----------
    ticker : str
        Symbole de l'actif (ex: 'SPY').
    start : str
        Date de début (format 'YYYY-MM-DD').
    end : str
        Date de fin (format 'YYYY-MM-DD').
    market_ticker : str, optional
        Symbole de l'indice de marché (défaut '^GSPC' pour S&P500).

    Returns
    -------
    pd.DataFrame
        DataFrame avec les colonnes 'Open', 'High', 'Low', 'Close', 'Volume',
        et 'market_return' (rendement du marché de référence).
    """
    data = yf.download(ticker, start=start, end=end, progress=False)
    market = yf.download(market_ticker, start=start, end=end, progress=False)
    data['market_return'] = market['Close'].pct_change()
    return data
chiral_market/features.py
python
import numpy as np
import pandas as pd

def compute_features(df, window_roll=20, window_norm=252):
    """
    Ajoute les colonnes nécessaires au modèle : rendement, log-volatilité normalisée,
    volatilité roulante, corrélation roulante.

    Parameters
    ----------
    df : pd.DataFrame
        Doit contenir les colonnes 'Close', 'Volume', 'market_return'.
    window_roll : int, optional
        Fenêtre pour les calculs roulants (défaut 20).
    window_norm : int, optional
        Fenêtre pour normaliser la log-volatilité (défaut 252).

    Returns
    -------
    pd.DataFrame
        DataFrame original enrichi des nouvelles colonnes.
    """
    df = df.copy()
    df['return'] = df['Close'].pct_change()
    df['log_vol'] = np.log(df['Volume'])
    df['log_vol_norm'] = (df['log_vol'] - df['log_vol'].rolling(window_norm).mean()) / df['log_vol'].rolling(window_norm).std()
    df['roll_vol'] = df['return'].rolling(window_roll).std()
    df['roll_corr'] = df['return'].rolling(window_roll).corr(df['market_return'])
    return df

def chirality_and_delta(df):
    """
    Calcule la chiralité L(t) et l'écart Δ(t) à partir des colonnes existantes.

    Parameters
    ----------
    df : pd.DataFrame
        Doit contenir les colonnes 'return', 'roll_vol', 'log_vol_norm', 'roll_corr'.

    Returns
    -------
    pd.DataFrame
        DataFrame avec colonnes 'chirality' et 'delta' ajoutées.
    """
    df = df.copy()
    D1 = df['return'] - df['roll_vol']
    D2 = df['log_vol_norm'] - df['roll_corr']
    df['chirality'] = 2 * (D1 - D2)
    df['delta'] = np.sqrt(D1**2 + D2**2)
    return df
chiral_market/pca_regime.py
python
import pandas as pd
from sklearn.decomposition import IncrementalPCA
from sklearn.cluster import KMeans

def project_pca(df, n_components=2):
    """
    Applique une PCA incrémentale sur l'espace syntaxique S(t) = [return, log_vol_norm, roll_vol, roll_corr].

    Parameters
    ----------
    df : pd.DataFrame
        Doit contenir les colonnes 'return', 'log_vol_norm', 'roll_vol', 'roll_corr'.
    n_components : int, optional
        Nombre de composantes principales à conserver (défaut 2).

    Returns
    -------
    pd.DataFrame
        DataFrame avec les colonnes 'pc1', 'pc2', ... (index aligné sur les lignes sans NaN).
    sklearn.decomposition.IncrementalPCA
        L'objet PCA ajusté.
    """
    features = ['return', 'log_vol_norm', 'roll_vol', 'roll_corr']
    S = df[features].dropna()
    pca = IncrementalPCA(n_components=n_components)
    pca.partial_fit(S)
    proj = pca.transform(S)
    df_proj = pd.DataFrame(proj, index=S.index, columns=[f'pc{i+1}' for i in range(n_components)])
    return df_proj, pca

def detect_regimes(df, n_clusters=3):
    """
    Clusterisation des états pour identifier les régimes.

    Parameters
    ----------
    df : pd.DataFrame
        Doit contenir les colonnes 'pc1', 'pc2', 'chirality'.
    n_clusters : int, optional
        Nombre de régimes (défaut 3).

    Returns
    -------
    pd.DataFrame
        DataFrame original avec colonne 'regime' ajoutée.
    sklearn.cluster.KMeans
        L'objet KMeans ajusté.
    """
    features = ['pc1', 'pc2', 'chirality']
    valid = df[features].dropna()
    kmeans = KMeans(n_clusters=n_clusters, random_state=0)
    labels = kmeans.fit_predict(valid)
    df = df.copy()
    df.loc[valid.index, 'regime'] = labels
    return df, kmeans
chiral_market/alert.py
python
def check_transition(df, column='regime'):
    """
    Détecte un changement de régime entre la dernière et l'avant-dernière valeur.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame contenant la colonne 'column'.
    column : str, optional
        Nom de la colonne à surveiller (défaut 'regime').

    Returns
    -------
    bool
        True si la valeur a changé.
    """
    if len(df) < 2:
        return False
    return df[column].iloc[-1] != df[column].iloc[-2]

def send_alert(message, method='print'):
    """
    Placeholder pour l'envoi d'alerte (print, email, webhook).

    Parameters
    ----------
    message : str
        Message d'alerte.
    method : str, optional
        Méthode d'envoi ('print', 'email', 'webhook'). Par défaut 'print'.
    """
    if method == 'print':
        print(f"ALERTE: {message}")
    # Autres méthodes à implémenter selon besoins
examples/example_sp500.py
python
import matplotlib.pyplot as plt
import pandas as pd
from chiral_market.data import fetch_data
from chiral_market.features import compute_features, chirality_and_delta
from chiral_market.pca_regime import project_pca, detect_regimes

# Paramètres
ticker = 'SPY'
start = '2020-01-01'
end = '2025-01-01'
window_roll = 20
window_norm = 252

# 1. Récupération
print("Téléchargement des données...")
df = fetch_data(ticker, start, end)
print("Données téléchargées.")

# 2. Calcul des features
df = compute_features(df, window_roll, window_norm)
df = chirality_and_delta(df)

# 3. PCA
proj, pca = project_pca(df, n_components=2)
df = pd.concat([df, proj], axis=1)

# 4. Détection de régimes
df, kmeans = detect_regimes(df, n_clusters=3)

# Supprimer les NaN initiaux
df_clean = df.dropna()

# --- Figure 1 : Attracteur dans l'espace réduit ---
plt.figure(figsize=(8, 6))
scatter = plt.scatter(df_clean['pc1'], df_clean['pc2'], c=df_clean['regime'], cmap='viridis', s=5, alpha=0.6)
plt.colorbar(scatter, label='Régime')
plt.title('Attracteur empirique du S&P 500 (projection PCA)')
plt.xlabel('PC1')
plt.ylabel('PC2')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('attractor_sp500.png', dpi=150)
plt.show()

# --- Figure 2 : Chiralité et delta au cours du temps ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
ax1.plot(df_clean.index, df_clean['chirality'], color='blue', linewidth=1)
ax1.axhline(y=0, color='black', linestyle='--', linewidth=0.8)
ax1.set_ylabel('Chiralité L(t)')
ax1.set_title('Évolution de la chiralité')
ax1.grid(alpha=0.3)

ax2.plot(df_clean.index, df_clean['delta'], color='red', linewidth=1)
ax2.set_ylabel('Écart Δ(t)')
ax2.set_xlabel('Date')
ax2.set_title('Synchronisation syntaxique (écart surface-profondeur)')
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig('chirality_delta_sp500.png', dpi=150)
plt.show()

# --- Figure 3 : Chiralité avec régimes colorés ---
plt.figure(figsize=(12, 4))
colors = ['green', 'red', 'orange']  # ex: haussier, baissier, turbulence
for regime in sorted(df_clean['regime'].unique()):
    subset = df_clean[df_clean['regime'] == regime]
    plt.plot(subset.index, subset['chirality'], color=colors[regime], linewidth=0.8, label=f'Régime {regime}')
plt.axhline(y=0, color='black', linestyle='--', linewidth=0.8)
plt.legend()
plt.title('Chiralité colorée par régime')
plt.ylabel('L(t)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('chirality_by_regime.png', dpi=150)
plt.show()
examples/example_sp500.ipynb
Ce notebook est un fichier JSON. Je vais en donner le contenu sous forme de texte, que vous pouvez enregistrer avec l'extension .ipynb. Il contient les mêmes étapes que le script, avec des cellules de texte explicatives.

json
{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Analyse syntaxique du S&P 500 avec le modèle chiral stochastique\n",
    "\n",
    "Ce notebook illustre l'application du modèle aux données journalières du S&P 500.\n",
    "Il génère les figures d'attracteur, de chiralité et d'écart."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "import pandas as pd\n",
    "from chiral_market.data import fetch_data\n",
    "from chiral_market.features import compute_features, chirality_and_delta\n",
    "from chiral_market.pca_regime import project_pca, detect_regimes\n",
    "\n",
    "# Paramètres\n",
    "ticker = 'SPY'\n",
    "start = '2020-01-01'\n",
    "end = '2025-01-01'\n",
    "window_roll = 20\n",
    "window_norm = 252\n",
    "\n",
    "# Récupération\n",
    "print(\"Téléchargement des données...\")\n",
    "df = fetch_data(ticker, start, end)\n",
    "print(\"Données téléchargées.\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Calcul des features\n",
    "df = compute_features(df, window_roll, window_norm)\n",
    "df = chirality_and_delta(df)\n",
    "\n",
    "# PCA\n",
    "proj, pca = project_pca(df, n_components=2)\n",
    "df = pd.concat([df, proj], axis=1)\n",
    "\n",
    "# Détection de régimes\n",
    "df, kmeans = detect_regimes(df, n_clusters=3)\n",
    "\n",
    "# Nettoyage\n",
    "df_clean = df.dropna()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Figure 1 : Attracteur\n",
    "plt.figure(figsize=(8, 6))\n",
    "scatter = plt.scatter(df_clean['pc1'], df_clean['pc2'], c=df_clean['regime'], cmap='viridis', s=5, alpha=0.6)\n",
    "plt.colorbar(scatter, label='Régime')\n",
    "plt.title('Attracteur empirique du S&P 500 (projection PCA)')\n",
    "plt.xlabel('PC1')\n",
    "plt.ylabel('PC2')\n",
    "plt.grid(alpha=0.3)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Figure 2 : Chiralité et delta\n",
    "fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)\n",
    "ax1.plot(df_clean.index, df_clean['chirality'], color='blue', linewidth=1)\n",
    "ax1.axhline(y=0, color='black', linestyle='--', linewidth=0.8)\n",
    "ax1.set_ylabel('Chiralité L(t)')\n",
    "ax1.set_title('Évolution de la chiralité')\n",
    "ax1.grid(alpha=0.3)\n",
    "\n",
    "ax2.plot(df_clean.index, df_clean['delta'], color='red', linewidth=1)\n",
    "ax2.set_ylabel('Écart Δ(t)')\n",
    "ax2.set_xlabel('Date')\n",
    "ax2.set_title('Synchronisation syntaxique (écart surface-profondeur)')\n",
    "ax2.grid(alpha=0.3)\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Figure 3 : Chiralité colorée par régime\n",
    "plt.figure(figsize=(12, 4))\n",
    "colors = ['green', 'red', 'orange']\n",
    "for regime in sorted(df_clean['regime'].unique()):\n",
    "    subset = df_clean[df_clean['regime'] == regime]\n",
    "    plt.plot(subset.index, subset['chirality'], color=colors[regime], linewidth=0.8, label=f'Régime {regime}')\n",
    "plt.axhline(y=0, color='black', linestyle='--', linewidth=0.8)\n",
    "plt.legend()\n",
    "plt.title('Chiralité colorée par régime')\n",
    "plt.ylabel('L(t)')\n",
    "plt.grid(alpha=0.3)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   }
  ]
 }
tests/test_features.py
python
import pandas as pd
import numpy as np
from chiral_market.features import compute_features, chirality_and_delta

def test_compute_features():
    # Créer un petit DataFrame fictif
    dates = pd.date_range('2020-01-01', periods=100)
    df = pd.DataFrame({
        'Close': np.random.randn(100).cumsum() + 100,
        'Volume': np.random.randint(1e6, 2e6, 100),
        'market_return': np.random.randn(100) * 0.01
    }, index=dates)
    df_out = compute_features(df, window_roll=5, window_norm=20)
    expected_cols = ['return', 'log_vol', 'log_vol_norm', 'roll_vol', 'roll_corr']
    for col in expected_cols:
        assert col in df_out.columns
    # Vérifier que les rolling ne produisent pas de NaN partout
    assert not df_out[['roll_vol', 'roll_corr']].iloc[20:].isnull().any().any()

def test_chirality_and_delta():
    # Créer un DataFrame avec des valeurs simples
    df = pd.DataFrame({
        'return': [0.01, -0.005, 0.02],
        'roll_vol': [0.01, 0.015, 0.01],
        'log_vol_norm': [0.5, -0.2, 0.1],
        'roll_corr': [0.6, 0.3, 0.4]
    })
    df_out = chirality_and_delta(df)
    # Vérifier que les colonnes existent
    assert 'chirality' in df_out.columns
    assert 'delta' in df_out.columns
    # Vérifier une valeur calculée
    expected_chirality = 2 * ((0.01 - 0.01) - (0.5 - 0.6))  # = 2 * (0 - (-0.1)) = 0.2
    assert np.isclose(df_out.loc[0, 'chirality'], expected_chirality)
    expected_delta = np.sqrt((0.01-0.01)**2 + (0.5-0.6)**2)  # = 0.1
    assert np.isclose(df_out.loc[0, 'delta'], expected_delta)
requirements.txt
text
pandas
numpy
scikit-learn
yfinance
matplotlib
jupyter
setup.py
python
from setuptools import setup, find_packages

setup(
    name='chiral_market',
    version='0.1',
    packages=find_packages(),
    install_requires=[
        'pandas',
        'numpy',
        'scikit-learn',
        'yfinance',
        'matplotlib',
    ],
    author='Luc Benoît',
    author_email='luc.benoit@uqtr.ca',
    description='Modèle chiral stochastique pour l’analyse syntaxique des marchés',
    license='MIT',
)
LICENSE
text
MIT License

Copyright (c) 2025 Luc Benoît

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
