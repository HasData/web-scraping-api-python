import os

from setuptools import setup

about = {}
here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'web_scraping_api', '__version__.py'), 'r', encoding='utf-8') as f:
    exec(f.read(), about)
with open(os.path.join(here, 'README.md'), 'r', encoding='utf-8') as f:
    readme = f.read()

setup(
    name='hasdata-web-scraping-api',
    version=about['__version__'],
    description='Web scraping API client for Python: get any page as HTML, Markdown or JSON',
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
    packages=['web_scraping_api'],
    classifiers=[
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    python_requires='>=3.8',
    install_requires=['requests'],
)
