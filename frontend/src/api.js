import { useEffect, useState } from 'react'
import { english, language, locale } from './locale'

let contentRequest

function getPublishedContent() {
  if (!contentRequest) {
    contentRequest = fetch(new URL(english ? 'content-en.json' : 'content.json', document.baseURI))
      .then(response => {
        if (!response.ok) throw new Error('Could not load published content')
        return response.json()
      })
      .catch(error => {
        contentRequest = undefined
        throw error
      })
  }
  return contentRequest
}

async function loadPublished(url) {
  const { profile, categories, posts } = await getPublishedContent()
  const { pathname, searchParams } = new URL(url, document.baseURI)
  if (pathname === '/api/profile/') return { data: profile, error: null }
  if (pathname === '/api/categories/') return { data: categories, error: null }

  if (pathname === '/api/posts/') {
    const category = searchParams.get('category') || ''
    const query = searchParams.get('q')?.trim().toLowerCase()
    const limit = Number(searchParams.get('limit')) || posts.length
    const matches = posts.filter(post => (
      (!category || post.category.slug === category) &&
      (!query || [post.title, post.excerpt, post.body].some(text => text.toLowerCase().includes(query)))
    ))
    return { data: { posts: matches.slice(0, limit).map(({ body, ...summary }) => summary) }, error: null }
  }

  const slug = decodeURIComponent(pathname.split('/')[3] || '')
  const post = posts.find(entry => entry.slug === slug)
  return post ? { data: post, error: null } : { data: null, error: 404 }
}

async function loadApi(url, signal) {
  if (import.meta.env.MODE === 'pages') return loadPublished(url)

  const endpoint = new URL(url, document.baseURI)
  endpoint.searchParams.set('lang', language)
  const response = await fetch(endpoint, { signal })
  if (!response.ok) return { data: null, error: response.status }
  return { data: await response.json(), error: null }
}

export function useApi(url) {
  const [result, setResult] = useState({ url: '', data: null, error: null })

  useEffect(() => {
    if (!url) return

    const controller = new AbortController()
    async function load() {
      try {
        const payload = await loadApi(url, controller.signal)
        if (!controller.signal.aborted) setResult({ url, ...payload })
      } catch {
        if (!controller.signal.aborted) setResult({ url, data: null, error: 0 })
      }
    }

    load()
    return () => controller.abort()
  }, [url])

  if (result.url !== url) return { data: null, error: null, loading: Boolean(url) }
  return { ...result, loading: false }
}

const numberFormatter = new Intl.NumberFormat(locale)
const dateFormatter = new Intl.DateTimeFormat(locale, {
  dateStyle: 'long',
  timeZone: 'Asia/Tehran',
})

export const formatNumber = number => numberFormatter.format(number)
export const formatDate = timestamp => dateFormatter.format(new Date(timestamp))
