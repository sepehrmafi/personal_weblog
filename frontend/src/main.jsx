import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import '@fontsource-variable/vazirmatn'
import '@fontsource-variable/jetbrains-mono'
import App from './App'
import { english, language, siteBase } from './locale'
import './styles.css'

const basename = english ? `${siteBase}en` : siteBase

document.documentElement.lang = language
document.documentElement.dir = english ? 'ltr' : 'rtl'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter basename={basename}>
      <App />
    </BrowserRouter>
  </StrictMode>,
)
