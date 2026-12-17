## Deployment copy

The VS Code `Deploy` task uses `copy_minified.py` to prepare a temporary site
before mirroring it to `project.deploy` with robocopy. JS, CSS and JSON sources
are omitted when a matching `.min` file exists. Other assets are preserved.
References to minified files are maintained directly in the HTML and JS sources.
Mirroring removes previously deployed sources as well.

## Dataset changelog

The VS Code `Deploy` task runs `Generate Changelog` before minification and copying
the site. To regenerate it manually, run this command from the repository root:

```powershell
npm run changelog
```

In VS Code, use **Terminal > Run Task > Generate Changelog** for the same action.
Both regenerate `ptu/data/changelog.min.json` independently of deployment.
Python must be installed and available as `python`. You can also call it directly:

```powershell
python py/deploy/generate_changelog.py ptu
```

Browse `/ptu/changelog.html`, or use `?compare=homebrew` to select Homebrew.
The page reads the generated `ptu/data/changelog.min.json`. Its JavaScript and CSS
follow the existing `Minify JS` and `Minify CSS` deployment steps.

The report compares the current Community and Homebrew datasets against Core;
it does not track earlier deployments. All nine site sections and both keyword
collections are included. Shared sources are resolved from each dataset's HTML
pages. Pokédex sources are combined from each preset's directory, excluding
minified copies. FanDex and derived Pokésheets exports are separate from the
three datasets and are not compared.

Records match by name, or species and form for Pokémon. Nested move lists match
by move name when unique, showing the specific moves and fields changed. Features are
grouped into one entry per class, with feature and branch details inside each entry.
Class and branch metadata changes are included in the same class entry. Feature
counts and change-type filters apply to whole classes: a class present in both
datasets is modified when any of its features, branches or metadata changes.
Within an open class, feature and branch details start collapsed and can be opened
individually or together. Comparisons use compact tables with one set of column
headings. Named records within full entries can also be expanded individually.
Entries, fields, branches and named lists follow the selected dataset's source
order; removed elements are appended in their original Core order. Pokédex files
follow preset order (Core, Alola, Galar, Hisui, Paldea).
Items and statuses retain their categories. Object key order
and named record order do not create differences. Other lists retain their
order. Missing values are distinguished from `null` and empty strings. The
generator fails on missing sources, invalid JSON or ambiguous record identities.
Output is deterministic and does not add timestamps that would cause empty deploys.

Run the generator tests:

```powershell
python -m unittest discover -s py/deploy -p "test_*.py"
```
