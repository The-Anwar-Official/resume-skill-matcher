import argparse, pathlib, sys
from .matcher import match, render_markdown
def main() -> int:
    p = argparse.ArgumentParser(description="Compare resume text with a job description")
    p.add_argument("resume"); p.add_argument("job"); p.add_argument("-o","--output")
    a = p.parse_args()
    result = match(pathlib.Path(a.resume).read_text(), pathlib.Path(a.job).read_text())
    report = render_markdown(result)
    if a.output: pathlib.Path(a.output).write_text(report)
    print(report)
    return 0
if __name__ == "__main__": sys.exit(main())
