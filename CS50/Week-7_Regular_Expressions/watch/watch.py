import re
import sys


def main():
    print(parse(input("HTML: ")),end="")

# <iframe src="http://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
# Convert "https://www.youtube.com/embed/xvFZjo5PgG0" shorter, 
# shareable youtu.be URLs (e.g., https://youtu.be/xvFZjo5PgG0

def parse(s:str):
    output = None
    html_pattern = r"^<iframe.*src=(.*).*></iframe>$"
    if match_html := re.search(html_pattern,s):
        src = match_html.group(1)
        #print(src)
        url_pattern = r'"(https?://)(?:www\.)?youtube\.com/embed/([a-zA-Z0-9]{11})"'
        if match := re.search(url_pattern,src):
            protocol = match.group(1)
            url = match.group(2)
    #       remove_quotation_marks = re.sub('"','',url)
    #       remove_embed = re.sub(r"/embed","",remove_quotation_marks)
    #       rename_domain = re.sub(r"youtube\.com","youtu.be",remove_embed)
            output = f"https://youtu.be/{url}"
        
    return output
...


if __name__ == "__main__":
    main()