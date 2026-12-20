# Copy-ready handoff

## Track what the user has actually sent

- Treat a draft you showed as unsent until the user says they sent it or a sent record proves it. Showing a draft, approving its wording and sending it are three different states.

- Carry every unsent point forward when the conversation adds a new point or correction. Merge the pending points into the next draft instead of presenting only the newest fragment.

- Present a delta, an added line or a replacement sentence only when the earlier text is confirmed sent. When the sent state is unknown, give the complete merged text and say it replaces the unsent drafts.

- Drop a pending point only when the user drops it or a later correction supersedes it. Name any point you deliberately left out so the merge does not silently lose content.

## Give one complete copyable block

- Put a message the user will paste into one code block that stands alone. Keep your explanation, options and caveats outside the block so nothing extra gets copied.

- Include the greeting, context and closing the recipient needs inside that one block. Never require the user to assemble the message from several earlier replies.

- Give a link, meeting URL, address, code or identifier the user will copy or forward as plain text in a code block. A link card or rich preview can accompany it, but never replaces the copyable text.

- Check the block once before presenting it. Confirm it contains the final wording, the exact URL or identifier, and no placeholder, internal note or instruction to the user.

## Deliver the final form, verified from the recipient side

- Match the exact final form the user asked for. A PDF manual is delivered as a PDF, a requested link as a link, and a file meant to open on a named device as something that device opens by default. An editable source, a Markdown draft or a lone HTML copy is an intermediate, so label it as one and never present it as the finished deliverable. Verify any access route on the device the user named before reporting it, and keep any secret itself out of chat and records.

- Open or render the delivered artifact the way the recipient will before calling it ready. Confirm it stands alone, its images are embedded or bundled, relative references resolve, and its links work, instead of checking only that the file exists where it was built.

- Fix a known gap such as missing images before presenting the deliverable as ready. A warning attached to an incomplete file does not make it complete, so hand over a partial version only when the user needs it now, named as partial with the missing part and the fix already under way.

- Name each version by its real referent, such as the current production site or the revised test site with its URL. Do not invent a version label the user has to ask about, and define any label you do use once, beside the thing it names.

## Finding related tools

- Use your environment's connector and skill search, when it provides them, to find related tools.

- If nothing here fits, look on the web for a maintained API or MCP server for the service, or build a small custom connector.

## Alternatives for better results

- Ask whether an earlier draft was sent when the answer changes the wording and the record does not settle it. Ask once, and give the complete merged draft while waiting when the user needs text now.

- Offer a shorter variant after the complete version when length matters. Label which one is the complete sendable text so the variants do not become fragments to assemble.
