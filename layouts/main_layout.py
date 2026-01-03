from dash import html
import dash_bootstrap_components as dbc
from layouts.components import create_header, create_filters_sidebar, create_summary_sidebar
from layouts.charts import create_dept_chart, create_disease_chart, create_timeline_chart, create_treatment_chart

def create_main_layout():
    """Crée le layout principal du dashboard"""
    return html.Div([
        # Header
        create_header(),

        # Conteneur principal
        dbc.Container([
            # Section KPI (sera remplie par callback)
            html.Div(id='kpi-section', style={'marginTop': '24px', 'marginBottom': '24px'}),

            # Contenu principal
            dbc.Row([
                # Sidebar gauche - Filtres (20%)
                dbc.Col([
                    create_filters_sidebar()
                ], lg=2, md=3, sm=12, style={'marginBottom': '24px'}),

                # Zone centrale - Graphiques (60%)
                dbc.Col([
                    # Première rangée de graphiques
                    dbc.Row([
                        dbc.Col([
                            create_dept_chart()
                        ], lg=6, md=12, style={'marginBottom': '24px'}),

                        dbc.Col([
                            create_disease_chart()
                        ], lg=6, md=12, style={'marginBottom': '24px'}),
                    ]),

                    # Deuxième rangée de graphiques
                    dbc.Row([
                        dbc.Col([
                            create_timeline_chart()
                        ], lg=6, md=12, style={'marginBottom': '24px'}),

                        dbc.Col([
                            create_treatment_chart()
                        ], lg=6, md=12, style={'marginBottom': '24px'}),
                    ])
                ], lg=7, md=9, sm=12),

                # Sidebar droite - Résumé (20%)
                dbc.Col([
                    create_summary_sidebar()
                ], lg=3, md=12, sm=12)
            ])
        ], fluid=True, style={'maxWidth': '1600px', 'padding': '0 24px'})
    ])
