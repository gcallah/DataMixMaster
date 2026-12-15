#!/usr/bin/env python3
"""
Build the DataMixMaster GitHub Pages site into site/.

The pages explain how DataMixMaster combines data sets that don't line up.
Their text lives in PAGES below; shared assets (style.css, logo, share image)
live in site-src/.

Run from the repo root:  python3 bin/build_site.py   (or: make site)
"""
import html
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'site')
SITE_SRC = os.path.join(ROOT, 'site-src')
REPO_URL = 'https://github.com/gcallah/DataMixMaster'
SITE_URL = 'https://gcallah.github.io/DataMixMaster/'
AUTHOR = 'Gene Callahan'
AUTHOR_URL = 'https://gcallah.github.io/'

ASSETS = ['style.css', 'logo.png', 'og.png']


PIPELINE_SVG = """
<svg viewBox="0 0 960 300" role="img" aria-labelledby="pipe-title pipe-desc">
  <title id="pipe-title">Three mismatched series become one weekly table</title>
  <desc id="pipe-desc">A daily case count, a weekly claims series and a daily
  job-postings index each pass through an alignment step and are joined on
  their dates into one weekly table.</desc>
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7"
            markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#545a7a"/>
    </marker>
  </defs>
  <g font-family="system-ui, sans-serif" font-size="14" fill="#161b3d">
    <!-- sources -->
    <g>
      <rect x="10" y="20" width="230" height="64" rx="6" fill="#f4f6fd" stroke="#6b7dd5"/>
      <text x="24" y="46" font-weight="600">Covid cases (CDC)</text>
      <text x="24" y="68" fill="#545a7a">daily · counts</text>
      <rect x="10" y="118" width="230" height="64" rx="6" fill="#f4f6fd" stroke="#6b7dd5"/>
      <text x="24" y="144" font-weight="600">Jobless claims (FRED)</text>
      <text x="24" y="166" fill="#545a7a">weekly · counts</text>
      <rect x="10" y="216" width="230" height="64" rx="6" fill="#f4f6fd" stroke="#6b7dd5"/>
      <text x="24" y="242" font-weight="600">Job postings, all states</text>
      <text x="24" y="264" fill="#545a7a">daily · % change</text>
    </g>
    <!-- align -->
    <rect x="330" y="20" width="300" height="260" rx="8" fill="#ffffff" stroke="#26ce78" stroke-width="2"/>
    <text x="350" y="52" font-weight="700" font-size="15">Align each series</text>
    <text x="350" y="86">Sum daily counts into weeks</text>
    <text x="350" y="114">Keep claims as they are</text>
    <text x="350" y="142">Keep only Texas rows</text>
    <text x="350" y="170">Shift dates one day to line up</text>
    <text x="350" y="198">Cast types, rename, format</text>
    <text x="350" y="242" fill="#545a7a">all on a 7-day calendar</text>
    <text x="350" y="262" fill="#545a7a">starting 2020-02-01</text>
    <!-- arrows in -->
    <line x1="240" y1="52" x2="326" y2="100" stroke="#545a7a" stroke-width="1.5" marker-end="url(#arrow)"/>
    <line x1="240" y1="150" x2="326" y2="150" stroke="#545a7a" stroke-width="1.5" marker-end="url(#arrow)"/>
    <line x1="240" y1="248" x2="326" y2="200" stroke="#545a7a" stroke-width="1.5" marker-end="url(#arrow)"/>
    <!-- join -->
    <line x1="630" y1="150" x2="706" y2="150" stroke="#545a7a" stroke-width="1.5" marker-end="url(#arrow)"/>
    <text x="640" y="140" fill="#545a7a" font-size="12">join on date</text>
    <rect x="710" y="60" width="240" height="180" rx="6" fill="#f4f6fd" stroke="#6b7dd5"/>
    <text x="726" y="88" font-weight="700">One weekly table</text>
    <line x1="726" y1="102" x2="934" y2="102" stroke="#dde1f0"/>
    <text x="726" y="124" fill="#545a7a" font-size="13">week · cases · deaths ·</text>
    <text x="726" y="144" fill="#545a7a" font-size="13">claims · postings</text>
    <rect x="726" y="160" width="208" height="12" rx="2" fill="#dde1f0"/>
    <rect x="726" y="180" width="208" height="12" rx="2" fill="#dde1f0"/>
    <rect x="726" y="200" width="208" height="12" rx="2" fill="#dde1f0"/>
    <text x="726" y="230" fill="#0f7a45" font-size="13">CSV · JSON · HTML</text>
  </g>
</svg>
"""

INDEX = f"""
<section class="hero">
  <p class="eyebrow">Open-source data combining</p>
  <h1>Combine data sets that were <span class="hl">never meant to fit together</span>.</h1>
  <p class="lede">DataMixMaster pulls series from FRED, the World Bank, Statistics
  Canada, NOAA, Intrinio and your own CSV files. It puts them all on one
  calendar, converts each value in the way that suits what it measures, and joins
  them into a single table.</p>
  <div class="actions">
    <a class="btn primary" href="how-it-works.html">See how it works</a>
    <a class="btn secondary" href="sources.html">See the data sources</a>
  </div>
</section>

<section>
  <h2>Why combining data is hard</h2>
  <p>The question is usually simple: did jobless claims rise with Covid cases?
  Do housing starts follow interest rates? The work of answering it is not,
  because no two sources agree on how to publish a number.</p>
  <div class="grid">
    <div class="card"><h3>Different frequencies</h3>
      <p>Cases are daily, claims are weekly, unemployment is monthly, GDP is
      quarterly. Rows don't line up, so you can't simply put the columns side by side.</p></div>
    <div class="card"><h3>Different meanings</h3>
      <p>A monthly total should be summed into a quarter. A rate should be
      averaged. A running total should take its last value. Treat them all the
      same and the numbers come out wrong.</p></div>
    <div class="card"><h3>Different calendars</h3>
      <p>One source dates a week by its first day, another by its last. A
      one-day offset is enough to make every row miss its partner.</p></div>
    <div class="card"><h3>Different names and gaps</h3>
      <p>Two sources both call their column <code>value</code>. One has gaps
      the other doesn't. Somebody has to decide what goes in the holes.</p></div>
  </div>
</section>

<section>
  <h2>What DataMixMaster does about it</h2>
  <div class="grid">
    <div class="card fix"><h3>One target frequency</h3>
      <p>Pick daily, weekly, monthly, quarterly or annual. Every series is
      converted to it, whether it starts out more or less frequent.</p></div>
    <div class="card fix"><h3>Conversion by meaning</h3>
      <p>Each column carries a <em>domain</em>, such as total, cumulative,
      percent change or rate. The domain decides how its values are summed,
      averaged, compounded, divided or carried forward.
      <a href="how-it-works.html#domains">See the rules</a>.</p></div>
    <div class="card fix"><h3>Aligned dates</h3>
      <p>Choose where periods start, shift a series' dates, and say whether
      each period is labelled by its first or last day.</p></div>
    <div class="card fix"><h3>Clean joins</h3>
      <p>Series are joined on their dates. Clashing column names are told
      apart automatically. Missing values are dropped, kept, zeroed or filled
      from a neighbouring row, whichever you choose.</p></div>
  </div>
</section>

<section>
  <h2>An example: Covid and jobs in Texas</h2>
  <p>This example program ships in the repository. It combines three
  sources that share nothing but the calendar: daily Covid case and death
  counts from the CDC, weekly initial jobless claims from FRED, and a daily
  job-postings index covering every state.</p>
  <figure class="diagram">{PIPELINE_SVG}
    <figcaption>Each series is shaped on its own. The results are then joined on
    their dates into one weekly table. Change <code>STATE_ABBR</code>,
    <code>FULL_STATE</code> and <code>FIPS</code> to run the same report for
    another state.</figcaption>
  </figure>
  <p>The whole program is about thirty lines of YAML:
  <a href="REPO_URL/blob/master/queries/covid_jobless_claims.yaml">queries/covid_jobless_claims.yaml</a>.</p>
</section>

<section>
  <h2>Two ways to use it</h2>
  <div class="pair">
    <div>
      <h3>Ask the API</h3>
      <p>Pass the catalogue IDs of the data sets you want, plus a frequency, a
      missing-data rule and a format. You get back the joined table:</p>
<pre><code>GET /Reports/create?api_ids=&lt;id&gt;,&lt;id&gt;
    &amp;freq=1Q&amp;missing-data=PREV&amp;fmt=csv</code></pre>
      <p><code>GET /APIData/list</code> lists the catalogue.</p>
    </div>
    <div>
      <h3>Write an AQL program</h3>
      <p>For full control, describe the report in AQL. AQL is a small YAML
      language: filter rows, convert columns one by one, rename and format them,
      shift dates, then set what happens after the join.</p>
    </div>
  </div>
</section>
"""

HOW = """
<section>
  <p class="eyebrow">How it works</p>
  <h1>From many sources to one table</h1>
  <p class="lede">Every report runs the same pipeline: fetch each data set,
  shape it, convert it to a common frequency, join everything on the date, then
  finish and deliver the result.</p>
</section>

<section>
  <h2>The pipeline</h2>
  <ol class="steps">
    <li><h3>Fetch</h3>
      <p>Each data set in the catalogue records where its data comes from (a
      FRED series, a World Bank indicator, a CSV URL, and so on). It also
      records which column holds the values, how often the data is published,
      and what kind of quantity it is. <a href="sources.html">See the sources</a>.</p></li>
    <li><h3>Shape</h3>
      <p>Optionally keep only the rows you want (for example
      <code>statefips == 48</code>), set column types, shift the dates, and
      rename or format columns.</p></li>
    <li><h3>Convert the frequency</h3>
      <p>Every column is converted to the report's frequency. The default rule
      comes from the column's domain (below). An AQL program can override it
      for any column with its own function, and say which end of each period
      is closed and which end labels it.</p></li>
    <li><h3>Join</h3>
      <p>The data sets are joined on their date key with an outer join, so a
      date that appears in any source is kept. The join needs the data sets to
      share a frequency and at least one date. If two data sets use the same
      column name, each copy gets <em>(from &lt;data set name&gt;)</em> added.</p></li>
    <li><h3>Finish</h3>
      <p>Set a title, drop rows before a start date, handle missing values,
      and sort.</p></li>
    <li><h3>Deliver</h3>
      <p>Return the table as JSON, CSV, or an HTML table with footnotes, or
      save it as a report to view again later.</p></li>
  </ol>
</section>

<section id="domains">
  <h2>Conversion follows meaning</h2>
  <p>Converting a series to another frequency is only correct if the
  conversion suits what the numbers measure. Each column's <em>domain</em>
  picks the rule:</p>
  <div class="table-wrap"><table>
    <thead><tr><th>Domain</th><th>To a longer period (e.g. month → quarter)</th><th>To a shorter period (e.g. quarter → month)</th></tr></thead>
    <tbody>
      <tr><td>total</td><td>Sum the shorter periods</td><td>Divide the longer period's value evenly</td></tr>
      <tr><td>cumulative</td><td>Take the last value</td><td>Interpolate linearly between periods</td></tr>
      <tr><td>percent change</td><td>Compound the changes</td><td>Divide evenly, as for totals</td></tr>
      <tr><td>percentage, price, index, average, rate, ratio, rating, ranking</td><td>Average the shorter periods</td><td>Repeat the longer period's value</td></tr>
    </tbody>
  </table></div>
  <p>Here is one quarter of monthly figures converted under four
  domains:</p>
  <div class="table-wrap"><table>
    <thead><tr><th>Domain</th><th class="num">Jan</th><th class="num">Feb</th><th class="num">Mar</th><th class="num">Q1</th><th>Rule</th></tr></thead>
    <tbody>
      <tr><td>total</td><td class="num">1</td><td class="num">2</td><td class="num">4</td><td class="num">7</td><td>sum</td></tr>
      <tr><td>rate</td><td class="num">1</td><td class="num">2</td><td class="num">4</td><td class="num">2.33</td><td>mean</td></tr>
      <tr><td>cumulative</td><td class="num">1</td><td class="num">2</td><td class="num">4</td><td class="num">4</td><td>last</td></tr>
      <tr><td>percent change</td><td class="num">1%</td><td class="num">2%</td><td class="num">4%</td><td class="num">7.14%</td><td>1.01 × 1.02 × 1.04 − 1</td></tr>
    </tbody>
  </table></div>
  <p class="note">Summing a monthly rate into a quarter, or averaging monthly
  totals, gives a number that looks plausible and is wrong. Setting the domain
  once on the data set prevents that in every report that uses it.</p>
</section>

<section>
  <h2>Frequencies</h2>
  <div class="table-wrap"><table>
    <thead><tr><th>Code</th><th>Frequency</th></tr></thead>
    <tbody>
      <tr><td><code>1D</code></td><td>Daily</td></tr>
      <tr><td><code>7D</code></td><td>Weekly</td></tr>
      <tr><td><code>1M</code></td><td>Monthly (the default)</td></tr>
      <tr><td><code>1Q</code></td><td>Quarterly</td></tr>
      <tr><td><code>1Y</code></td><td>Annual</td></tr>
    </tbody>
  </table></div>
</section>

<section>
  <h2>Missing data</h2>
  <p>After the join, some dates will have values in one column and not in
  another. Choose what happens:</p>
  <div class="table-wrap"><table>
    <thead><tr><th>Setting</th><th>Effect</th></tr></thead>
    <tbody>
      <tr><td><code>REMOVE</code></td><td>Drop any row with a missing value (the default)</td></tr>
      <tr><td><code>LEAVE</code></td><td>Keep the row with the gap</td></tr>
      <tr><td><code>ZERO</code></td><td>Fill the gap with zero</td></tr>
      <tr><td><code>PREV</code></td><td>Use the previous row's value</td></tr>
      <tr><td><code>NEXT</code></td><td>Use the next row's value</td></tr>
    </tbody>
  </table></div>
  <p>AQL also accepts <code>strip_nan</code> (same as <code>REMOVE</code>)
  and <code>no_filter</code> (same as <code>LEAVE</code>).</p>
</section>

<section>
  <h2>Output</h2>
  <div class="table-wrap"><table>
    <thead><tr><th><code>fmt</code></th><th>You get</th></tr></thead>
    <tbody>
      <tr><td><code>json</code></td><td>The table as JSON (the default)</td></tr>
      <tr><td><code>csv</code></td><td>A CSV file, ready for a spreadsheet</td></tr>
      <tr><td><code>html</code></td><td>An HTML table with footnotes</td></tr>
      <tr><td><code>ptml</code></td><td>A complete HTML page around that table</td></tr>
    </tbody>
  </table></div>
</section>
"""


SOURCES = """
<section>
  <p class="eyebrow">Sources</p>
  <h1>Where the data comes from</h1>
  <p class="lede">The catalogue is a list of data sets. Each one records where
  its numbers come from and how to read them, so any of them can be joined with
  any other.</p>
</section>

<section>
  <h2>Source types</h2>
  <div class="table-wrap"><table>
    <thead><tr><th>Type</th><th>What it reads</th></tr></thead>
    <tbody>
      <tr><td><code>FRED</code></td><td>Economic series from the Federal Reserve Bank of St. Louis: rates, employment, prices, claims and more.</td></tr>
      <tr><td><code>WBANK</code></td><td>World Bank indicators by country.</td></tr>
      <tr><td><code>STATCAN</code></td><td>Statistics Canada tables.</td></tr>
      <tr><td><code>NCEI</code></td><td>Climate and weather data from NOAA's National Centers for Environmental Information.</td></tr>
      <tr><td><code>Intrinio</code></td><td>Financial market data from Intrinio.</td></tr>
      <tr><td><code>CSVURL</code></td><td>Any CSV published at a URL.</td></tr>
      <tr><td><code>CSVFILE</code></td><td>A CSV file of your own.</td></tr>
    </tbody>
  </table></div>
  <p>Adding a data set means filling in the form for its type: the source's ID
  for the series, which column holds the values, how often it is published and
  its domain. From then on it can be used in any report.</p>
</section>

<section>
  <h2>What each data set records</h2>
  <div class="grid">
    <div class="card"><h3>Where</h3><p>Source type and the series ID or URL.</p></div>
    <div class="card"><h3>What</h3><p>Which column holds the data, its units, and its domain (total, rate, percent change…).</p></div>
    <div class="card"><h3>When</h3><p>How often it is published, and how its dates are written.</p></div>
    <div class="card"><h3>Context</h3><p>A category, so the catalogue can be browsed by topic.</p></div>
  </div>
</section>

<section>
  <h2>Reference data</h2>
  <p>Combining data often means combining geographies too. DataMixMaster
  includes reference tables that link codes to places. These are served by the
  <code>/GeoData</code> endpoints:</p>
  <ul>
    <li>US regions, divisions, states, counties, metropolitan statistical
    areas and census tracts, with the links between them.</li>
    <li>Canadian regions and provinces.</li>
    <li>UN regions, subregions and countries.</li>
  </ul>
  <p>Area median income figures are served by <code>/DMMData</code>.</p>
  <p>The job-postings example uses this kind of data: it filters a national
  data set to one state by its FIPS code.</p>
</section>
"""

PAGES = [
    # (file, nav label, <title>, description, body)
    ('index.html', 'Home', 'DataMixMaster: combine data sets that don’t line up',
     'DataMixMaster joins series from FRED, the World Bank, Statistics Canada, '
     'NOAA and your own files into one table, converting each to a common '
     'frequency by what it measures.', INDEX),
    ('how-it-works.html', 'How it works', 'How DataMixMaster works',
     'The pipeline from many sources to one table: fetch, shape, convert '
     'frequency by domain, join, finish and deliver.', HOW),
    ('sources.html', 'Sources', 'Data sources · DataMixMaster',
     'FRED, World Bank, Statistics Canada, NOAA, Intrinio and CSV sources, '
     'plus geographic reference data.', SOURCES),
]


def page(fname, title, descr, body):
    nav = '\n'.join(
        f'      <a href="{f}"'
        + (' aria-current="page"' if f == fname else '')
        + f'>{html.escape(label)}</a>'
        for f, label, *_ in PAGES
    ) + f'\n      <a href="{REPO_URL}">GitHub</a>'
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(descr)}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(descr)}">
  <meta property="og:image" content="{SITE_URL}og.png">
  <meta property="og:url" content="{SITE_URL}{'' if fname == 'index.html' else fname}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header">
  <div class="inner">
    <a class="brand" href="index.html"><img src="logo.png" alt="DataMixMaster" width="238" height="28"></a>
    <nav class="site-nav" aria-label="Main">
{nav}
    </nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="inner">
    <span>DataMixMaster is open source: <a href="{REPO_URL}">gcallah/DataMixMaster</a></span>
    <span>By <a href="{AUTHOR_URL}">{AUTHOR}</a></span>
  </div>
</footer>
</body>
</html>
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for asset in ASSETS:
        shutil.copy2(os.path.join(SITE_SRC, asset), os.path.join(OUT, asset))
    for fname, _label, title, descr, body in PAGES:
        body = body.replace('REPO_URL', REPO_URL)
        with open(os.path.join(OUT, fname), 'w') as f:
            f.write(page(fname, title, descr, body))
        print(f'wrote site/{fname}')
    # GitHub Pages: serve files as-is, no Jekyll processing.
    open(os.path.join(OUT, '.nojekyll'), 'w').close()


if __name__ == '__main__':
    main()
