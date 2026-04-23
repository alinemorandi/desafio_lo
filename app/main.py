from bronze import download_raw_file, run_bronze_layer
from gold import run_gold_layer
from silver import run_silver_layer


def orchestrate_pipeline():
    """
    Control function that ensures the order of execution
    and interrupts the flow in case of critical failure.
    """
    try:
        print("=== STARTING PIPELINE ORCHESTRATION ===")
        
        # Step 1: Ingestion
        download_raw_file()
        
        # Step 2: Bronze
        run_bronze_layer()
        
        # Step 3: Silver with Quality Check
        df_silver = run_silver_layer()
        
        # Automated Quality Verification (Gatekeeper)
        # If compliance is too low, we may decide to stop the pipeline.
        if len(df_silver) == 0:
            raise ValueError("Pipeline interrupted: Silver layer did not generate valid data.")

        # Step 4: Gold
        run_gold_layer()
        
        print("=== Pipeline completed successfully. ===")
        
    except Exception as e:
        print(f"!!! Orchestration failure: {str(e)}")
        # Here it is possible to integrate an alert (Slack/Email) into a real-world scenario.

if __name__ == "__main__":
    orchestrate_pipeline()