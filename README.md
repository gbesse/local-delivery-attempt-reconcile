# local-delivery-attempt-reconcile

## Français

Rapprocher les accusés de réception et les tentatives enregistrées.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m local_delivery_attempt_reconcile examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Rapprocher les accusés de réception et les tentatives enregistrées

### Limites

Analyse locale sur entrées fournies et bornées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Reconcile acknowledgements with recorded delivery attempts.

Synthetic data; no network access or secret required.

```sh
python -m local_delivery_attempt_reconcile examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Reconcile acknowledgements with recorded delivery attempts

### Limits

Local analysis on bounded supplied inputs.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Conciliar acuses con intentos de entrega registrados.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m local_delivery_attempt_reconcile examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Conciliar acuses con intentos de entrega registrados

### Límites

Análisis local con entradas proporcionadas y acotadas.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://www.rfc-editor.org/rfc/rfc9110
