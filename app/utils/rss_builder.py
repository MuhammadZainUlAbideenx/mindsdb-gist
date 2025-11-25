from datetime import datetime

def build_rss_feed(gists):
    items = ""
    for gist in gists:
        items += f"""
        <item>
            <title>{gist.get('description', 'No description')}</title>
            <link>{gist.get('html_url')}</link>
            <pubDate>{gist.get('created_at')}</pubDate>
        </item>
        """

    rss_feed = f"""
    <rss version="2.0">
        <channel>
            <title>User Gists</title>
            <link>https://github.com</link>
            <description>RSS Feed of Gists</description>
            {items}
        </channel>
    </rss>
    """
    return rss_feed
