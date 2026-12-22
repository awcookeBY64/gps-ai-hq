# Safety rules: no secrets, ever

1. **Never commit secrets or private data:** API keys, passwords, tokens, Supabase, Netlify or Mailchimp keys, client data, learner data or personal details. Keys live in the tool that uses them.
2. **Every change is scanned** for key-shaped text before it is committed; `.gitignore` refuses common secret files.
3. **The repository stays private.** Nobody outside GPS-AI is invited. Clients receive release zips only.
4. **Outside skills are checked first** with the `open-source-safety-check` skill before they join.
5. **If a secret slips in,** treat it as public: change it at the source first, then remove it from the repository and its history.
