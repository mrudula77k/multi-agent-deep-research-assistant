# Track B report 1

Question: Compare the leading real-time conversational video / AI avatar platforms: pricing, latency, API features, funding and main customers.

Run time: 207295 ms

### Executive summary

Leading real-time conversational AI avatar platforms in 2026 fall into two primary architectural categories: **face-only rendering pipelines** (where developers feed external live audio from their own voice/LLM agents to receive synchronized video back) and **fully managed agent pipelines** (covering speech recognition, LLM reasoning, voice synthesis, and video generation in a single service) [S1, S2, S5]. 

Pricing varies significantly depending on architecture and usage volume: standalone speech-to-video rendering starts between $0.005 and $0.02 per minute (Talking Avatar) or ~€0.10 per minute (€200 for 2,000 minutes on Beyond Presence), while managed all-in agents cost between $0.24 and $0.37 per minute (Tavus CVI) or €349 for 2,000 minutes (Beyond Presence) [S1, S5]. HeyGen LiveAvatar rates range from $0.079 to $0.19 per minute, scaling down to $0.01 per minute at volume, while Simli provides steady-volume pricing around $0.01 per minute on monthly commitments [S1, S2]. 

Latency measurements differ substantially depending on the technical boundary evaluated: Beyond Presence claims an avatar render latency of ~100 ms at 1080p and a managed full conversation reply time of 1.0–1.2 s, whereas an independent shared-LiveKit benchmark in live calls recorded end-to-end reply latencies of 2.12 s to 2.70 s [S3, S5]. 

The provided source materials do **not** disclose venture capital funding histories, total capital raised, current valuations, or specific named enterprise client logos [S1, S2, S4].

---

### Findings by sub-question

#### 1. Pricing
Platforms structure pricing either as unbundled speech-to-video generation or bundled full-stack conversation agents:
- **Tavus CVI:** Priced between $0.24 and $0.37 per minute for managed agents that process user facial expressions [S1].
- **HeyGen LiveAvatar:** Standard rates range between $0.079 and $0.19 per minute, falling to $0.01 per minute at volume [S1, S2]. At a benchmark of 2,000 minutes per month, it is priced at $374.50 [S5]. Paid tiers carry no concurrency caps [S2].
- **Talking Avatar:** Operates on a pay-as-you-go model at $0.02 per minute billed per second with no subscription or concurrency caps, dropping to $0.005 per minute on high-volume contracts [S1, S6]. A full no-code agent tier (including AI and voice) costs $0.06 per minute [S1, S6].
- **Simli:** Positioned for steady volume at approximately $0.01 per minute on monthly plans [S1, S6].
- **Beyond Presence:** Priced at €200 for 2,000 minutes (~€0.10/min) for its Speech-to-Video API, and €349 for 2,000 minutes (~€0.175/min) for its Managed Agents tier [S5].
- **Selvia AI:** Uses a single consolidated price covering the 3D avatar, voice, and LLM together, though exact per-minute rates are not stated in the provided text [S4].
- **Anam:** Listed as a leading vendor, though specific per-minute list rates are omitted in the supplied text [S1, S2].

#### 2. Latency
Reported latencies depend heavily on whether vendors measure raw visual frame rendering or full round-trip conversational turns:
- **Frame Render Latency Claims:** Beyond Presence claims an avatar rendering speed of approximately 100 ms at 1080p resolution using its Genesis 2.0 model [S5].
- **Turnaround Reply Claims:** Beyond Presence claims its all-in Managed Agents pipeline replies in approximately 1.0–1.2 s [S5].
- **In-Call Benchmark Measurements:** A shared-LiveKit benchmark measuring interactive avatar response time inside live video calls recorded latencies between 2.12 s and 2.70 s per reply [S3].
- Sources note that latency figures across vendors lack standardization, alternatively representing avatar render speed, time to first frame, or full conversational reply turnaround [S5].

#### 3. API Features and Technical Architecture
- **Delivery Architectures:**
  1. *Bring Your Own Stack (Speech-to-Video):* Developers stream audio into the API and receive a real-time lip-synced video stream back (e.g., Beyond Presence Speech-to-Video, Talking Avatar, Anam) [S1, S2, S5].
  2. *Managed Agent Pipeline:* The vendor orchestrates speech recognition (STT), LLM cognitive reasoning, voice generation (TTS), and visual video generation (e.g., Beyond Presence Managed Agents, Tavus CVI, Selvia AI) [S1, S4, S5].
- **Perception and Realism:** Tavus incorporates Raven-1 (which reads user facial expressions and shared screens) and Phoenix-4 (for emotional expression control) [S2]. HeyGen LiveAvatar offers both `FULL` and `LITE` modes on one unified API [S2]. Beyond Presence features its Genesis 2.0 face model [S5].
- **Ecosystem Integrations:** Anam integrates with LiveKit, Pipecat, ElevenLabs Agents, and Agora [S2]. HeyGen LiveAvatar integrates with ElevenLabs Agents [S1, S6].
- **Deployment Channels:** Avatars can be deployed to live video calls, website embeds, mobile applications, and physical kiosks [S3, S4].
- **Regulatory Deadlines:** Under the European Union AI Act, the Article 50 marking deadline for synthetic avatar interactions is December 2, 2026 [S3].

#### 4. Funding
- **Missing Information:** None of the provided sources contain data regarding venture capital funding, total capital raised, valuation, or specific funding rounds for Tavus, HeyGen, Anam, Simli, Beyond Presence, Talking Avatar, Selvia AI, or Synthesia.

#### 5. Main Customers and Target Use Cases
- **Named Enterprise Clients:** The supplied sources do not disclose verified enterprise customer account names or commercial reference logos.
- **Target Segments and Use Cases:**
  - *Tavus:* Specialized for coaching, interview, and telehealth intake agents requiring visual expression analysis [S2].
  - *HeyGen LiveAvatar:* Web and in-app conversational agents, particularly for teams requiring resilience against high traffic spikes [S1, S2].
  - *Anam:* Developers and engineering teams operating existing voice stacks across LiveKit, Pipecat, or Agora [S1, S2].
  - *Selvia AI, Synthesia, and Broader Industry:* AI receptionists on physical kiosks, customer support desk agents, language tutors, sales assistants, and automated telemedicine intake greeters [S3, S4].

---

### Confidence for each key finding

| Key Finding | Confidence Level | Reason |
| :--- | :--- | :--- |
| **Pricing structures & per-minute rates** | **High** | Exact per-minute and monthly rates are explicitly documented across multiple independent vendor analyses [S1, S2, S5, S6]. |
| **API architectural models (BYO Voice vs. Managed)** | **High** | Explicitly defined and categorized by all primary sources [S1, S2, S4, S5]. |
| **Turnaround and render latency** | **Medium** | Sources clearly separate vendor claims (~100 ms render, 1.0–1.2 s managed) from independent LiveKit benchmarks (2.12–2.70 s), though exact test environments are not detailed [S3, S5]. |
| **Vendor funding and valuations** | **Low (Unavailable)** | The provided sources contain no financial, investment, or balance-sheet data. |
| **Named enterprise customers** | **Low (Unavailable)** | Sources enumerate target verticals and deployment roles, but omit named commercial logos. |

---

### Conflicting sources

- **HeyGen LiveAvatar Pricing Tiers:** Source [S1] notes HeyGen LiveAvatar rates at "$0.079 to $0.19" [S1], whereas Source [S2] (published by HeyGen) asserts that rates fall to "$0.01 a minute at volume" [S2]. Beyond Presence [S5] records a 2,000-minute monthly spend on HeyGen LiveAvatar at $374.50 (an effective rate of ~$0.187/min) [S5]. This confirms that $0.01 per minute represents an extreme high-volume tier rather than the entry-level rate.
- **Latency Benchmarks vs. Vendor Turnaround Claims:** Beyond Presence asserts an end-to-end Managed Agent reply turnaround time of 1.0–1.2 s [S5], whereas independent LiveKit benchmarks for avatars inside live calls report total reply turnarounds of 2.12 s to 2.70 s [S3].

---

### Open questions

1. What are the specific venture capital funding totals, valuations, and current investors for Tavus, HeyGen, Anam, Simli, Beyond Presence, and Selvia AI?
2. Which specific enterprise brands and production applications have commercially deployed these platforms?
3. What hardware setups, LLMs, and network parameters accounted for the variance between the 2.12–2.70 s LiveKit benchmark and the 1.0–1.2 s vendor turn-around claim?
4. What are the baseline public list rates for Anam and Synthesia Interactive Avatar API?

---

### Full source list

- **[S1]** *12 Best Real-Time AI Avatar APIs (2026): Price & Latency*, Talking Avatar Blog, `https://talking-avatar.dev/blog/best-real-time-ai-avatar-apis`
- **[S2]** *Best Real-Time AI Avatar Platforms (2026): 7 Scored, Priced | HeyGen*, HeyGen, `https://www.heygen.com/blog/best-real-time-ai-avatar-platforms`
- **[S3]** *Real-Time AI Avatar APIs for Video Calls: Latency 2026*, Fora Soft, `https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/real-time-avatar-lipsync-in-call`
- **[S4]** *The 8 Best Real-Time AI Avatar Platforms in 2026, Compared on Price*, Medium / Selvia AI, `https://medium.com/@howtoexam/the-8-best-real-time-ai-avatar-platforms-in-2026-compared-on-price-928626fdd04b`
- **[S5]** *Best Real-Time AI Avatar APIs in 2026: Interactive Avatar APIs Compared | Beyond Presence*, Beyond Presence, `https://www.beyondpresence.ai/blog/best-real-time-ai-avatar-apis-2026`
- **[S6]** *12 Best Real-Time AI Avatar APIs (2026): Price & Latency*, Talking Avatar Blog, `https://talking-avatar.dev/blog/best-real-time-ai-avatar-apis`
