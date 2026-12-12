'use strict'
;(() => {
  const url = document.querySelector('link[rel="canonical"]').href
  const title = document.querySelector('meta[property="og:title"]').content
  for (const button of document.querySelectorAll('[data-copy]')) {
    button.hidden = false
    const label = button.textContent
    button.onclick = async () => {
      try {
        await navigator.clipboard.writeText(button.dataset.copy)
        button.textContent = 'Copied!'
        setTimeout(() => { button.textContent = label }, 1800)
      } catch {
        window.prompt('Copy this text', button.dataset.copy)
      }
    }
  }
  const native = document.querySelector('[data-native]')
  if (native && navigator.share) {
    native.hidden = false
    native.onclick = async () => {
      try { await navigator.share({ title, text: title, url }) }
      catch (err) { if (err.name !== 'AbortError') window.prompt('Share this link', url) }
    }
  }
  const bookmark = document.querySelector('[data-bookmark]')
  if (bookmark) {
    const key = 'awesome-proofs-saved'
    const repo = bookmark.dataset.bookmark
    const current = () => new Set(JSON.parse(localStorage.getItem(key) || '[]'))
    function refresh() {
      const saved = current().has(repo)
      bookmark.textContent = saved ? 'Remove bookmark' : 'Save project'
      bookmark.setAttribute('aria-pressed', saved)
      bookmark.hidden = false
    }
    try {
      refresh()
      window.addEventListener('pageshow', refresh)
      window.addEventListener('storage', refresh)
      bookmark.onclick = () => {
        const saved = current()
        if (saved.has(repo)) saved.delete(repo)
        else saved.add(repo)
        try { localStorage.setItem(key, JSON.stringify([...saved])); refresh() }
        catch { bookmark.textContent = 'Storage unavailable' }
      }
    } catch { bookmark.hidden = true }
  }
})()

// Public GoatCounter subdomain. Never embed an API token here.
;(() => {
  const code = 'ukituki'
  if (!/^[a-z0-9-]+$/.test(code) || location.hostname !== 'ukituki.github.io' ||
      navigator.doNotTrack === '1' || navigator.globalPrivacyControl) return
  const path = new URL(document.querySelector('link[rel="canonical"]').href).pathname
  const ref = document.referrer ? new URL(document.referrer).origin : ''
  const count = (name, event = false) => {
    const params = new URLSearchParams({p: name, t: document.title, rnd: String(Math.random())})
    if (event) params.set('e','true')
    if (ref && ref !== location.origin) params.set('r',ref)
    const beacon = new Image()
    beacon.referrerPolicy = 'no-referrer'
    beacon.src = 'https://' + code + '.goatcounter.com/count?' + params
  }
  count(path)
  document.addEventListener('click', event => {
    if (event.target.closest('a[href^="https://wa.me/"]')) count('whatsapp'+path,true)
    const copy = event.target.closest('[data-copy]')
    if (copy) count((copy.closest('details') ? 'badge-copy' : 'link-copy')+path,true)
    if (event.target.closest('[data-native]')) count('native-share'+path,true)
  })
  document.querySelector('#query')?.addEventListener('change', event => {
    if (event.target.value.trim()) count('directory-search',true)
  })
})()
