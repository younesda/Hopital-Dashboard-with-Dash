from dash import Input, Output, callback


@callback(
    [Output('dept-filter', 'value'),
     Output('disease-filter', 'value'),
     Output('treatment-filter', 'value'),
     Output('gender-filter', 'value'),
     Output('age-filter', 'value')],
    Input('reset-filters', 'n_clicks'),
    prevent_initial_call=True
)
def reset_filters(n_clicks):
    """Réinitialise tous les filtres à leur valeur par défaut"""
    return 'ALL', 'ALL', 'ALL', 'ALL', 'ALL'
