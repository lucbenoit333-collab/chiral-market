1. Structure du package Python et premiers tests
Arborescence proposée
text
chiral_market/
├── chiral_market/
│   ├── __init__.py
│   ├── data.py
│   ├── features.py
│   ├── pca_regime.py
│   └── alert.py
├── tests/
│   ├── __init__.py
│   ├── test_features.py
│   └── test_pca_regime.py
├── examples/
│   └── example_sp500.py
├── requirements.txt
├── setup.py
└── README.md
Contenu des fichiers (extraits)
chiral_market/data.py – ingestion de données

python
import yfinance as yf
import pandas as pd

def fetch_data(ticker, start, end, market_ticker='^GSPC'):
    """Télécharge les données de prix et de volume pour un ticker et son marché de référence."""
    data = yf.download(ticker, start=start, end=end)
    market = yf.download(market_ticker, start=start, end=end)
    data['market_return'] = market['Close'].pct_change()
    return data
chiral_market/features.py – calcul des variables syntaxiques

python
import numpy as np
import pandas as pd

def compute_features(df, window_roll=20, window_norm=252):
    """Ajoute les colonnes nécessaires au modèle."""
    df = df.copy()
    df['return'] = df['Close'].pct_change()
    df['log_vol'] = np.log(df['Volume'])
    df['log_vol_norm'] = (df['log_vol'] - df['log_vol'].rolling(window_norm).mean()) / df['log_vol'].rolling(window_norm).std()
    df['roll_vol'] = df['return'].rolling(window_roll).std()
    df['roll_corr'] = df['return'].rolling(window_roll).corr(df['market_return'])
    return df

def chirality_and_delta(df):
    """Calcule la chiralité L(t) et l'écart Δ(t)."""
    df = df.copy()
    D1 = df['return'] - df['roll_vol']
    D2 = df['log_vol_norm'] - df['roll_corr']
    df['chirality'] = 2 * (D1 - D2)
    df['delta'] = np.sqrt(D1**2 + D2**2)
    return df
chiral_market/pca_regime.py – PCA et détection de régimes

python
from sklearn.decomposition import IncrementalPCA
from sklearn.cluster import KMeans
import pandas as pd

def project_pca(df, n_components=2):
    """Applique une PCA incrémentale sur l'espace syntaxique S(t)."""
    features = ['return', 'log_vol_norm', 'roll_vol', 'roll_corr']
    S = df[features].dropna()
    pca = IncrementalPCA(n_components=n_components)
    pca.partial_fit(S)
    proj = pca.transform(S)
    df_proj = pd.DataFrame(proj, index=S.index, columns=[f'pc{i+1}' for i in range(n_components)])
    return df_proj, pca

def detect_regimes(df, n_clusters=3):
    """Clusterisation des états pour identifier les régimes."""
    features = ['pc1', 'pc2', 'chirality']
    valid = df[features].dropna()
    kmeans = KMeans(n_clusters=n_clusters, random_state=0)
    labels = kmeans.fit_predict(valid)
    df.loc[valid.index, 'regime'] = labels
    return df, kmeans
chiral_market/alert.py – système d’alertes

python
def check_transition(df, column='regime'):
    """Détecte un changement de régime entre la dernière et l'avant-dernière valeur."""
    if len(df) < 2:
        return False
    return df[column].iloc[-1] != df[column].iloc[-2]

def send_alert(message, method='print'):
    """Placeholder pour l'envoi d'alerte (print, email, webhook)."""
    if method == 'print':
        print(f"ALERTE: {message}")
Tests (extrait de tests/test_features.py)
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
    # Vérifier que les colonnes sont créées
    expected_cols = ['return', 'log_vol', 'log_vol_norm', 'roll_vol', 'roll_corr']
    for col in expected_cols:
        assert col in df_out.columns
    # Vérifier que les rolling ne produisent pas de NaN partout
    assert not df_out[['roll_vol', 'roll_corr']].iloc[20:].isnull().any().any()
requirements.txt :

text
pandas
numpy
scikit-learn
yfinance
matplotlib
setup.py minimal :

python
from setuptools import setup, find_packages

setup(
    name='chiral_market',
    version='0.1',
    packages=find_packages(),
    install_requires=['pandas', 'numpy', 'scikit-learn', 'yfinance', 'matplotlib'],
    author='Luc Benoît',
    description='Modèle chiral stochastique pour l’analyse syntaxique des marchés',
)
2. Génération des figures à partir de données S&P 500
Je vous propose un script examples/example_sp500.py qui utilise le package pour télécharger les données, calculer les indicateurs, effectuer la PCA et tracer les figures.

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
Ce script produit trois figures que vous pouvez intégrer dans l’article ou utiliser pour l’analyse.

3. README pour GitHub
Voici un modèle de README.md à placer à la racine du dépôt.

markdown
# Modèle chiral stochastique pour l’analyse syntaxique des marchés

Ce dépôt contient l’implémentation Python du modèle présenté dans l’article *« Un modèle chiral stochastique pour l’analyse syntaxique des marchés : attracteurs profonds, réduction d’entropie et dynamique à deux couches »* (Luc Benoît, Université du Québec à Trois-Rivières).

## Description

Le modèle analyse les marchés financiers en distinguant une **couche de surface** (rapide, bruitée) et une **couche profonde** (lente, corrélée). Le couplage entre ces couches est assuré par une **chiralité antisymétrique** qui oriente la dynamique et permet de détecter les régimes de marché (hausse, baisse, turbulence) ainsi que les transitions critiques. Le bruit joue un rôle dual : d’abord exploratoire, puis stabilisateur.

Ce dépôt fournit :
- Un package Python modulaire (`chiral_market`) implémentant les calculs de base.
- Un script d’exemple sur les données du S&P 500.
- Des fonctions pour générer des graphiques (attracteurs, chiralité, écart).

## Installation

```bash
git clone https://github.com/votre-utilisateur/chiral-market.git
cd chiral-market
pip install -e .
Les dépendances sont listées dans requirements.txt (pandas, numpy, scikit-learn, yfinance, matplotlib).

Utilisation rapide
python
from chiral_market.data import fetch_data
from chiral_market.features import compute_features, chirality_and_delta
from chiral_market.pca_regime import project_pca, detect_regimes

df = fetch_data('SPY', '2020-01-01', '2025-01-01')
df = compute_features(df)
df = chirality_and_delta(df)
proj, _ = project_pca(df)
df = pd.concat([df, proj], axis=1)
df, _ = detect_regimes(df)

# Voir les régimes
print(df[['chirality', 'delta', 'regime']].tail())
Pour générer les graphiques de l’article, exécutez python examples/example_sp500.py.

Référence
Benoît, L. (2025). Un modèle chiral stochastique pour l’analyse syntaxique des marchés : attracteurs profonds, réduction d’entropie et dynamique à deux couches. [Prépublication / article à paraître].

Licence
MIT

text

---

## 4. Brouillon de soumission pour une revue

Voici une ébauche de **cover letter** pour une revue académique, accompagnée d’une liste de revues potentielles.

### Lettre de soumission (exemple)
[Votre adresse]
[Date]

Dr. [Nom du rédacteur en chef]
[Revue]
[Adresse de la revue]

Objet : Soumission de l’article « Un modèle chiral stochastique pour l’analyse syntaxique des marchés : attracteurs profonds, réduction d’entropie et dynamique à deux couches »

Cher Dr. [Nom],

Nous soumettons par la présente notre article intitulé « Un modèle chiral stochastique pour l’analyse syntaxique des marchés : attracteurs profonds, réduction d’entropie et dynamique à deux couches » pour publication dans [Revue].

Ce travail propose un nouveau cadre d’analyse des marchés financiers basé sur la syntaxique, un paradigme récent pour les systèmes complexes. Le modèle distingue une surface rapide et une profondeur lente, couplées par une chiralité antisymétrique. Il met en évidence des attracteurs empiriques correspondant à des régimes de marché, et utilise une fonction chirale linéaire pour détecter les transitions. Le bruit y joue un rôle dual (exploration puis stabilisation), et la réduction d’entropie est présentée comme un mécanisme d’émergence d’intelligibilité.

L’article comprend une formalisation mathématique complète, une application aux données du S&P 500, et une discussion sur la complémentarité avec les approches d’optimisation déterministe comme ALADIN. Une implémentation logicielle open source accompagne le texte, garantissant la reproductibilité.

Nous pensons que cette contribution intéressera les lecteurs de [Revue] en raison de son approche interdisciplinaire (finance quantitative, systèmes complexes, théorie de l’information) et de son potentiel applicatif.

Nous certifions que ce travail est original, n’a pas été soumis ailleurs, et que tous les auteurs ont approuvé la soumission.

Nous restons à votre disposition pour tout complément d’information.

Cordialement,

Luc Benoît
Université du Québec à Trois-Rivières

text

### Suggestions de revues

| Domaine | Revue |
|--------|-------|
| Finance quantitative | *Quantitative Finance* |
| Physique statistique / systèmes complexes | *Physica A*, *Chaos, Solitons & Fractals* |
| Économie computationnelle | *Journal of Economic Dynamics and Control* |
| Intelligence artificielle appliquée | *Expert Systems with Applications* |

