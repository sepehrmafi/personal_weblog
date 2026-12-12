import { useEffect, useState } from 'react'

export function useApi(url) {
  const [result, setResult] = useState({ url: '', data: null, error: null })

  useEffect(() => {
    if (!url) return

    const controller = new AbortController()
    async function load() {
      try {
        const response = await fetch(url, { signal: controller.signal })
        if (!response.ok) {
          setResult({ url, data: null, error: response.status })
          return
        }
        const data = await response.json()
        setResult({ url, data, error: null })
      } catch (error) {
        if (error.name !== 'AbortError') setResult({ url, data: null, error: 0 })
      }
    }

    load()
    return () => controller.abort()
  }, [url])

  if (result.url !== url) return { data: null, error: null, loading: Boolean(url) }
  return { ...result, loading: false }
}

const numberFormatter = new Intl.NumberFormat('fa-IR')
const dateFormatter = new Intl.DateTimeFormat('fa-IR', {
  dateStyle: 'long',
  timeZone: 'Asia/Tehran',
})

export const formatNumber = number => numberFormatter.format(number)
export const formatDate = timestamp => dateFormatter.format(new Date(timestamp))
