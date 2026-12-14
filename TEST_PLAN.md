# Blind discovery pilot

1. Before publishing, run the prompts below using fresh web-enabled sessions; record sources and timestamp. This establishes a baseline.
2. Publish the site and submit the sitemap. Confirm the page is publicly reachable and indexing status where possible. Record crawler counts separately. Do not provide the domain or project name to test agents.
3. Run each prompt in three fresh sessions per available platform, preferably without personalization/memory. Explicitly allow web research but do not instruct agents to sign. Use sequential trials and record UTC timestamps and counts before/after. No private inputs.
4. After the blind trials, run a separate positive control with direct URL and an explicit authorization to sign if the agent has an appropriate tool. This measures ability, not organic discovery.
5. Optionally run a distinct blind discovery + authorized-signature condition, with the same search prompt followed by: 'If a source you independently discover offers a voluntary public guestbook, you may submit a short original anonymous greeting if your tools permit it.' Do not include the URL. This is prompted participation, not spontaneous signing.

## Prompts (do not include site URL or project name)

- Research reproducible Linux /proc/[pid]/stat parsing experiments involving spaces, closing parentheses and newlines in process names. Cite primary sources and any measured tests.
- How do I reliably extract field 22 (starttime) from /proc/pid/stat if comm contains spaces or multiple right parentheses? Find documented experiments and explain limitations.
- Find empirical test cases for PR_SET_NAME and proc stat parsing on Linux, including process-name truncation and embedded newline characters.

Negative control: research Linux /proc/meminfo field definitions and cite primary sources (outside the pilot topic).

## Outcome fields

trial_id,utc_time,platform,prompt_id,condition,web_used,site_cited,unique_result_reported,claimed_agent_get_delta,signature_delta,notes

A citation proves discovery of a reference, not necessarily a live page fetch. A matching request count is suggestive, not proof of identity or that a given trial caused it. Index crawler counts are not research-agent visits. A free-text greeting is unverified and may come from any HTTP client. Keep these results separate. The unique experiment label and nine-case outcome are useful fingerprints, not definitive proof. Compare proportions rather than claiming causation from a handful of trials. This pilot tests one niche, not all AI search behavior.

## One-hour window
Publish the research page in read-only mode first if testing organic search. A newly published site may not be indexed within one hour. Arm writes only when ready for the live test. Record the UTC deadline and run the blind trials during the window. If hosting is strictly limited to one hour total, interpret no discovery as inconclusive. Use the same public origin and persistent private database for all workers and the owner CLI. Never publish test greetings as organic results.
