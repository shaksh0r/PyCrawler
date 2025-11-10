from dataclasses import dataclass
from urllib.parse import urljoin, urlparse, ParseResult, urlunparse


@dataclass(frozen=True,slots=True)
class URL:
    url:ParseResult

    def __post_init__(self):
        assert self.url.scheme in ('https','http')

    def join(self,extension):
        unparsedUrl = urlunparse(self.url)
        joinedUrl = urljoin(unparsedUrl,extension)

        return URL(urlparse(joinedUrl))

    def __eq__(self, other):
        if isinstance(other, URL):
            return self.url == other.url
        return NotImplemented

    def __hash__(self):
        return hash(self.url)

    def __repr__(self):
       return f"URl(url=ParseResult(scheme='{self.url.scheme}',netloc='{self.url.netloc}', path='{self.url.path}', params='{self.url.params}',query='{self.url.query}',fragment='{self.url.fragment}'"

    def __str__(self):
        return urlunparse(self.url)





