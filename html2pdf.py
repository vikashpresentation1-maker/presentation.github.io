#!/usr/bin/env python3
import asyncio
from playwright.async_api import async_playwright
from pathlib import Path
import os

async def html_to_pdf():
    # Get the current directory
    current_dir = Path(__file__).parent
    
    # Define file paths
    html_file = current_dir / "main.html"
    pdf_file = current_dir / "presentation.pdf"
    
    # Check if HTML file exists
    if not html_file.exists():
        print(f"Error: {html_file} not found in {current_dir}")
        return
    
    # Convert to file URL for proper loading of local resources
    file_url = f"file://{html_file.absolute()}"
    
    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        try:
            print(f"Loading {html_file}...")
            
            # Navigate to the HTML file
            await page.goto(file_url)
            
            # Wait a bit for any animations or dynamic content to load
            await page.wait_for_timeout(2000)
            
            print("Converting to PDF...")
            
            # Generate PDF with options
            await page.pdf(
                path=str(pdf_file),
                format='A4',
                margin={
                    'top': '0.5in',
                    'right': '0.5in',
                    'bottom': '0.5in',
                    'left': '0.5in'
                },
                print_background=True,  # Include background colors/images
                prefer_css_page_size=True
            )
            
            print(f"✅ Successfully created: {pdf_file}")
            
        except Exception as e:
            print(f"❌ Error converting to PDF: {e}")
            
        finally:
            await browser.close()

def main():
    try:
        asyncio.run(html_to_pdf())
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure playwright is installed: pip install playwright")
        print("2. Install browser: playwright install chromium")
        print("3. Check that main.html exists in the same directory")

if __name__ == "__main__":
    main()