# Publishing on GitHub

## Metadata
**Suggested repository name:** `DDoS-Intelligence`

**Description:** A multilingual cybersecurity handbook covering DDoS mechanisms, defensive network architecture, detection, mitigation and incident response. EN · DE · TET.

**Topics:** `cybersecurity` `ddos` `network-security` `incident-response` `ddos-protection` `security-research` `fivem` `documentation` `tetum`

## Upload
1. Extract the archive and open the `DDoS-Intelligence` folder. Its README must be at the repository root.
2. Create an empty repository on GitHub under your own account. Review the MIT license notice and adjust the copyright holder if needed.
3. Upload the contents, including hidden files and the entire `.github` directory. Do not upload the archive itself as a substitute for its contents.
4. Open Actions and confirm the validation workflow passes.
5. Consider enabling private vulnerability reporting in repository settings.

Alternatively, in the extracted folder, use Git and replace OWNER and REPOSITORY with your actual values:

```bash
git init -b main
git add .
git commit -m "Initial release of DDoS Intelligence"
git remote add origin https://github.com/OWNER/REPOSITORY.git
git push -u origin main
```

The repository does not publish automatically. The three documentation indexes are navigable directly on GitHub. Application-specific deployment, hosting credentials and private incident records should never be committed.
