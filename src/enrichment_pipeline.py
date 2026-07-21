# src/enrichment_pipeline.py

import os
import pandas as pd
import numpy as np
from data_loader import UnifiedDataProcessor

def run_enrichment():
    raw_data_path = "data/raw/ethiopia_fi_unified_data.csv"
    processed_data_path = "data/processed/ethiopia_fi_enriched.csv"
    
    # If starter file doesn't exist yet, build baseline starter data automatically
    if not os.path.exists(raw_data_path):
        os.makedirs("data/raw", exist_ok=True)
        starter_records = [
            {'record_type': 'observation', 'pillar': 'access', 'indicator': 'Account Ownership Rate', 'indicator_code': 'ACC_OWNERSHIP', 'value_numeric': 14.0, 'observation_date': '2011-12-31', 'source_name': 'Global Findex', 'source_url': 'https://worldbank.org/globalfindex', 'confidence': 'high', 'parent_id': np.nan, 'notes': 'Baseline survey 2011'},
            {'record_type': 'observation', 'pillar': 'access', 'indicator': 'Account Ownership Rate', 'indicator_code': 'ACC_OWNERSHIP', 'value_numeric': 22.0, 'observation_date': '2014-12-31', 'source_name': 'Global Findex', 'source_url': 'https://worldbank.org/globalfindex', 'confidence': 'high', 'parent_id': np.nan, 'notes': 'Survey 2014 (+8pp)'},
            {'record_type': 'observation', 'pillar': 'access', 'indicator': 'Account Ownership Rate', 'indicator_code': 'ACC_OWNERSHIP', 'value_numeric': 35.0, 'observation_date': '2017-12-31', 'source_name': 'Global Findex', 'source_url': 'https://worldbank.org/globalfindex', 'confidence': 'high', 'parent_id': np.nan, 'notes': 'Survey 2017 (+13pp)'},
            {'record_type': 'observation', 'pillar': 'access', 'indicator': 'Account Ownership Rate', 'indicator_code': 'ACC_OWNERSHIP', 'value_numeric': 46.0, 'observation_date': '2021-12-31', 'source_name': 'Global Findex', 'source_url': 'https://worldbank.org/globalfindex', 'confidence': 'high', 'parent_id': np.nan, 'notes': 'Survey 2021 (+11pp)'},
            {'record_type': 'observation', 'pillar': 'access', 'indicator': 'Account Ownership Rate', 'indicator_code': 'ACC_OWNERSHIP', 'value_numeric': 49.0, 'observation_date': '2024-12-31', 'source_name': 'Global Findex', 'source_url': 'https://worldbank.org/globalfindex', 'confidence': 'high', 'parent_id': np.nan, 'notes': 'Survey 2024 (+3pp - slowdown)'},
            {'record_type': 'observation', 'pillar': 'usage', 'indicator': 'Mobile Money Account Ownership', 'indicator_code': 'ACC_MM_ACCOUNT', 'value_numeric': 9.45, 'observation_date': '2024-12-31', 'source_name': 'Global Findex', 'source_url': 'https://worldbank.org/globalfindex', 'confidence': 'high', 'parent_id': np.nan, 'notes': '2024 MM account share'},
            {'record_type': 'observation', 'pillar': 'usage', 'indicator': 'Digital Payments Adoption Rate', 'indicator_code': 'USG_DIGITAL_PAYMENT', 'value_numeric': 35.0, 'observation_date': '2024-12-31', 'source_name': 'Global Findex', 'source_url': 'https://worldbank.org/globalfindex', 'confidence': 'high', 'parent_id': np.nan, 'notes': 'Made or received digital payment'},
            {'record_type': 'event', 'pillar': np.nan, 'indicator': 'Telebirr Commercial Launch', 'indicator_code': 'EVT_TELEBIRR', 'value_numeric': np.nan, 'observation_date': '2021-05-11', 'source_name': 'Ethio Telecom', 'source_url': 'https://ethiotelecom.et', 'confidence': 'high', 'parent_id': 'EVT_001', 'notes': 'Ethio Telecom wallet launch'},
            {'record_type': 'event', 'pillar': np.nan, 'indicator': 'Safaricom Telecommunications Commercial Entry', 'indicator_code': 'EVT_SAFARICOM', 'value_numeric': np.nan, 'observation_date': '2022-10-06', 'source_name': 'Safaricom Ethiopia', 'source_url': 'https://safaricom.et', 'confidence': 'high', 'parent_id': 'EVT_002', 'notes': 'Second telecom operator'},
            {'record_type': 'event', 'pillar': np.nan, 'indicator': 'M-Pesa Ethiopia Launch', 'indicator_code': 'EVT_MPESA', 'value_numeric': np.nan, 'observation_date': '2023-08-16', 'source_name': 'Safaricom Ethiopia', 'source_url': 'https://safaricom.et', 'confidence': 'high', 'parent_id': 'EVT_003', 'notes': 'M-Pesa mobile money service'},
            {'record_type': 'event', 'pillar': np.nan, 'indicator': 'Fayda Digital ID Proclamation', 'indicator_code': 'EVT_FAYDA', 'value_numeric': np.nan, 'observation_date': '2023-03-30', 'source_name': 'House of Peoples Representatives', 'source_url': 'https://id.gov.et', 'confidence': 'high', 'parent_id': 'EVT_004', 'notes': 'Legal framework for e-KYC'},
            {'record_type': 'target', 'pillar': 'access', 'indicator': 'NFIS-II 2026 Target Account Ownership', 'indicator_code': 'TGT_ACC_2026', 'value_numeric': 60.0, 'observation_date': '2026-12-31', 'source_name': 'National Bank of Ethiopia', 'source_url': 'https://nbe.gov.et', 'confidence': 'high', 'parent_id': np.nan, 'notes': 'NFIS-II official policy target'}
        ]
        pd.DataFrame(starter_records).to_csv(raw_data_path, index=False)

    processor = UnifiedDataProcessor(raw_data_path)
    processor.load_data()

    # Enriched additions
    new_records = [
        # 1. Enabler Metrics
        {
            'record_type': 'observation', 'pillar': 'enabler', 
            'indicator': '4G Mobile Network Population Coverage (%)', 'indicator_code': 'INF_4G_COVERAGE', 
            'value_numeric': 68.5, 'observation_date': '2024-12-31', 
            'source_name': 'Ethio Telecom & GSMA Intelligence', 'source_url': 'https://gsma.com/sotir', 
            'confidence': 'high', 'parent_id': np.nan, 
            'notes': 'Enabler for smartphone-based digital onboarding'
        },
        {
            'record_type': 'observation', 'pillar': 'enabler', 
            'indicator': 'Active Mobile Money Agents (per 100k adults)', 'indicator_code': 'INF_AGENT_DENSITY', 
            'value_numeric': 142.0, 'observation_date': '2024-12-31', 
            'source_name': 'National Bank of Ethiopia Quarterly Bulletin', 'source_url': 'https://nbe.gov.et', 
            'confidence': 'medium', 'parent_id': np.nan, 
            'notes': 'Physical cash-in/cash-out network capacity'
        },
        {
            'record_type': 'observation', 'pillar': 'enabler', 
            'indicator': 'Fayda Digital ID Registrations (Millions)', 'indicator_code': 'ENB_FAYDA_COUNT', 
            'value_numeric': 10.5, 'observation_date': '2024-12-31', 
            'source_name': 'National ID Program Ethiopia', 'source_url': 'https://id.gov.et', 
            'confidence': 'high', 'parent_id': np.nan, 
            'notes': 'Simplifies identity verification for e-KYC'
        },
        # 2. Gender Disaggregation (Access)
        {
            'record_type': 'observation', 'pillar': 'access', 
            'indicator': 'Account Ownership Rate - Male (%)', 'indicator_code': 'ACC_OWNERSHIP_MALE', 
            'value_numeric': 56.0, 'observation_date': '2024-12-31', 
            'source_name': 'Global Findex 2024 Microdata', 'source_url': 'https://microdata.worldbank.org', 
            'confidence': 'high', 'parent_id': np.nan, 
            'notes': 'Male account ownership rate'
        },
        {
            'record_type': 'observation', 'pillar': 'access', 
            'indicator': 'Account Ownership Rate - Female (%)', 'indicator_code': 'ACC_OWNERSHIP_FEMALE', 
            'value_numeric': 42.0, 'observation_date': '2024-12-31', 
            'source_name': 'Global Findex 2024 Microdata', 'source_url': 'https://microdata.worldbank.org', 
            'confidence': 'high', 'parent_id': np.nan, 
            'notes': 'Female account ownership rate (reveals 14pp gap)'
        },
        # 3. Modeled Impact Links
        {
            'record_type': 'impact_link', 'pillar': 'access', 
            'indicator': 'Telebirr Impact on Account Ownership', 'indicator_code': 'IMP_TELEBIRR_ACC', 
            'value_numeric': 3.5, 'observation_date': '2024-12-31', 
            'source_name': 'Selam Analytics Event Impact Model', 'source_url': 'internal', 
            'confidence': 'medium', 'parent_id': 'EVT_001', 
            'notes': 'Estimated direct percentage point uplift to account ownership by 2024'
        },
        {
            'record_type': 'impact_link', 'pillar': 'usage', 
            'indicator': 'EthSwitch Interoperability Impact on Digital Payments', 'indicator_code': 'IMP_ETHSWITCH_PAY', 
            'value_numeric': 8.0, 'observation_date': '2024-12-31', 
            'source_name': 'Selam Analytics Event Impact Model', 'source_url': 'internal', 
            'confidence': 'high', 'parent_id': 'EVT_005', 
            'notes': 'Interoperable P2P transfers bypassed ATM withdrawals'
        }
    ]

    processor.enrich_data(new_records)
    os.makedirs("data/processed", exist_ok=True)
    processor.save_processed_data(processed_data_path)
    
    print("\n--- DATA PROCESSING SUMMARY ---")
    summary = processor.get_summary_stats()
    for k, v in summary.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    run_enrichment()