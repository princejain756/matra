# Security Policy

Report vulnerabilities privately to the repository owner before public disclosure. Include a minimal reproduction that contains no confidential document data.

PDFs are untrusted input. Production processing must use a sandbox with memory, CPU time, page count, stream size and recursion caps, and no network access. Encrypted PDFs without an explicit supported password workflow, malformed PDFs, and digitally signed PDFs must fail closed or receive diagnosis only. Never overwrite originals or publish output before verification.
