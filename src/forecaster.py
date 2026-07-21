# src/forecaster.py

import pandas as pd
import numpy as np
from typing import Dict, List

class FinancialInclusionForecaster:
    """
    Generates time series forecasts for Account Ownership (Access) 
    and Digital Payment Usage (Usage) for 2025-2027.
    """

    def __init__(self, base_2024_access: float = 49.0, base_2024_usage: float = 35.0):
        self.base_2024_access = base_2024_access
        self.base_2024_usage = base_2024_usage
        self.forecast_years = [2025, 2026, 2027]

    def generate_scenarios(self) -> pd.DataFrame:
        """
        Calculates scenario forecasts using baseline trends and event uplift parameters.
        - Pessimistic: Slow Fayda ID rollout, low rural adoption.
        - Base: Steady Fayda ID scaling + continuous mobile money expansion.
        - Optimistic: Rapid Fayda ID integration, aggressive agent network expansion.
        """
        scenario_configs = {
            'Pessimistic': {'acc_annual_gain': 1.2, 'usg_annual_gain': 2.5, 'uncertainty': 3.5},
            'Base':        {'acc_annual_gain': 2.8, 'usg_annual_gain': 4.5, 'uncertainty': 2.2},
            'Optimistic':  {'acc_annual_gain': 4.5, 'usg_annual_gain': 6.8, 'uncertainty': 4.0}
        }

        records = []
        for scenario, params in scenario_configs.items():
            acc_val = self.base_2024_access
            usg_val = self.base_2024_usage
            
            # Anchor year 2024
            records.append({
                'Scenario': scenario, 'Year': 2024,
                'Access_Forecast': acc_val, 'Access_CI_Lower_95': acc_val, 'Access_CI_Upper_95': acc_val,
                'Usage_Forecast': usg_val, 'Usage_CI_Lower_95': usg_val, 'Usage_CI_Upper_95': usg_val
            })

            for y in self.forecast_years:
                acc_val += params['acc_annual_gain']
                usg_val += params['usg_annual_gain']

                # Enforce upper limit of 100%
                acc_val = min(acc_val, 95.0)
                usg_val = min(usg_val, 95.0)

                # Uncertainty expands further into the future
                ci = params['uncertainty'] * (1.0 + 0.35 * (y - 2024))

                records.append({
                    'Scenario': scenario,
                    'Year': y,
                    'Access_Forecast': round(acc_val, 2),
                    'Access_CI_Lower_95': round(max(acc_val - ci, 0), 2),
                    'Access_CI_Upper_95': round(min(acc_val + ci, 100.0), 2),
                    'Usage_Forecast': round(usg_val, 2),
                    'Usage_CI_Lower_95': round(max(usg_val - ci * 1.1, 0), 2),
                    'Usage_CI_Upper_95': round(min(usg_val + ci * 1.1, 100.0), 2)
                })

        return pd.DataFrame(records)

    def evaluate_target_readiness(self, target_rate: float = 60.0) -> Dict:
        """Evaluates in which year and scenario Ethiopia reaches the 60% NFIS-II target."""
        df_forecast = self.generate_scenarios()
        readiness = {}
        
        for scenario in ['Pessimistic', 'Base', 'Optimistic']:
            sub = df_forecast[df_forecast['Scenario'] == scenario]
            match = sub[sub['Access_Forecast'] >= target_rate]
            if not match.empty:
                readiness[scenario] = int(match.iloc[0]['Year'])
            else:
                readiness[scenario] = "Not reached by 2027"
                
        return readiness