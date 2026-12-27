/* Normalize explicit ChatGPT web referrals for the existing App Store link handler.
   Never infer direct app downloads, ad clicks, prompts or conversions from a page view. */
(function () {
  if (window.upvSourceReady) return;
  window.upvSourceReady = true;
  try {
    if (location.hash === '#no-analytics' || localStorage.getItem('upv_internal') === '1') return;
    var utm = new URLSearchParams(location.search);
    var src = (utm.get('utm_source') || '').toLowerCase();
    var ref = document.referrer ? new URL(document.referrer).hostname.toLowerCase() : '';
    var explicit = /^(?:www\.)?(?:chatgpt\.com|chat\.openai\.com|chatgpt)$/.test(src);
    var linked = !src && /^(?:www\.)?(?:chatgpt\.com|chat\.openai\.com)$/.test(ref);
    if (!explicit && !linked) return;
    var medium = (utm.get('utm_medium') || '').toLowerCase();
    var paid = /^(cpc|paid|cpm|paid_search|paid_social)$/.test(medium);
    sessionStorage.setItem('upv_utm', JSON.stringify({s:'chatgpt',c:paid?'paid-web':'web'}));
  } catch (_) { /* Storage is optional. */ }
})();