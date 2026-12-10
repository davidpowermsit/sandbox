LOG_FILE_CONTENT = """
*.amazon.co.uk    89
*.doubleclick.net    139
*.fbcdn.net    212
*.in-addr.arpa    384
1.client-channel.google.com    110
6.client-channel.google.com    45
a.root-servers.net    1059
apis.google.com    43
clients4.google.com    71
clients6.google.com    81
connect.facebook.net    68
edge-mqtt.facebook.com    56
graph.facebook.com    150
mail.google.com    128
mqtt-mini.facebook.com    47
ssl.google-analytics.com    398
star-mini.c10r.facebook.com    46
staticxx.facebook.com    48
www.facebook.com    178
www.google.com    162
www.google-analytics.com    127
www.googleapis.com    87
"""


TWO_PART_SUFFIXES = {"co.uk", "org.uk", "ac.uk", "com.au"}


def extract_registered_domain(url: str) -> str:
    parts = url.split(".")
    offset = -3 if ".".join(parts[-2:]) in TWO_PART_SUFFIXES else -2
    return ".".join(parts[offset:])


def count_domains(log_file: str, min_hits: int = 0) -> str:
    url_analysis: dict[str, int] = {}

    for line in log_file.strip().splitlines():
        fields = line.split()
        if len(fields) != 2:
            continue
        url, views = fields
        domain = extract_registered_domain(url)
        url_analysis[domain] = url_analysis.get(domain, 0) + int(views)

    return "\n".join(
        f"{url} ({views})"
        for url, views in sorted(url_analysis.items(), key=lambda kv: (-kv[1], kv[0]))
        if views >= min_hits
    )


def main() -> None:
    print(count_domains(LOG_FILE_CONTENT, 400))


if __name__ == "__main__":
    main()
