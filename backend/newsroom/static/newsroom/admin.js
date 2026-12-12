const dateOptions = {
  date: { dateStyle: 'medium' },
  full: { dateStyle: 'full' },
  time: { dateStyle: 'medium', timeStyle: 'short' },
}

for (const [type, options] of Object.entries(dateOptions)) {
  const selector = type === 'date' ? '[data-persian-date=""]' : `[data-persian-date="${type}"]`
  const formatter = new Intl.DateTimeFormat('fa-IR', { ...options, timeZone: 'Asia/Tehran' })
  for (const element of document.querySelectorAll(selector)) {
    const value = new Date(element.dateTime)
    if (!Number.isNaN(value.getTime())) element.textContent = formatter.format(value)
  }
}

const numberFormatter = new Intl.NumberFormat('fa-IR')
for (const element of document.querySelectorAll('[data-persian-number]')) {
  element.textContent = numberFormatter.format(Number(element.textContent))
}

const editor = document.getElementById('id_body')
const toolTemplate = document.getElementById('markdown-tools')

if (editor && toolTemplate) {
  const toolbar = toolTemplate.content.firstElementChild.cloneNode(true)
  editor.before(toolbar)
  editor.dir = 'auto'
  toolbar.addEventListener('click', event => {
    const button = event.target.closest('button')
    if (!button) return
    const { before, after = '', sample } = button.dataset
    const start = editor.selectionStart
    const end = editor.selectionEnd
    const selection = editor.value.slice(start, end) || sample
    editor.setRangeText(`${before}${selection}${after}`, start, end, 'end')
    editor.focus()
    editor.setSelectionRange(start + before.length, start + before.length + selection.length)
  })
}
