import { useEffect, useState } from 'react'
import { checkHealth } from './health'

export function App() {
  const [message, setMessage] = useState('正在连接…')
  useEffect(() => { checkHealth().then(setMessage) }, [])
  return <>
    <code>GET /api/health</code>
    <h1 role="status">{message}</h1>
  </>
}
