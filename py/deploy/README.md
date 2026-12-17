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
by move name when unique, showing the specific moves and fields changed. Features retain their
class and branch context; items and statuses retain their categories. Changes
to class and branch metadata are included as separate entries. Object key order
and named record order do not create differences. Other lists retain their
order. Missing values are distinguished from `null` and empty strings. The
generator fails on missing sources, invalid JSON or ambiguous record identities.
Output is deterministic and does not add timestamps that would cause empty deploys.

Run the generator tests:

```powershell
python -m unittest discover -s py/deploy -p "test_*.py"
```
