from cinemind.parser import clean_title, extract_year

titles = [
    "Batman (1989)",
    "King Kong (1933)",
    "Movie Without Year",
    "Movie (abcd)",
    "Movie ()",
]


def test_title(title: str) -> None:
    print(f"Original: {title}")
    print(f"Clean title: {clean_title(title)}")
    print(f"Year: {extract_year(title)}")
    print("-" * 30)


test_title("Batman (1989)")
test_title("King Kong (1933)")
test_title("Movie Without Year")
test_title("Movie (abcd)")
test_title("Movie ()")
