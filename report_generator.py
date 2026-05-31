"""Report generation module for multiple formats"""
import json
import logging
from typing import Dict, Any
from datetime import datetime
import pandas as pd
from pathlib import Path
from config import OUTPUT_DIR

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generate reports in multiple formats"""

    def __init__(self, analysis_data: Dict[str, Any]):
        self.data = analysis_data
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.output_dir = Path(OUTPUT_DIR)
        self.output_dir.mkdir(exist_ok=True)

    def generate_json_report(self, filename: str = None) -> str:
        """Generate JSON report"""
        if not filename:
            filename = f"instagram_analysis_{self.timestamp}.json"

        filepath = self.output_dir / filename

        try:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
            logger.info(f"JSON report generated: {filepath}")
            return str(filepath)
        except Exception as e:
            logger.error(f"Error generating JSON report: {e}")
            return None

    def generate_excel_report(self, filename: str = None) -> str:
        """Generate Excel report with multiple sheets"""
        if not filename:
            filename = f"instagram_analysis_{self.timestamp}.xlsx"

        filepath = self.output_dir / filename

        try:
            with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
                # User Profile Sheet
                profile_df = pd.DataFrame([self.data["user_profile"]])
                profile_df.to_excel(writer, sheet_name="User Profile", index=False)

                # Content Overview Sheet
                overview_df = pd.DataFrame([self.data["content_overview"]])
                overview_df.to_excel(writer, sheet_name="Content Overview", index=False)

                # Engagement Metrics Sheet
                engagement_df = pd.DataFrame([self.data["engagement_metrics"]])
                engagement_df.to_excel(writer, sheet_name="Engagement", index=False)

                # Content Types Sheet
                if self.data["content_types"]:
                    content_types_df = pd.DataFrame(self.data["content_types"]).T
                    content_types_df.to_excel(writer, sheet_name="Content Types")

                # Hashtag Analysis Sheet
                hashtag_data = self.data["hashtag_analysis"]
                if hashtag_data.get("hashtag_frequency"):
                    hashtag_df = pd.DataFrame(
                        list(hashtag_data["hashtag_frequency"].items()),
                        columns=["Hashtag", "Frequency"],
                    ).sort_values("Frequency", ascending=False)
                    hashtag_df.to_excel(writer, sheet_name="Hashtags", index=False)

                # Caption Analysis Sheet
                caption_analysis = self.data["caption_analysis"]
                caption_data = {
                    "Metric": [
                        "Total Captions",
                        "Avg Caption Length",
                        "Avg Words Per Caption",
                        "Captions with Emojis",
                    ],
                    "Value": [
                        caption_analysis.get("total_captions"),
                        round(caption_analysis.get("avg_caption_length", 0), 2),
                        round(caption_analysis.get("avg_words_per_caption", 0), 2),
                        caption_analysis.get("captions_with_emojis"),
                    ],
                }
                caption_df = pd.DataFrame(caption_data)
                caption_df.to_excel(writer, sheet_name="Caption Analysis", index=False)

                # Top Performing Content Sheet
                if self.data["top_performing_content"]:
                    top_content_df = pd.DataFrame(self.data["top_performing_content"])
                    top_content_df.to_excel(writer, sheet_name="Top Content", index=False)

                # Content Hooks Sheet
                hooks_data = self.data["content_hooks"]
                if hooks_data.get("top_engaging_hooks"):
                    hooks_df = pd.DataFrame(hooks_data["top_engaging_hooks"])
                    hooks_df.to_excel(writer, sheet_name="Content Hooks", index=False)

                # Posting Timing Sheet
                timing_data = self.data["posting_timing"]
                timing_df = pd.DataFrame(
                    {
                        "Metric": [
                            "Avg Posts Per Day",
                            "Total Days Span",
                        ],
                        "Value": [
                            round(timing_data.get("avg_posts_per_day", 0), 2),
                            timing_data.get("total_days_span"),
                        ],
                    }
                )
                timing_df.to_excel(writer, sheet_name="Posting Timing", index=False)

            logger.info(f"Excel report generated: {filepath}")
            return str(filepath)
        except Exception as e:
            logger.error(f"Error generating Excel report: {e}")
            return None

    def generate_csv_reports(self, prefix: str = None) -> list:
        """Generate CSV reports for each analysis section"""
        if not prefix:
            prefix = f"instagram_{self.timestamp}"

        generated_files = []

        try:
            # User Profile CSV
            profile_df = pd.DataFrame([self.data["user_profile"]])
            profile_file = self.output_dir / f"{prefix}_profile.csv"
            profile_df.to_csv(profile_file, index=False, encoding="utf-8")
            generated_files.append(str(profile_file))

            # Content Overview CSV
            overview_df = pd.DataFrame([self.data["content_overview"]])
            overview_file = self.output_dir / f"{prefix}_overview.csv"
            overview_df.to_csv(overview_file, index=False, encoding="utf-8")
            generated_files.append(str(overview_file))

            # Engagement CSV
            engagement_df = pd.DataFrame([self.data["engagement_metrics"]])
            engagement_file = self.output_dir / f"{prefix}_engagement.csv"
            engagement_df.to_csv(engagement_file, index=False, encoding="utf-8")
            generated_files.append(str(engagement_file))

            # Hashtags CSV
            hashtag_data = self.data["hashtag_analysis"]
            if hashtag_data.get("hashtag_frequency"):
                hashtag_df = pd.DataFrame(
                    list(hashtag_data["hashtag_frequency"].items()),
                    columns=["Hashtag", "Frequency"],
                ).sort_values("Frequency", ascending=False)
                hashtag_file = self.output_dir / f"{prefix}_hashtags.csv"
                hashtag_df.to_csv(hashtag_file, index=False, encoding="utf-8")
                generated_files.append(str(hashtag_file))

            # Top Content CSV
            if self.data["top_performing_content"]:
                top_content_df = pd.DataFrame(self.data["top_performing_content"])
                top_content_file = self.output_dir / f"{prefix}_top_content.csv"
                top_content_df.to_csv(top_content_file, index=False, encoding="utf-8")
                generated_files.append(str(top_content_file))

            logger.info(f"CSV reports generated: {generated_files}")
            return generated_files

        except Exception as e:
            logger.error(f"Error generating CSV reports: {e}")
            return []

    def generate_pdf_report(self, filename: str = None) -> str:
        """Generate PDF report (basic version)"""
        if not filename:
            filename = f"instagram_analysis_{self.timestamp}.pdf"

        filepath = self.output_dir / filename

        try:
            from reportlab.lib.pagesizes import letter, A4
            from reportlab.lib import colors
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
            from reportlab.lib.units import inch

            doc = SimpleDocTemplate(str(filepath), pagesize=letter)
            elements = []
            styles = getSampleStyleSheet()

            # Title
            title = Paragraph(
                f"<b>Instagram Content Analysis Report</b>",
                styles["Heading1"],
            )
            elements.append(title)
            elements.append(Spacer(1, 0.2 * inch))

            # User Profile Section
            profile_data = self.data["user_profile"]
            elements.append(Paragraph("<b>User Profile</b>", styles["Heading2"]))
            profile_table_data = [
                ["Username", profile_data.get("username", "N/A")],
                ["Name", profile_data.get("name", "N/A")],
                ["Followers", str(profile_data.get("followers", 0))],
                ["Following", str(profile_data.get("follows", 0))],
            ]
            profile_table = Table(profile_table_data)
            profile_table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
                        ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
                        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                        ("FONTSIZE", (0, 0), (-1, -1), 10),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                        ("GRID", (0, 0), (-1, -1), 1, colors.black),
                    ]
                )
            )
            elements.append(profile_table)
            elements.append(Spacer(1, 0.3 * inch))

            # Content Overview Section
            overview_data = self.data["content_overview"]
            elements.append(Paragraph("<b>Content Overview</b>", styles["Heading2"]))
            overview_table_data = [
                ["Metric", "Value"],
                ["Total Posts", str(overview_data.get("total_posts", 0))],
                ["Total Likes", str(overview_data.get("total_likes", 0))],
                ["Total Comments", str(overview_data.get("total_comments", 0))],
                ["Avg Likes Per Post", f"{overview_data.get('avg_likes_per_post', 0):.2f}"],
                ["Avg Comments Per Post", f"{overview_data.get('avg_comments_per_post', 0):.2f}"],
            ]
            overview_table = Table(overview_table_data)
            overview_table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                        ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
                        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                        ("FONTSIZE", (0, 0), (-1, -1), 10),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                        ("GRID", (0, 0), (-1, -1), 1, colors.black),
                    ]
                )
            )
            elements.append(overview_table)
            elements.append(Spacer(1, 0.3 * inch))

            # Build PDF
            doc.build(elements)
            logger.info(f"PDF report generated: {filepath}")
            return str(filepath)

        except ImportError:
            logger.error("reportlab not installed. Install with: pip install reportlab")
            return None
        except Exception as e:
            logger.error(f"Error generating PDF report: {e}")
            return None
