from dash import Input, Output, callback, html
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from config import COLORS, DEFAULT_CHART_MARGIN, CHART_HEIGHT, FONT_CONFIG
from data_loader import df_global
from layouts.components import create_kpi_card


@callback(
    [Output('kpi-section', 'children'),
     Output('dept-chart', 'figure'),
     Output('disease-chart', 'figure'),
     Output('timeline-chart', 'figure'),
     Output('treatment-chart', 'figure'),
     Output('top-diagnoses', 'children'),
     Output('quick-stats', 'children')],
    [Input('dept-filter', 'value'),
     Input('disease-filter', 'value'),
     Input('treatment-filter', 'value'),
     Input('gender-filter', 'value'),
     Input('age-filter', 'value')]
)
def update_dashboard(dept, disease, treatment, gender, age):
    """
    Met à jour tous les composants du dashboard en fonction des filtres
    """
    # Filtrer les données
    filtered_df = df_global.copy()

    if dept != 'ALL':
        filtered_df = filtered_df[filtered_df['Departement'] == dept]
    if disease != 'ALL':
        filtered_df = filtered_df[filtered_df['Maladie'] == disease]
    if treatment != 'ALL':
        filtered_df = filtered_df[filtered_df['Traitement'] == treatment]
    if gender != 'ALL':
        filtered_df = filtered_df[filtered_df['Sexe'] == gender]
    if age != 'ALL':
        filtered_df = filtered_df[filtered_df['CategorieAge'] == age]

    # Calculer les KPIs
    total_patients = len(filtered_df)
    total_cout = filtered_df['Cout'].sum()
    avg_cout = filtered_df['Cout'].mean()
    avg_duree = filtered_df['DureeSejour'].mean()

    # Créer les KPI cards
    kpi_section = dbc.Row([
        dbc.Col(create_kpi_card(
            "Total Patients",
            f"{total_patients:,}",
            "fas fa-users",
            f"{COLORS['primary']}20",
            trend="+5.2",
            trend_positive=True
        ), lg=3, md=6, sm=12, style={'marginBottom': '16px'}),

        dbc.Col(create_kpi_card(
            "Coût Total",
            f"{total_cout:,.0f} €",
            "fas fa-euro-sign",
            f"{COLORS['teal']}20",
            trend="+3.1",
            trend_positive=True
        ), lg=3, md=6, sm=12, style={'marginBottom': '16px'}),

        dbc.Col(create_kpi_card(
            "Coût Moyen",
            f"{avg_cout:,.0f} €",
            "fas fa-chart-line",
            f"{COLORS['orange']}20",
            trend="-1.2",
            trend_positive=False
        ), lg=3, md=6, sm=12, style={'marginBottom': '16px'}),

        dbc.Col(create_kpi_card(
            "Durée Moyenne",
            f"{avg_duree:.1f} jours",
            "fas fa-clock",
            f"{COLORS['purple']}20",
            trend="+2.4",
            trend_positive=True
        ), lg=3, md=6, sm=12, style={'marginBottom': '16px'}),
    ])

    # Graphique 1: Admissions par département
    dept_counts = filtered_df['Departement'].value_counts().sort_values(ascending=True).tail(10)
    fig_dept = go.Figure(go.Bar(
        x=dept_counts.values,
        y=dept_counts.index,
        orientation='h',
        marker=dict(color=COLORS['primary']),
        text=dept_counts.values,
        textposition='auto',
    ))
    fig_dept.update_layout(
        height=CHART_HEIGHT,
        autosize=False,
        margin=DEFAULT_CHART_MARGIN,
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(showgrid=True, gridcolor='#f1f5f9'),
        yaxis=dict(showgrid=False),
        font=FONT_CONFIG
    )

    # Graphique 2: Distribution des maladies
    disease_counts = filtered_df['Maladie'].value_counts()
    fig_disease = go.Figure(data=[go.Pie(
        labels=disease_counts.index,
        values=disease_counts.values,
        hole=0.5,
        marker=dict(colors=[COLORS['primary'], COLORS['teal'], COLORS['orange'],
                           COLORS['blue_light'], COLORS['green'], COLORS['yellow'], COLORS['violet']])
    )])
    fig_disease.update_layout(
        height=CHART_HEIGHT,
        autosize=False,
        margin=DEFAULT_CHART_MARGIN,
        paper_bgcolor='white',
        showlegend=True,
        legend=dict(orientation='h', yanchor='bottom', y=-0.2, xanchor='center', x=0.5),
        font=dict(family=FONT_CONFIG['family'], size=11)
    )

    # Graphique 3: Timeline des admissions
    timeline_data = filtered_df.groupby(filtered_df['DateAdmission'].dt.to_period('M')).size()
    timeline_data.index = timeline_data.index.to_timestamp()

    fig_timeline = go.Figure(go.Scatter(
        x=timeline_data.index,
        y=timeline_data.values,
        mode='lines+markers',
        line=dict(color=COLORS['primary'], width=3),
        marker=dict(size=8, color=COLORS['primary']),
        fill='tozeroy',
        fillcolor='rgba(30, 136, 229, 0.2)'
    ))
    fig_timeline.update_layout(
        height=CHART_HEIGHT,
        autosize=False,
        margin=DEFAULT_CHART_MARGIN,
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='#f1f5f9'),
        font=FONT_CONFIG
    )

    # Graphique 4: Traitements par département
    treatment_dept = pd.crosstab(filtered_df['Traitement'], filtered_df['Departement'])
    top_depts = filtered_df['Departement'].value_counts().head(5).index
    treatment_dept = treatment_dept[top_depts]

    fig_treatment = go.Figure()
    colors_treatment = [COLORS['primary'], COLORS['teal'], COLORS['orange'],
                       COLORS['blue_light'], COLORS['green']]

    for i, dept in enumerate(treatment_dept.columns):
        fig_treatment.add_trace(go.Bar(
            name=dept,
            x=treatment_dept.index,
            y=treatment_dept[dept],
            marker=dict(color=colors_treatment[i % len(colors_treatment)])
        ))

    fig_treatment.update_layout(
        barmode='stack',
        height=CHART_HEIGHT,
        autosize=False,
        margin=DEFAULT_CHART_MARGIN,
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='#f1f5f9'),
        legend=dict(orientation='h', yanchor='bottom', y=-0.3, xanchor='center', x=0.5),
        font=dict(family=FONT_CONFIG['family'], size=11)
    )

    # Top Diagnostics
    top_diseases = filtered_df['Maladie'].value_counts().head(5)
    diagnoses_items = []

    for disease, count in top_diseases.items():
        dept_for_disease = filtered_df[filtered_df['Maladie'] == disease]['Departement'].mode()
        dept_name = dept_for_disease.iloc[0] if len(dept_for_disease) > 0 else "N/A"

        diagnoses_items.append(
            html.Div([
                html.Div([
                    html.P(disease, style={'fontSize': '14px', 'fontWeight': '600',
                                         'margin': '0', 'color': '#1e293b'}),
                    html.P(dept_name, style={'fontSize': '12px', 'color': '#64748b', 'margin': '0'})
                ]),
                html.Div([
                    html.Span(str(count), style={'fontSize': '14px', 'fontWeight': '700',
                                                'color': '#1e293b', 'display': 'block'}),
                    html.Span([
                        html.I(className="fas fa-arrow-up",
                              style={'fontSize': '10px', 'marginRight': '4px'}),
                        f"{np.random.randint(2, 15)}%"
                    ], style={'fontSize': '10px', 'color': '#16a34a'})
                ], style={'textAlign': 'right'})
            ], className='stat-item',
               style={'display': 'flex', 'justifyContent': 'space-between', 'alignItems': 'center'})
        )

    # Statistiques rapides
    quick_stats_content = html.Div([
        html.Div([
            html.Div([
                html.Span("Métrique", style={'fontSize': '11px', 'fontWeight': '600',
                                            'color': '#64748b', 'textTransform': 'uppercase'}),
            ], style={'padding': '8px 12px', 'backgroundColor': '#f8fafc',
                     'borderBottom': '1px solid #e2e8f0'}),
            html.Div([
                html.Span("Moyenne", style={'fontSize': '11px', 'fontWeight': '600',
                                           'color': '#64748b', 'textTransform': 'uppercase'}),
            ], style={'padding': '8px 12px', 'backgroundColor': '#f8fafc',
                     'borderBottom': '1px solid #e2e8f0', 'textAlign': 'right'}),
        ], style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr',
                 'borderRadius': '8px 8px 0 0', 'overflow': 'hidden',
                 'border': '1px solid #e2e8f0'}),

        html.Div([
            create_stat_row("Durée Séjour", f"{avg_duree:.1f} jours"),
            create_stat_row("Coût/Patient", f"{avg_cout:,.0f} €"),
            create_stat_row("Âge Moyen", f"{filtered_df['Age'].mean():.1f} ans"),
            create_stat_row("Taux H/F", f"{(filtered_df['Sexe'].value_counts().get('M', 0) / len(filtered_df) * 100):.1f}%", last=True),
        ], style={'border': '1px solid #e2e8f0', 'borderTop': 'none',
                 'borderRadius': '0 0 8px 8px', 'overflow': 'hidden'})
    ])

    return kpi_section, fig_dept, fig_disease, fig_timeline, fig_treatment, diagnoses_items, quick_stats_content


def create_stat_row(label, value, last=False):
    """Crée une ligne de statistique"""
    border_style = {} if last else {'borderBottom': '1px solid #e2e8f0'}

    return html.Div([
        html.Div([
            html.Span(label, style={'fontSize': '13px', 'color': '#64748b', 'fontWeight': '500'}),
        ], style={'padding': '10px 12px'}),
        html.Div([
            html.Span(value, style={'fontSize': '13px', 'color': '#1e293b', 'fontWeight': '700'}),
        ], style={'padding': '10px 12px', 'textAlign': 'right', 'borderLeft': '1px solid #e2e8f0'}),
    ], style={**{'display': 'grid', 'gridTemplateColumns': '1fr 1fr', 'backgroundColor': 'white'}, **border_style})
