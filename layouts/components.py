from dash import html, dcc
import dash_bootstrap_components as dbc
from config import COLORS
from data_loader import df_global

def create_header():
    """Crée le header du dashboard"""
    return dbc.Navbar(
        dbc.Container(
            [
                dbc.Row(
                    [
                        dbc.Col(
                            html.Div([
                                html.I(className="fas fa-hospital",
                                      style={'fontSize': '32px', 'color': COLORS['primary'],
                                             'backgroundColor': f"{COLORS['primary']}20",
                                             'padding': '8px', 'borderRadius': '8px', 'marginRight': '12px'}),
                                html.H1("Hospital Analytics",
                                       style={'display': 'inline', 'fontSize': '20px',
                                              'fontWeight': '700', 'margin': '0'})
                            ], style={'display': 'flex', 'alignItems': 'center'}),
                            width="auto"
                        ),
                    ],
                    align="center",
                    className="w-100"
                ),
            ],
            fluid=True,
        ),
        color="white",
        dark=False,
        sticky="top",
        style={'boxShadow': '0 2px 4px rgba(0,0,0,0.04)', 'borderBottom': '1px solid #e2e8f0'}
    )


def create_kpi_card(title, value, icon, icon_bg, trend=None, trend_positive=True):
    """Crée une carte KPI"""
    trend_component = None
    if trend:
        trend_color = 'green' if trend_positive else 'red'
        trend_icon = 'fa-arrow-up' if trend_positive else 'fa-arrow-down'
        trend_component = html.Div([
            html.I(className=f"fas {trend_icon}", style={'marginRight': '4px', 'fontSize': '10px'}),
            html.Span(f"{trend}%")
        ], className='trend-badge',
           style={'backgroundColor': f'#{trend_color}20' if trend_color == 'green' else '#fee',
                  'color': f'#{trend_color}' if trend_color == 'green' else '#dc2626'})

    return html.Div([
        html.Div([
            html.Div([
                html.I(className=icon, style={'fontSize': '24px'})
            ], className='kpi-icon', style={'backgroundColor': icon_bg, 'color': icon_bg.replace('20', '')}),
            trend_component if trend_component else html.Div()
        ], style={'display': 'flex', 'justifyContent': 'space-between', 'marginBottom': '12px'}),
        html.Div([
            html.P(title, style={'fontSize': '14px', 'color': '#64748b', 'margin': '0', 'fontWeight': '500'}),
            html.H2(value, style={'fontSize': '32px', 'fontWeight': '700', 'margin': '4px 0 0 0', 'color': '#1e293b'})
        ])
    ], className='kpi-card')


def create_filters_sidebar():
    """Crée la sidebar de filtres"""
    return html.Div([
        html.Div([
            html.H5("Filtres", style={'margin': '0', 'fontSize': '16px', 'fontWeight': '700'}),
            html.Button("Réinitialiser", id='reset-filters',
                       style={'fontSize': '12px', 'color': COLORS['primary'],
                              'background': 'none', 'border': 'none', 'cursor': 'pointer'})
        ], style={'display': 'flex', 'justifyContent': 'space-between', 'marginBottom': '20px'}),

        # Département
        html.Div([
            html.Label("Département", style={'fontSize': '11px', 'fontWeight': '600',
                                            'color': '#64748b', 'textTransform': 'uppercase',
                                            'marginBottom': '8px'}),
            dcc.Dropdown(
                id='dept-filter',
                options=[{'label': 'Tous les départements', 'value': 'ALL'}] +
                       [{'label': dept, 'value': dept} for dept in sorted(df_global['Departement'].unique())],
                value='ALL',
                clearable=False,
                style={'fontSize': '14px'}
            )
        ], style={'marginBottom': '20px'}),

        # Maladie
        html.Div([
            html.Label("Type de maladie", style={'fontSize': '11px', 'fontWeight': '600',
                                                'color': '#64748b', 'textTransform': 'uppercase',
                                                'marginBottom': '8px'}),
            dcc.Dropdown(
                id='disease-filter',
                options=[{'label': 'Toutes les maladies', 'value': 'ALL'}] +
                       [{'label': disease, 'value': disease} for disease in sorted(df_global['Maladie'].unique())],
                value='ALL',
                clearable=False,
                style={'fontSize': '14px'}
            )
        ], style={'marginBottom': '20px'}),

        # Traitement
        html.Div([
            html.Label("Type de traitement", style={'fontSize': '11px', 'fontWeight': '600',
                                                   'color': '#64748b', 'textTransform': 'uppercase',
                                                   'marginBottom': '8px'}),
            dcc.Dropdown(
                id='treatment-filter',
                options=[{'label': 'Tous les traitements', 'value': 'ALL'}] +
                       [{'label': treatment, 'value': treatment} for treatment in sorted(df_global['Traitement'].unique())],
                value='ALL',
                clearable=False,
                style={'fontSize': '14px'}
            )
        ], style={'marginBottom': '20px'}),

        # Sexe
        html.Div([
            html.Label("Sexe", style={'fontSize': '11px', 'fontWeight': '600',
                                     'color': '#64748b', 'textTransform': 'uppercase',
                                     'marginBottom': '8px'}),
            dcc.Dropdown(
                id='gender-filter',
                options=[
                    {'label': 'Tous', 'value': 'ALL'},
                    {'label': 'Homme', 'value': 'M'},
                    {'label': 'Femme', 'value': 'F'}
                ],
                value='ALL',
                clearable=False,
                style={'fontSize': '14px'}
            )
        ], style={'marginBottom': '20px'}),

        # Catégorie d'âge
        html.Div([
            html.Label("Catégorie d'âge", style={'fontSize': '11px', 'fontWeight': '600',
                                                'color': '#64748b', 'textTransform': 'uppercase',
                                                'marginBottom': '8px'}),
            dcc.Dropdown(
                id='age-filter',
                options=[{'label': 'Tous les âges', 'value': 'ALL'}] +
                       [{'label': age, 'value': age} for age in ['0-18', '19-35', '36-60', '61-80', '80+']],
                value='ALL',
                clearable=False,
                style={'fontSize': '14px'}
            )
        ], style={'marginBottom': '20px'}),

    ], className='filter-section')


def create_summary_sidebar():
    """Crée la sidebar de résumé avec les statistiques"""
    return html.Div([
        # Top Diagnoses
        html.Div([
            html.H5([
                html.I(className="fas fa-diagnoses", style={'color': COLORS['primary'], 'marginRight': '8px'}),
                "Top Diagnostics"
            ], style={'fontSize': '16px', 'fontWeight': '700', 'marginBottom': '16px'}),
            html.Div(id='top-diagnoses')
        ], className='filter-section', style={'marginBottom': '24px'}),

        # Quick Stats
        html.Div([
            html.H5([
                html.I(className="fas fa-chart-line", style={'color': COLORS['primary'], 'marginRight': '8px'}),
                "Statistiques Rapides"
            ], style={'fontSize': '16px', 'fontWeight': '700', 'marginBottom': '16px'}),
            html.Div(id='quick-stats')
        ], className='filter-section', style={'marginBottom': '24px'}),

        # Alert
        html.Div([
            html.Div([
                html.Div([
                    html.I(className="fas fa-exclamation-triangle", style={'fontSize': '20px'})
                ], style={'backgroundColor': '#fed7aa', 'padding': '8px', 'borderRadius': '50%',
                         'color': '#ea580c', 'marginRight': '12px'}),
                html.Div([
                    html.H6("Alerte Système", style={'fontSize': '14px', 'fontWeight': '700', 'margin': '0 0 4px 0'}),
                    html.P("Surveillez les tendances des admissions. Capacité normale.",
                          style={'fontSize': '12px', 'color': '#64748b', 'margin': '0', 'lineHeight': '1.5'}),
                ])
            ], style={'display': 'flex', 'alignItems': 'flex-start'})
        ], style={'backgroundColor': '#fff7ed', 'padding': '20px', 'borderRadius': '12px',
                 'border': '1px solid #fed7aa'})
    ])
