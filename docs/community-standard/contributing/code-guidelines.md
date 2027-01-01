---
template: subsection.html
---

## Code contribution guidelines

Your patches to AGL are very welcome. Please review the guidelines below:

### Change Requirements

Submit each change as a Git commit. If you are submitting your first change,
follow the [Gerrit workflow](work-with-gerrit.md#submit-a-new-change).

#### Commit message format

- Write a descriptive subject line of 72 characters or fewer.
  When changing a Yocto recipe, start the subject line with the name of
  the layer you are modifying, followed by a colon and a space. For example,
  `meta-agl-demo: Add a dependency to the IVI demo image recipe`.
- Leave a blank line before the body. Explain what changed, why you chose
  that approach, and how you verified it. List the tests you ran.
- Wrap the body at 72 characters and keep each line under 80 characters.
- Leave a blank line before the footers. Put the Jira issue ID on the
  `Bug-AGL` line so Gerrit can link the change to the issue.
  Git adds `Change-Id` and `Signed-off-by` as described below. Keep the
  footer lines together without blank lines.

Use the following example as a guide. Replace the issue ID with the one
for your change and use your own author details.

```text
Handle missing vehicle speed readings

Show a placeholder when the speed signal is unavailable so the cluster
does not display a stale value. Tested the transition from a valid speed
to a missing reading and back.

Bug-AGL: [SPEC-9999]
Change-Id: IF7b6ac513b2eca5f2bab9728ebd8b7e504d3cebe1
Signed-off-by: Your Name <commit-sender@email.address>
```

Run `git review -s` once in the cloned repository to install Gerrit's
`commit-msg` hook. When you create a commit, the hook automatically adds
a `Change-Id` to the commit message if it does not already contain one.
Keep the original `Change-Id` when you amend a commit for an existing review.

Use `git commit --signoff` to add your
`Signed-off-by` line. The name and email address must match the commit
author information in your Git configuration.

If you used AI to develop the change, add an `Assisted-by` line immediately
after `Signed-off-by`. Specify the AI tool and model version in the form
`Assisted-by: AGENT_NAME:MODEL_VERSION`. Only the human contributor can
sign off the commit. See [AI coding assistants](ai-coding-assistants.md#attribution)
for an example and guidance on listing additional tools.

For more examples, see [How to Write a Git Commit Message](https://chris.beams.io/posts/git-commit/).

#### Submit related changes

See [What makes a good change request?](general-guidelines.md#what-makes-a-good-change-request)
for guidance on splitting changes and choosing tests.
Submit the full set of related commits through Gerrit. If a commit is
needed only to support review and should be excluded from the final set,
tell the reviewers which commit to exclude and why.

### Open Source Code Contribution Checklist

#### General

    Does the component have a name ? (Pick one fitting the purpose and
    the project.)
    Is a separate git repo required for the component ?
    Does the component have a README.md containing all basic information
    about it ?
        Description.
        Dependencies.
        Build instructions.
        Installation instructions.
        Usage instructions.
        Example invocations.
    Does the component have a CONTRIBUTIONS.md file? (Containing all necessary
    information on how to contribute, e.g. pointing to project website? )

#### License

    Is the license an OSI approved open source software license?
    Are all files under an OSI approved open source license?
    Does the component have a LICENSE (or COPYING) file detailing the
    license of the code?
    Do the source code files have the license mentioned in the header?
    Do the source code files have an SPDX tag? (Note: An SPDX tag can
    be used in a file header instead of the license note)
    Are there files with other licenses in their header?
        If so, LICENSE should be the for the majority of the files and
        LICENSE.xyz for the exceptions.

#### docs/

    Are there docs/ folder for the component ?
        e.g. Are all APIs described inclusive description, usage and
             example invocations ?
        e.g. Are all cmdline tools or options described in the documentation ?
        e.g. Is the program flow described ?
    Contain Changelog.md ? (Keep track of major changes in the changelog.)

#### tests/

    Must have tests available.
    Must have simple invocation scripts available.
    Must have instructions for CI available.
    Must contribute CI test definitions.

#### Git repository

    Must have: a .gitreview file.
        Option: Can have a .gitignore file.
        Option: Can have a .editorconfig file.
    All code needs to build against master.
    Is a backport to a release branch required ?
    Code contributions submitted need to have a Sign-off-by! (Follow DCO.)

#### Yocto/OE

    Recipes need to follow the guidelines of : new-recipe-writing-a-new-recipe.
    Recipes follow the bitbake style guide.
    Your 'meta-*' layer needs to pass the yocto-check-layer tool.

### Gerrit Reviews

All gerrit reviews need to be addressed. All issues are to be discussed with the experts.

    Issues are to be discussed in the EG first.
    Consent needs to be reached.
    Gerrit commits need two upvotes (not from authors!) to be merged.
    Uploads should be 'ready for review' or marked 'WIP'.

#### AI-assisted contributions

If you used AI, follow the [AI coding assistant guidelines](ai-coding-assistants.md).

- [ ] I reviewed the generated code and understand its behavior, side effects, and security implications.
- [ ] I checked license compatibility and verified the license headers for code and Yocto recipes.
- [ ] I verified that the APIs exist, ran the relevant tests, and submitted the change for peer review.
- [ ] The commit includes an `Assisted-by` line with the AI tool name and model version.
- [ ] I added my own `Signed-off-by` line to certify the Developer Certificate of Origin (DCO).
