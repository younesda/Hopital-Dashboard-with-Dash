from dash import html, dcc
import dash_bootstrap_components as dbc
from config import CHART_CONFIG

def create_dept_chart():
    """Crée le conteneur pour le graphique des admissions par département"""
    return html.Div([
        html.H5("Admissions par département",
               style={'fontSize': '16px', 'fontWeight': '700', 'marginBottom': '16px'}),
        dcc.Graph(id='dept-chart', config=CHART_CONFIG)
    ], className='chart-container')


def create_disease_chart():
    """Crée le conteneur pour le graphique de distribution des maladies"""
    return html.Div([
        html.H5("Distribution des maladies",
               style={'fontSize': '16px', 'fontWeight': '700', 'marginBottom': '16px'}),
        dcc.Graph(id='disease-chart', config=CHART_CONFIG)
    ], className='chart-container')


def create_timeline_chart():
    """Crée le conteneur pour le graphique d'évolution temporelle"""
    return html.Div([
        html.H5("Évolution des admissions",
               style={'fontSize': '16px', 'fontWeight': '700', 'marginBottom': '16px'}),
        dcc.Graph(id='timeline-chart', config=CHART_CONFIG)
    ], className='chart-container')


def create_treatment_chart():
    """Crée le conteneur pour le graphique des traitements par département"""
    return html.Div([
        html.H5("Traitements par département",
               style={'fontSize': '16px', 'fontWeight': '700', 'marginBottom': '16px'}),
        dcc.Graph(id='treatment-chart', config=CHART_CONFIG)
    ], className='chart-container')
