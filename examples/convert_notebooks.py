import subprocess
import os

def convert_notebooks_to_markdown(notebook_files):
    """
    Converts a list of .ipynb files to .md format using jupyter nbconvert
    and places the output in the ../doc_maker/source directory.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    target_dir = os.path.join(os.path.dirname(script_dir), "docs_maker", "source")
    
    for notebook in notebook_files:
        if not os.path.exists(notebook):
            print(f"Error: {notebook} not found in current folder.")
            continue
        try:

            subprocess.run(
                [
                    "jupyter", 
                    "nbconvert", 
                    "--to", "markdown", 
                    notebook, 
                    "--output-dir", target_dir
                ],
                check=True,
                capture_output=True,
                text=True
            )
            
        except subprocess.CalledProcessError as e:
            print(f"Failed to convert {notebook}.")
            print(f"Error: {e.stderr}")
        except FileNotFoundError:
            break

if __name__ == "__main__":
    files_to_convert = [
        "how_to_install.ipynb",
        "how_to_run.ipynb",
        "Method_Overview.ipynb"
    ]
    
    convert_notebooks_to_markdown(files_to_convert)