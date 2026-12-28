import os

from setuptools import setup

here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'README.md'), 'r', encoding='utf-8') as f:
    readme = f.read()

setup(
    name='scrapeit-cloud',
    version='2.0.0',
    description='Moved to hasdata-web-scraping-api, the HasData web scraping API client for Python',
    long_description=readme,
    long_description_content_type='text/markdown',
    keywords='web scraping, web scraping api, web scraper, scraper, proxy, headless browser, hasdata',
    project_urls={
        'Homepage': 'https://hasdata.com/apis/web-scraping-api?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python',
        'Documentation': 'https://docs.hasdata.com/apis/web-scraping-api/quickstart?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python',
        'Source': 'https://github.com/HasData/web-scraping-api-python',
    },
    author='HasData',
    author_email='info@hasdata.com',
    license='MIT',
    packages=['scrapeit_cloud'],
    classifiers=[
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    python_requires='>=3.8',
    install_requires=['hasdata-web-scraping-api>=2.0.0'],
)
