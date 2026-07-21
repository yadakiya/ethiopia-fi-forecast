# src/impact_model.py

import pandas as pd
import numpy as np
from typing import Dict, List

class EventImpactModel:
    """
    Translates qualitative events (launches, policies, infrastructure) 
    into quantitative percentage point impacts across inclusion indicators.
    """

    def __init__(self, data_path: str = "data/processed/ethiopia_fi_enriched.csv"):
        self.df = pd.read_csv(data_path)
        
        # Define Event-Indicator Impact Matrix based on impact_links and comparable market evidence
        # (Kenya M-Pesa, India Aadhaar/UPI)
        self.impact_rules = [
            {
                'event_code': 'EVT_TELEBIRR', 'event_name': 'Telebirr Launch (May 2021)',
                'indicator_code': 'ACC_OWNERSHIP', 'impact_magnitude_pp': 3.5,
                'lag_months': 6, 'evidence_basis': 'Telebirr historical onboarding data'
            },
            {
                'event_code': 'EVT_TELEBIRR', 'event_name': 'Telebirr Launch (May 2021)',
                'indicator_code': 'USG_DIGITAL_PAYMENT', 'impact_magnitude_pp': 8.0,
                'lag_months': 3, 'evidence_basis': 'P2P wallet transaction volume surge'
            },
            {
                'event_code': 'EVT_MPESA', 'event_name': 'M-Pesa Entry (Aug 2023)',
                'indicator_code': 'ACC_OWNERSHIP', 'impact_magnitude_pp': 1.8,
                'lag_months': 6, 'evidence_basis': 'Safaricom market entry evidence'
            },
            {
                'event_code': 'EVT_MPESA', 'event_name': 'M-Pesa Entry (Aug 2023)',
                'indicator_code': 'USG_DIGITAL_PAYMENT', 'impact_magnitude_pp': 4.5,
                'lag_months': 3, 'evidence_basis': 'Merchant payment network expansion'
            },
            {
                'event_code': 'EVT_FAYDA', 'event_name': 'Fayda Digital ID Proclamation (Mar 2023)',
                'indicator_code': 'ACC_OWNERSHIP', 'impact_magnitude_pp': 4.2,
                'lag_months': 12, 'evidence_basis': 'India PMJDY / Aadhaar e-KYC evidence'
            },
            {
                'event_code': 'EVT_FAYDA', 'event_name': 'Fayda Digital ID Proclamation (Mar 2023)',
                'indicator_code': 'USG_DIGITAL_PAYMENT', 'impact_magnitude_pp': 3.0,
                'lag_months': 12, 'evidence_basis': 'Direct benefit transfer adoption'
            },
            {
                'event_code': 'EVT_ETHSWITCH', 'event_name': 'P2P Interoperability Mandate',
                'indicator_code': 'USG_DIGITAL_PAYMENT', 'impact_magnitude_pp': 6.5,
                'lag_months': 2, 'evidence_basis': 'EthSwitch transaction volume reports'
            }
        ]
        self.impact_df = pd.DataFrame(self.impact_rules)

    def get_association_matrix(self) -> pd.DataFrame:
        """Pivots the impact rules to display Events vs. Indicators."""
        assoc_matrix = self.impact_df.pivot(
            index='event_name', 
            columns='indicator_code', 
            values='impact_magnitude_pp'
        ).fillna(0.0)
        return assoc_matrix

    def calculate_cumulative_impact(self, indicator_code: str) -> float:
        """Calculates total estimated percentage point uplift for a given indicator."""
        sub = self.impact_df[self.impact_df['indicator_code'] == indicator_code]
        return sub['impact_magnitude_pp'].sum()