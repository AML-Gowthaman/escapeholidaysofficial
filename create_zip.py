import shutil
import os

source_dir = 'original_site'
output_filename = 'EscapeHolidays_Final'

if os.path.exists(source_dir):
    shutil.make_archive(output_filename, 'zip', source_dir)
    print(f"\n--- SUCCESS! ---")
    print(f"Created: {output_filename}.zip")
    print(f"You can now upload this ZIP file directly to Netlify or Vercel.")
else:
    print(f"Error: Could not find the '{source_dir}' folder.")
