import logging
import copy
from reporter import json_loader, cleaner, writer

# Initialize logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s [%(name)s]: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(),                # Output to console
        logging.FileHandler("run.log", mode="w") # Output to file
    ]
)

# Create a logger for this file
logger = logging.getLogger(__name__)

def main() -> None:
    """Main entry point for the daily sales report generator.
    """

    ### Load JSON data from files
    stores = json_loader.load_json_file('data/stores.json')
    transactions = json_loader.load_json_file('data/transactions.json')
    logger.info(f'Loaded {len(stores)} stores and {len(transactions)} transactions.')

    ### Build an index of stores for quick lookup
    store_index = cleaner.build_store_index(stores)

    ### Clean and resolve fields in transactions
    transactions = cleaner.resolve_field(transactions)
    transactions = cleaner.clean_revenue(transactions)
    transactions = cleaner.clean_transactions(transactions)

    ### Start processing transactional detail report
    new_transactions = copy.deepcopy(transactions)  # Create a deep copy of transactions to avoid modifying the original list

    # Enrich each transaction with store name and city, and remove shop_id
    for transaction in new_transactions:
        shop_id = transaction['shop_id'] # type: ignore
        store = cleaner.get_store(store_index, shop_id)
        transaction['shop_name'] = store[0]  # Add store name to transaction
        transaction['shop_city'] = store[1]  # Add store city to transaction
        del transaction['shop_id']  # Remove shop_id from transaction

    # Write the enriched transactions to a CSV report
    transaction_report = writer.Writer('TransactionalDetailReport.csv', new_transactions)
    transaction_report.write_report(new_transactions)

    ### Start processing store summary report
    store_transactions = []
    
    # Enrich each store with total units sold
    for store in stores:
        shop_id = store['shop_id']
        store_transactions = [t for t in transactions if t['shop_id'] == shop_id]
        store['total_units_sold'] = sum(t['units_sold'] for t in store_transactions)
        store['total_revenue'] = sum(t['revenue'] for t in store_transactions)
        store['total_transactions'] = sum(t['transactions'] for t in store_transactions)

    # Write the store summary to a CSV report
    store_report = writer.Writer("StoreSummaryReport.csv", stores)
    store_report.write_report(stores)

    logger.info('Reports generated successfully.')

if __name__ == "__main__":
    main()
