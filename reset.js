'use strict'
const get = id => document.getElementById(id)
const requestForm = get('request')
const changeForm = get('change')
const address = 'https://www.jiib.site/resetpassword'
const storageKey = 'jiib.reset.verifier'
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
        notice('Link expired', 'Request a fresh link to continue.')
      } else {
        get('error').textContent = error.status === 429 ? 'Too many requests. Wait a few minutes and try again.'
          : error.code === 'same_password' ? 'Choose a password different from your current one.'
          : error.code === 'weak_password' ? 'Choose a longer, stronger password.'
          : 'Couldn’t complete your request. Check your connection and try again.'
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
  notice('Check your email', 'If an account exists for that address, you’ll receive a reset email. Open the latest link in this browser on this device. Check your spam folder if it doesn’t arrive.')
})

submit(changeForm, async fields => {
  if (!token) return
  if (fields.password.value !== fields.confirm.value) {
    get('error').textContent = 'Passwords don’t match.'
    return
  }
  await auth('user', {password: fields.password.value}, 'PUT', token)
  changeForm.reset()
  const session = token
  token = null
  notice('Password updated', 'Open JIIB and sign in with your new password.', false)
  await auth('logout?scope=local', {}, 'POST', session).catch(() => {})
})

async function start() {
  const url = new URL(location.href)
  const codes = url.searchParams.getAll('code')
  history.replaceState(null, '', url.pathname)
  if (url.origin !== new URL(address).origin) {
    notice('Reset your password', 'Start a new request on the official JIIB site.')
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
    notice('Checking your link…', 'Please keep this page open.', false)
    const result = await auth('token?grant_type=pkce', {auth_code: codes[0], code_verifier: verifier})
    if (!result.access_token) throw new Error()
    token = result.access_token
    localStorage.removeItem(storageKey)
    notice('Choose a new password', 'Use at least six characters and choose a password you haven’t used before.', false)
    changeForm.hidden = false
  } catch {
    notice('Link unavailable', 'Open the newest link in the browser where you requested it. If the link expired, request a new one.')
  }
}
start()
