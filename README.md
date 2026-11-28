# Obafèmi Joseph ALLAGBE — academic portfolio

This Jekyll site presents research interests, selected optimization projects,
and a CV for an MSc student in Applied Mathematics at the University of Limoges.

- [Public website](https://joseph9464.github.io)
- [GitHub research repositories](https://github.com/Joseph9464)

The site uses the al-folio theme. The Pages deployment is managed by
the repository's existing GitHub Actions workflow. Pull requests build and
validate the site before review.

## Local validation

Use Ruby 3.3, the Bundler version recorded in the lockfile, Node and ImageMagick.

```sh
bundle install
npm ci
JEKYLL_ENV=production bundle exec jekyll build
python3 test/portfolio_smoke.py _site
```

Academic content lives in _pages and _projects. The profile image and CV are
stored under assets/img and assets/pdf. The portfolio card stylesheet and
the three research images are small local additions to the theme.
