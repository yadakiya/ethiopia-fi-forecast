# src/data_loader.py

import pandas as pd
import numpy as np
from typing import Dict, Tuple, List, Optional
import os

class UnifiedDataProcessor:
    """
    Handles loading, parsing, validating, and enriching 
    the Ethiopia Financial Inclusion unified dataset.
    """
    
    REQUIRED_COLUMNS = [
        'record_type', 'pillar', 'indicator', 'indicator_code', 
        'value_numeric', 'observation_date', 'source_name', 
        'source_url', 'confidence', 'parent_id', 'notes'
    ]

    VALID_RECORD_TYPES = ['observation', 'event', 'impact_link', 'target']
    VALID_PILLARS = ['access', 'usage', 'enabler', 'quality', np.nan]

    def __init__(self, data_path: str, reference_path: Optional[str] = None):
        self.data_path = data_path
        self.reference_path = reference_path
        self.df: Optional[pd.DataFrame] = None
        self.ref_codes: Optional[pd.DataFrame] = None

    def load_data(self) -> pd.DataFrame:
        """Loads dataset and ensures standard column format and data types."""
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Data file not found at: {self.data_path}")
            
        self.df = pd.read_csv(self.data_path)
        
        # Ensure all standard columns exist
        for col in self.REQUIRED_COLUMNS:
            if col not in self.df.columns:
                self.df[col] = np.nan

        # Format observation_date as datetime
        if 'observation_date' in self.df.columns:
            self.df['observation_date'] = pd.to_datetime(self.df['observation_date'], errors='coerce')
            
        if self.reference_path and os.path.exists(self.reference_path):
            self.ref_codes = pd.read_csv(self.reference_path)
            
        return self.df

    def get_summary_stats(self) -> Dict:
        """Computes summary stats broken down by record_type, pillar, and confidence."""
        if self.df is None:
            self.load_data()
            
        return {
            'total_records': len(self.df),
            'record_counts': self.df['record_type'].value_counts(dropna=False).to_dict(),
            'pillar_counts': self.df['pillar'].value_counts(dropna=False).to_dict(),
            'confidence_counts': self.df['confidence'].value_counts(dropna=False).to_dict(),
            'date_range': (
                self.df['observation_date'].min().strftime('%Y-%m-%d') if self.df['observation_date'].notnull().any() else 'N/A',
                self.df['observation_date'].max().strftime('%Y-%m-%d') if self.df['observation_date'].notnull().any() else 'N/A'
            )
        }

    def validate_record(self, record: Dict) -> bool:
        """Enforces domain rules from reference schema."""
        # Rule 1: Record type must be valid
        if record.get('record_type') not in self.VALID_RECORD_TYPES:
            print(f"Validation Error: Invalid record_type '{record.get('record_type')}'")
            return False

        # Rule 2: Events must NOT have a pre-assigned pillar
        if record.get('record_type') == 'event' and pd.notnull(record.get('pillar')):
            print(f"Validation Warning: Event '{record.get('indicator')}' should not have a pillar pre-assigned!")

        # Rule 3: Impact links MUST have a parent_id pointing to an event
        if record.get('record_type') == 'impact_link' and pd.isnull(record.get('parent_id')):
            print(f"Validation Error: Impact link '{record.get('indicator')}' is missing parent_id!")
            return False

        return True

    def enrich_data(self, new_records: List[Dict]) -> pd.DataFrame:
        """Appends validated new records to the unified dataframe."""
        if self.df is None:
            self.load_data()

        valid_additions = []
        for rec in new_records:
            if self.validate_record(rec):
                valid_additions.append(rec)

        if valid_additions:
            new_df = pd.DataFrame(valid_additions)
            if 'observation_date' in new_df.columns:
                new_df['observation_date'] = pd.to_datetime(new_df['observation_date'], errors='coerce')
            
            self.df = pd.concat([self.df, new_df], ignore_index=True)
            print(f"Successfully added {len(valid_additions)} new enriched records.")
            
        return self.df

    def save_processed_data(self, output_path: str):
        """Saves final dataset to CSV format."""
        if self.df is not None:
            self.df.to_csv(output_path, index=False)
            print(f"Dataset successfully written to {output_path}")