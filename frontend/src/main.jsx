import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import '@fontsource-variable/vazirmatn'
import '@fontsource-variable/jetbrains-mono'
import App from './App'
import './styles.css'

const basename = import.meta.env.MODE === 'pages' ? new URL(document.baseURI).pathname : '/'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter basename={basename}>
      <App />
    </BrowserRouter>
  </StrictMode>,
)
