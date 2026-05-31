"""Main application entry point"""
import logging
import sys
from pathlib import Path
from instagram_api import InstagramAPI
from data_processor import DataProcessor
from report_generator import ReportGenerator
from config import INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_BUSINESS_ACCOUNT_ID, LOGS_DIR

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(Path(LOGS_DIR) / "app.log"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)


def main():
    """Main application flow"""
    logger.info("="*50)
    logger.info("Instagram Content Analyzer Started")
    logger.info("="*50)

    # Validate credentials
    if not INSTAGRAM_ACCESS_TOKEN or not INSTAGRAM_BUSINESS_ACCOUNT_ID:
        logger.error("❌ Missing Instagram credentials. Please configure .env file")
        logger.error("   Set INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_BUSINESS_ACCOUNT_ID")
        return

    logger.info("✓ Credentials configured")

    # Initialize API client
    logger.info("Initializing Instagram API client...")
    api_client = InstagramAPI()

    # Fetch user info to verify connection
    user_info = api_client.get_user_info()
    if not user_info:
        logger.error("❌ Failed to connect to Instagram API")
        logger.error("   Please verify your access token and business account ID")
        return

    logger.info(f"✓ Connected as: @{user_info.get('username')}")

    # Process data
    logger.info("Processing Instagram content data...")
    processor = DataProcessor(api_client)
    analysis_data = processor.fetch_and_process()

    if not analysis_data:
        logger.error("❌ Failed to process data")
        return

    logger.info("✓ Data processing completed")

    # Display summary
    logger.info("\n" + "="*50)
    logger.info("ANALYSIS SUMMARY")
    logger.info("="*50)

    overview = analysis_data.get("content_overview", {})
    logger.info(f"Total Posts: {overview.get('total_posts', 0)}")
    logger.info(f"Total Likes: {overview.get('total_likes', 0)}")
    logger.info(f"Total Comments: {overview.get('total_comments', 0)}")
    logger.info(f"Avg Engagement: {overview.get('total_engagement', 0) / max(overview.get('total_posts', 1), 1):.2f}")

    # Generate reports
    logger.info("\n" + "="*50)
    logger.info("GENERATING REPORTS")
    logger.info("="*50)

    report_gen = ReportGenerator(analysis_data)

    # Ask user for output format
    print("\nChoose output format(s):")
    print("1. JSON")
    print("2. Excel")
    print("3. CSV")
    print("4. PDF")
    print("5. All")

    choice = input("\nEnter your choice (1-5): ").strip()

    if choice == "1" or choice == "5":
        json_file = report_gen.generate_json_report()
        if json_file:
            logger.info(f"✓ JSON report: {json_file}")

    if choice == "2" or choice == "5":
        excel_file = report_gen.generate_excel_report()
        if excel_file:
            logger.info(f"✓ Excel report: {excel_file}")

    if choice == "3" or choice == "5":
        csv_files = report_gen.generate_csv_reports()
        if csv_files:
            logger.info(f"✓ CSV reports generated: {len(csv_files)} files")
            for file in csv_files:
                logger.info(f"  - {file}")

    if choice == "4" or choice == "5":
        pdf_file = report_gen.generate_pdf_report()
        if pdf_file:
            logger.info(f"✓ PDF report: {pdf_file}")

    logger.info("\n" + "="*50)
    logger.info("✓ Analysis completed successfully!")
    logger.info("✓ Reports saved to: output/ directory")
    logger.info("="*50)


if __name__ == "__main__":
    main()
