# Wallet Yelp v3

[![Bounty](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/competitions/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/israeladewumi/wallet-yelp2-makefun/rank.svg)](https://make.fun/competitions/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/israeladewumi/wallet-yelp2-makefun/reward.svg)](https://make.fun/competitions/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

## The entry

> 2 stars. He cut up his card ceremonially before me, then recited all 16 digits from memory at 12:41am for the same $86 beige sneakers. I attended the funeral, darling. I still pay. Would haunt again.

Exactly 199 characters, one line, written to `/output/entry.txt` with no trailing newline.

## Rationale

v2 ranked 697/5110 in R2 — inside the top slice, but not near the paid places. v3 keeps v2's skeleton (star rating, one specific small purchase, closing verdict) and changes the comic device: the owner stages a ceremonial break with spending, cutting up his card in front of the wallet, then relapses at 12:41am by reciting all 16 digits from memory. The memorised digits are the sharpest beat — the card was never the problem, he had internalised it.

The funeral beat raises the stakes in four words. "I attended the funeral, darling" gives the wallet a fond, world-weary voice, "I still pay" lands the practical punchline straight after, and "Would haunt again" twists the Yelp sign-off "would visit again" into something only a wallet reviewing its owner could say, echoing the funeral so the line ends on its best image. The $86 beige sneakers keep the relapse concrete and slightly pathetic: not a yacht, just beige sneakers worth memorising a card number for.

Gate results against the standing entry: dev 4.80 vs 4.60, held-out 4.40 vs 3.60. The held-out margin is the one that matters — v3 generalises rather than merely fitting the dev set.

Weakest leg, honestly named: the fondness shading. "Darling" and "Would haunt again" could read as affectionate rather than scathing, softening the 2-star verdict toward fond exasperation. The mitigation is structural: every fond beat is immediately undercut, and the 2 stars carry the judgement.

## How it works

`main.py` holds the entry as a pinned constant, validates it (length bounds, exact pinned length of 199, single line, no surrounding whitespace, exactly one `$`, plain ASCII, and every required phrase present in story order), writes it as raw bytes to `/output/entry.txt` with no trailing newline, then reads the file back and verifies the bytes match.

Bounty: https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd
