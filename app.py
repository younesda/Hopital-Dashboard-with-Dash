import dash
import dash_bootstrap_components as dbc
from layouts.main_layout import create_main_layout

# Imports des callbacks (nécessaires pour les enregistrer)
import callbacks.dashboard_callbacks
import callbacks.filter_callbacks

# Initialiser l'application Dash
app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css'
    ],
    suppress_callback_exceptions=True
)

app.title = "Hospital Analytics Dashboard"

# Définir le layout
app.layout = create_main_layout()

# Lancer le serveur
if __name__ == '__main__':
    app.run(debug=True, port=8050)
