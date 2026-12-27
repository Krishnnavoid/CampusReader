## Tools, time and week one

I was interested to explore how well a computer could respond to queries from an adviser based on just one policy document. When the first computer achieved 10 out of 25 correct responses I requested that I test if a bigger computer (still within the 4 billion parameter restriction for this task) would prove more helpful.

## Tools and computers

I used OpenAI’s Codex to create and programme a computer assistant which formulated questions and correct answers to assess. Comparisons were also made using this computer and results marked. Finally, both a list of suitable policies and information was produced for the University. The computer pulls text from PDFs using PyPDF2 and finds relevant information using SQLite FTS5 with a BM25 algorithm. Models are then executed on my computer using llama.cpp. For each response, the relevant policy section and PDF page are shown to allow advisers to confirm responses. A script also tracks how long computers take to provide responses and periodically checks computer memory usage (using psutil).

As mentioned above, Qwen2.5-1.5B gave 18/25 and Phi-3.5 Mini provided 19/25. Most helpfully, Phi recognised that no exam date was specified in the policy – at a slight ‘price’ as it took on average 13.27 seconds per query – around three times longer than Qwen (4.58 seconds). I would be interested to know if advisers think that this added time is beneficial for their own queries.

## Time

Around 6-7 hours were invested in completing this task. For the 5 different scenarios analysed, the 125 computer responses required just 11.3 minutes of computer use.

## What I would do in week one

Initially I would select one ‘approved’ University policy and request two academic advisers to identify common student queries that they receive. Prior to using the computer, I would ask advisers to indicate which page(s) of the policy provide answers to these queries and also to identify any areas where the policy does not provide answers. I would then compare ‘manually’ and ‘computer-assisted’ approaches to identifying answers and measure how long it takes to obtain confirmable answers. By Friday I would provide the Registrar with a functioning initial version of the service together with a list of issues to resolve prior to student use. As mentioned earlier, both dates and numeric criteria led to errors in this example so I would begin by analysing these areas.
