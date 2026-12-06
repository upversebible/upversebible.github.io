"""Adds the Kit "Daily Bible Verse" signup box (form 10292936, UID 3afa9d5950) before </main> on chosen pages,
and a Kit line to the privacy page. Idempotent. Run from the repo root."""
import glob
MARK = '<!--UPV-EMAIL-SIGNUP-->'
BOX = (MARK + '<section class="sec" id="daily-verse-email" style="padding-top:8px"><div class="wrap" style="max-width:640px;text-align:center">'
       '<h2 style="margin:0 0 6px">Get a King James Bible verse in your inbox every day</h2>'
       '<p class="muted" style="margin:0 0 14px">Free. One short email a day. Unsubscribe anytime.</p>'
       '<script async data-uid="3afa9d5950" src="https://upverse.kit.com/3afa9d5950/index.js"></script>'
       '<noscript><p><a href="https://upverse.kit.com/3afa9d5950">Sign up for the daily verse</a></p></noscript>'
       '<p class="small muted" style="margin:10px 0 0">You\'ll get one email to confirm your address. Sign-ups are handled by Kit; see our <a href="/privacy/#email">privacy policy</a>.</p>'
       '</div></section><!--/UPV-EMAIL-SIGNUP-->\n')
pages = ['index.html', 'verse-of-the-day/index.html', 'the-bible-live/index.html'] + sorted(glob.glob('verses/*/index.html'))
n = 0
for p in pages:
    s = open(p).read()
    if MARK in s or s.count('</main>') != 1: continue
    s = s.replace('</main>', BOX + '</main>', 1); open(p, 'w').write(s); n += 1
pv = open('privacy/index.html').read()
if 'id="email"' not in pv:
    add = ('<h2 id="email" style="font-size:18px;margin:18px 0 4px">Daily verse email</h2>'
           '<p>If you sign up for the daily verse email, your email address is stored by <strong>Kit</strong> (kit.com), the service that sends it. '
           'We use it only to send the daily verse; you confirm your address first and can unsubscribe from any email. '
           'Kit processes it under its own <a href="https://kit.com/privacy">privacy policy</a>. We never sell your email address.</p>\n')
    pv = pv.replace('<h2 style="font-size:18px;margin:18px 0 4px">Changes</h2>', add + '<h2 style="font-size:18px;margin:18px 0 4px">Changes</h2>', 1)
    open('privacy/index.html', 'w').write(pv)
print(n, 'pages updated')
