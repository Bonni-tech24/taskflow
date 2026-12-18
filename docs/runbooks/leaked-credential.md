# Runbook: Leaked Credential

Scenario: a teammate pushed a working cloud key to a public repository
twenty minutes ago.

## Steps, in priority order

1. Revoke or rotate the key
   Why this is first: Because a public repository is scanned by automated bots within
   minutes, so we must assume the key is already copied. Revoking is the
   only action that makes the copied key useless.Then we create a replacement key
   and deploy it to the services that need it.

2. Check the provider's audit logs for misuse
   Why:Because we need to know whether the key was used during the twenty minutes
   that is to know if it was exposed to new servers, new users, data access,or  unusual regions.
   This tells us how serious the incident is.

3. Contain any damage found
   Why:Because we deleted the resources the attacker created,then we removed any accounts or keys
   they added, and then we rotate any other secret the leaked key could read.
   An attacker may have left a way back in

4. Remove the key from the repository and its history
   Why this comes after revoking: this is cleanup. It reduces the chance of someone
   finding the old key later, and it removes the confusion of a secret
   sitting in the code. Use git filter-repo or BFG, then force push, then
   ask everyone to re-clone.

5. Notify the people who need to know
   Why: Because the team leader  must be told so they can decide
   on further action, and the affected owners must know which systems may
   be compromised. So we do it early and without blaming the teammate.

6. Prevent a repeat
   Why: Because it turns on secret scanning and push protection, add a pre-commit hook
   such as gitleaks, keep secrets in a secrets manager or environment
   variables instead of files, and use short-lived, least-privilege
   credentials. Write a short blameless review of what happened.

## Why rewriting history is not the first action

Because rewriting history does not stop the key from working. While the key is
still valid, anyone who has it can use it, and every minute spent on a
careful history rewrite is a minute the attacker has. Rewriting is also
slow and disruptive: it changes commit hashes, needs a force push, and
forces every teammate to re-clone. Revoking takes seconds and removes the
danger immediately, so it comes first.

## Why rewriting history is not sufficient by itself

The key was public for twenty minutes, so it may already be copied by bots,
cloned by other people, stored in forks, or cached in places we do not
control. A rewrite only changes our copy of the repository and cannot
reach those copies. Our own Step 1.6 showed that deleting a file does not
remove a secret from history, and the same is true of every clone someone
already made. The only fix that works against copies we cannot reach is to
make the key itself worthless by revoking it. A rewrite is a useful
cleanup after that, but it never replaces revoking.
