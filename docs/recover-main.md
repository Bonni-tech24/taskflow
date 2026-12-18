# TC 1.3 - Recovering main

Recovery used git revert, which actually added a new commit undoing the bad
commit and kept the history intact.

Why not git reset --hard and a force push on a shared branch:

1. git reset --hard,actually moves the branch back and discards commits, which
   rewrites shared history that teammates have already pulled, so their
   copies no longer match main and they get conflicts and lost the work.

2. Publishing that rewrite needs a force push, which overwrites what is
   on the remote and can silently erase other people's commits, which is
   why our ruleset blocks force pushes.

3. git revert avoids both problems because it only adds a commit, so
   everyone can pull normally and there is a clear record of what broke
   and when it was fixed.
