"""
This is our abstract class that describes the base interface
for all data sources.
"""

class DataSource():
    """
    This is an abstract class that attempts to capture:
    To adequately describe a datasource, we need to know:
        - What is the data format of that source?
        - How do we fetch the data from that source?
            - API call
            - Web scraping
            - User file upload
            - DB query
        - Are there transformations we should (by default?) perform
          on that data?
        - How should we cite the source?
        - Can we add a helpful description?
        - Are there columns from the data source we need to ignore?
    Here is a rough scetch of what we might need:

        def asmbl_api_doc(
                name: str,
                stype_str: str,
                series_id: str,
                cat_code: str,
                domain_type: str,
                col_hdr_path,
                col_hdr_kind,
                data_path,
                data_kind,
                url,
                cols: dict,
                params: dict,
                cite=None,
                descr=None
        ):
    """
    pass
