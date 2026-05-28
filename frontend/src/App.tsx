import { useState } from 'react'
import axios from 'axios'
import ReactMarkdown from 'react-markdown'

export default function App() {
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState<any[]>([])

  const askQuestion = async () => {
    const response = await axios.post(
      'http://localhost:8000/chat',
      { question }
    )

    setMessages([
      ...messages,
      {
        question,
        answer: response.data.answer
      }
    ])

    setQuestion('')
  }

  return (
    <div style={{ padding: 40 }}>
      <h1>LLM Document Q&A</h1>

      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask a question"
      />

      <button onClick={askQuestion}>
        Send
      </button>

      {messages.map((m, i) => (
        <div key={i}>
          <h3>{m.question}</h3>
          <ReactMarkdown>
            {m.answer}
          </ReactMarkdown>
        </div>
      ))}
    </div>
  )
}