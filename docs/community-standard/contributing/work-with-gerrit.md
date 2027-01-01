---
template: subsection.html
---

## Work with Gerrit

Use Gerrit to submit and review changes to AGL projects. For changes to this
GitHub Pages site, follow the [documentation contribution instructions](index.md#improve-the-documentation).

### Prepare your account and repository

1. [Create a Linux Foundation ID and register your SSH key](make-account.md).
2. Select your project in the [AGL Gerrit repository list](https://gerrit.automotivelinux.org/gerrit/admin/repos/)
   and copy its SSH clone URL. Set `LFID` to your Gerrit SSH username.
   The example uses the original AGL documentation repository.

    ```sh
    LFID=your-gerrit-username
    git clone "ssh://$LFID@gerrit.automotivelinux.org:29418/AGL/documentation"
    cd documentation
    ```

3. Configure your Git identity in the clone. Use the same name and email address
   for the commit author and the `Signed-off-by` line.

    ```sh
    git config user.name "Your Full Name"
    git config user.email "your@email.com"
    ```

4. Install [git-review](https://docs.opendev.org/opendev/git-review/latest/)
   and run the setup command in the repository root.

    ```sh
    git review -s
    ```

   The repository's `.gitreview` file identifies the Gerrit host, project, and
   default branch. The `git review -s` command installs the [commit-msg hook](https://gerrit-review.googlesource.com/Documentation/cmd-hook-commit-msg.html).
   When you run `git commit`, the hook automatically adds a `Change-Id` to
   the commit message if one is missing. If setup fails, see
   [Configure the Gerrit remote and hook](#configure-the-gerrit-remote-and-hook).

### Submit a new change

Choose the target branch for your project. The commands below use `master`
as an example. Replace `issue-name` with a descriptive local branch name.

```sh
TARGET_BRANCH=master
git fetch origin
git checkout -b issue-name "origin/$TARGET_BRANCH"
```

Edit the files and run the project's required checks. See
[What makes a good change request?](general-guidelines.md#what-makes-a-good-change-request)
for guidance on splitting changes and choosing tests. Check the diff and test
results, then stage the files. Follow the [commit message format](code-guidelines.md#commit-message-format)
when you sign off the commit and upload it for review.

```sh
git add path/to/changed-file
git commit --signoff
git review "$TARGET_BRANCH"
```

Open the change URL printed by Gerrit. Check the target branch and patch set,
then add reviewers if needed. Gerrit notifies the reviewers you add.

### Review a change

Open the change in your [Gerrit dashboard](https://gerrit.automotivelinux.org/gerrit/dashboard/self).
Check the latest patch set, examine the diff, and read the verification results.
Use **Reply** to post comments and a review score.

- Submitters can upload changes and review others' work with a +1 or −1 vote.
- Maintainers can approve or reject changes with a +2 or −2 vote.

Check the change page for the required labels, permissions, and submit rules.
If a change should no longer be considered, use **Abandon** when your
permissions allow it.

### Update an existing change

If you still have the original local branch, switch to it. To retrieve the
change from Gerrit, use its numeric change number, such as `25678`.

```sh
git review -d 25678
```

Apply the feedback, rerun the checks, and amend the commit. Use the same target
branch as the original review.

```sh
TARGET_BRANCH=master
git add path/to/changed-file
git commit --amend --signoff
git review "$TARGET_BRANCH"
```

Keep the original `Change-Id` in the commit message. Gerrit matches it with
the project and target branch to create a new patch set on the existing review.
Check the [patch set history](https://gerrit-review.googlesource.com/Documentation/intro-user.html#upload-a-new-patch-set)
and reply to outstanding comments. If you used `git review -d`, return to
your previous branch with `git checkout -`.

### Gerrit tips

#### Write a concise commit message

Mention any related documentation changes. Before uploading, compare your
message with the [commit message format](code-guidelines.md#commit-message-format)
to check the length limits and required footers.

Check that the diff and commit message contain only information you intend
to publish.

#### Track reviews and project activity

Check your Gerrit email preferences and dashboard. To follow a project, watch
it in Gerrit and select **New Changes**, **New Patch Sets**, **All Comments**,
and **Submitted Changes**. The [AGL development mailing list](https://lists.automotivelinux.org/g/agl-dev-community)
also carries project discussions.

#### Configure the Gerrit remote and hook

If `.gitreview` is missing, confirm the host, project, and target branch with
the maintainer. For the original AGL documentation repository, add the remote
and run setup again.

```sh
git remote add gerrit "ssh://$LFID@gerrit.automotivelinux.org:29418/AGL/documentation"
git review -s
```

If the remote already exists, check `git remote -v` and use
`git remote set-url gerrit` with the correct SSH URL. To install the hook
manually from the repository root, run these commands.

```sh
curl --fail --location --output .git/hooks/commit-msg \
    https://gerrit.automotivelinux.org/gerrit/tools/hooks/commit-msg
chmod u+x .git/hooks/commit-msg
```

#### Download a specific patch set

Use **Download** on the change page to copy a checkout command or download a
diff. With Git alone, fetch the patch set by its change number and revision.
For patch set 4 of change 2464, the directory `64` comes from the last two
digits of the change number.

```sh
git fetch gerrit refs/changes/64/2464/4
git checkout FETCH_HEAD
```

#### Group related changes by topic

A topic groups related changes in Gerrit. Keep each change in a separate
commit and use a common topic name when uploading the series.

```sh
git push gerrit "HEAD:refs/for/$TARGET_BRANCH" -o topic=TopicName
```

Search for `status:open branch:master topic:TopicName` in Gerrit. Replace
`master` with your target branch. To list open topics over SSH, run:

```sh
ssh -p 29418 "$LFID@gerrit.automotivelinux.org" \
    gerrit query status:open "branch:$TARGET_BRANCH" | grep 'topic:' | sort -u
```

#### Use a sandbox branch

If your project permits sandbox branches, create one under your username.
A direct push to `refs/heads/` updates the branch without opening a review.

```sh
SANDBOX="sandbox/$LFID/feature-name"
git checkout -b "$SANDBOX"
git push --set-upstream gerrit "HEAD:refs/heads/$SANDBOX"
```

To request review of subsequent commits on that branch, use
`git push gerrit "HEAD:refs/for/$SANDBOX"`.

#### Rebase a series of changes

From your local topic branch, update the base and inspect your commits.

```sh
git fetch origin
git rebase "origin/$TARGET_BRANCH"
git log --oneline "origin/$TARGET_BRANCH..HEAD"
```

To revise several commits, use `git rebase -i "origin/$TARGET_BRANCH"`.
Use `edit` to modify a commit, `reword` to change its message, or `squash`
to combine related commits. Move lines to reorder commits.

Rebasing changes Git commit hashes. Preserve each existing review's
`Change-Id`, rerun the tests, and upload the series with the same topic.
Gerrit retains the earlier patch sets for each change.

#### Make Git logs easier to read

For a compact view of the history, use `git log --oneline`. To keep that
format for this repository, set the following Git options.

```sh
git config log.abbrevCommit true
git config core.abbrev 8
git config format.pretty oneline
```

#### Further reading

- [Gerrit user guide](https://gerrit-review.googlesource.com/Documentation/intro-user.html)
- [Gerrit walkthrough for GitHub users](https://gerrit-review.googlesource.com/Documentation/intro-gerrit-walkthrough-github.html)
- [How to write a Git commit message](https://cbea.ms/git-commit/)
