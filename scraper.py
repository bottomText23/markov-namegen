from bs4 import BeautifulSoup
import requests
import os
import json


def scrape():
    # get demonym from user
    demonym = input("demonym: ").lower()
    url = f"https://www.behindthename.com/names/usage/{demonym}/"
    filedir = os.path.dirname(__file__)
    m_outfile = f"{filedir}/input_data/m_{demonym}_names.json"
    f_outfile = f"{filedir}/input_data/f_{demonym}_names.json"
    pagenum = 1
    m_data = []
    f_data = []

    # get html of the website
    try:
        while True:
            webpage = requests.get(f"{url}{pagenum}")
            pagenum += 1
            soup = BeautifulSoup(webpage.text, "html.parser")
            names = soup.select("div.browsename")
            if len(names) == 0: break

            # parse name data
            for n in names:
                name = n.select_one("a.nll")
                if name.find("span"):
                    name = name.text.strip(" 0123456789")
                else:
                    name = name.text

                if n.select_one("span.masc"): m_data.append(name)
                if n.select_one("span.fem"):
                    f_data.append(name)

        # write data to file
        if len(m_data) > 0:
            with open(m_outfile, "w") as of:
                of.write(
                    json.dumps(
                        m_data,
                        indent=2,
                        ensure_ascii=False
                    )
                )
        if len(f_data) > 0:
            with open(f_outfile, "w") as of:
                of.write(
                    json.dumps(
                        f_data,
                        indent=2,
                        ensure_ascii=False
                    )
                )
        else: print(f"No data for '{demonym}' names found: {url}")

    except Exception as e:
        print(f"Error: {e}")


def main():
    scrape()


if __name__ == "__main__": main()