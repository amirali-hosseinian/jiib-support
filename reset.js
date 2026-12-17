'use strict'
const get = id => document.getElementById(id)
const requestForm = get('request')
const changeForm = get('change')
const address = 'https://jiib.site/resetpassword'
const storageKey = 'jiib.reset.verifier'
const langKey = 'jiib.reset.lang'
const fa = document.documentElement.lang === 'fa'
const M = fa ? {
  expired: ['پیوند منقضی شده', 'برای ادامه، پیوند تازه‌ای درخواست کنید.'],
  tooMany: 'درخواست‌های زیادی ثبت شده. چند دقیقه صبر کنید و دوباره تلاش کنید.',
  same: 'رمز عبوری متفاوت از رمز فعلی‌تان انتخاب کنید.',
  weak: 'رمز عبور طولانی‌تر و قوی‌تری انتخاب کنید.',
  fail: 'درخواست شما انجام نشد. اتصال اینترنت را بررسی کنید و دوباره تلاش کنید.',
  sent: ['ایمیل خود را بررسی کنید', 'اگر برای این نشانی حسابی وجود داشته باشد، ایمیل بازیابی برایتان ارسال می‌شود. آخرین پیوند را در همین مرورگر و روی همین دستگاه باز کنید. اگر ایمیل نرسید، پوشهٔ هرزنامه را هم ببینید.'],
  mismatch: 'رمزهای عبور یکسان نیستند.',
  done: ['رمز عبور به‌روز شد', 'جیب را باز کنید و با رمز عبور جدید وارد شوید.'],
  official: ['بازیابی رمز عبور', 'درخواست جدید را در سایت رسمی جیب شروع کنید.'],
  checking: ['در حال بررسی پیوند…', 'لطفاً این صفحه را باز نگه دارید.'],
  choose: ['رمز عبور جدید را انتخاب کنید', 'دست‌کم شش نویسه استفاده کنید و رمزی انتخاب کنید که قبلاً استفاده نکرده‌اید.'],
  unavailable: ['پیوند در دسترس نیست', 'جدیدترین پیوند را در همان مرورگری که درخواست دادید باز کنید. اگر پیوند منقضی شده، پیوند تازه‌ای درخواست کنید.']
} : {
  expired: ['Link expired', 'Request a fresh link to continue.'],
  tooMany: 'Too many requests. Wait a few minutes and try again.',
  same: 'Choose a password different from your current one.',
  weak: 'Choose a longer, stronger password.',
  fail: 'Couldn’t complete your request. Check your connection and try again.',
  sent: ['Check your email', 'If an account exists for that address, you’ll receive a reset email. Open the latest link in this browser on this device. Check your spam folder if it doesn’t arrive.'],
  mismatch: 'Passwords don’t match.',
  done: ['Password updated', 'Open JIIB and sign in with your new password.'],
  official: ['Reset your password', 'Start a new request on the official JIIB site.'],
  checking: ['Checking your link…', 'Please keep this page open.'],
  choose: ['Choose a new password', 'Use at least six characters and choose a password you haven’t used before.'],
  unavailable: ['Link unavailable', 'Open the newest link in the browser where you requested it. If the link expired, request a new one.']
}
const base64url = bytes => btoa(String.fromCharCode(...new Uint8Array(bytes)))
  .replaceAll('+', '-').replaceAll('/', '_').replace(/=+$/, '')
let token

async function auth(path, body, method = 'POST', bearer) {
  const headers = {apikey: publishableKey, 'Content-Type': 'application/json'}
  if (bearer) headers.Authorization = 'Bearer ' + bearer
  const response = await fetch('https://pvcskreqzrmhriiigllr.supabase.co/auth/v1/' + path,
    {method, headers, body: JSON.stringify(body), cache: 'no-store', redirect: 'error',
     credentials: 'omit', signal: AbortSignal.timeout(20000)})
  const data = await response.json().catch(() => ({}))
  if (!response.ok) throw Object.assign(new Error(), {status: response.status, code: data.error_code})
  return data
}

function notice(title, message, retry = true) {
  requestForm.hidden = changeForm.hidden = true
  get('title').textContent = title
  get('message').textContent = message
  get('again').hidden = !retry
}

function submit(form, handler) {
  form.onsubmit = async event => {
    event.preventDefault()
    const button = form.querySelector('button')
    if (button.disabled) return
    button.disabled = true
    get('error').textContent = ''
    try {
      await handler(form.elements)
    } catch (error) {
      if (error.status === 401 || error.status === 403) {
        token = null
        notice(...M.expired)
      } else {
        get('error').textContent = error.status === 429 ? M.tooMany
          : error.code === 'same_password' ? M.same
          : error.code === 'weak_password' ? M.weak
          : M.fail
      }
    } finally { button.disabled = false }
  }
}

submit(requestForm, async fields => {
  const verifier = base64url(crypto.getRandomValues(new Uint8Array(32)))
  const challenge = base64url(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(verifier)))
  const previous = localStorage.getItem(storageKey)
  localStorage.setItem(storageKey, verifier)
  try {
    await auth('recover?redirect_to=' + encodeURIComponent(address),
      {email: fields.email.value.trim(), code_challenge: challenge, code_challenge_method: 's256'})
  } catch (error) {
    if (localStorage.getItem(storageKey) === verifier) {
      if (previous) localStorage.setItem(storageKey, previous)
      else localStorage.removeItem(storageKey)
    }
    throw error
  }
  if (fa) localStorage.setItem(langKey, 'fa')
  else localStorage.removeItem(langKey)
  notice(...M.sent)
})

submit(changeForm, async fields => {
  if (!token) return
  if (fields.password.value !== fields.confirm.value) {
    get('error').textContent = M.mismatch
    return
  }
  await auth('user', {password: fields.password.value}, 'PUT', token)
  changeForm.reset()
  const session = token
  token = null
  notice(...M.done, false)
  await auth('logout?scope=local', {}, 'POST', session).catch(() => {})
})

async function start() {
  // A reset requested on the Persian page returns to the Persian page (same query, same logic).
  if (!fa && localStorage.getItem(langKey) === 'fa' && (location.search || location.hash)) {
    location.replace('/fa/resetpassword' + location.search + location.hash)
    return
  }
  const url = new URL(location.href)
  const codes = url.searchParams.getAll('code')
  history.replaceState(null, '', url.pathname)
  if (url.origin !== new URL(address).origin) {
    notice(...M.official)
    get('again').href = address
    return
  }
  if (!codes.length && !url.searchParams.has('error') && !url.hash) {
    requestForm.hidden = false
    return
  }
  try {
    const verifier = localStorage.getItem(storageKey)
    if (!verifier || codes.length !== 1 || !codes[0] || url.searchParams.has('error')) throw new Error()
    notice(...M.checking, false)
    const result = await auth('token?grant_type=pkce', {auth_code: codes[0], code_verifier: verifier})
    if (!result.access_token) throw new Error()
    token = result.access_token
    localStorage.removeItem(storageKey)
    localStorage.removeItem(langKey)
    notice(...M.choose, false)
    changeForm.hidden = false
  } catch {
    notice(...M.unavailable)
  }
}
start()
