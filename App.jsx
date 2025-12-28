import React, { useState, useRef, useEffect } from 'react'
import axios from 'axios'

const EXAMPLE_QUERIES = [
  "Evening snack enna sapdalam?",
  "Guindy to Tambaram traffic eppadi?",
  "Semma means what?",
  "Marina beach la enna kedaikum?",
  "Peak hours eppothu?",
  "Machan meaning sollu"
]

const QUICK_ACTIONS = [
  { label: "🍴 Food", query: "Evening snacks recommend pannu" },
  { label: "🚗 Traffic", query: "Traffic update sollu" },
  { label: "💬 Slang", query: "Popular slang meanings" }
]

function App() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      content: "Vanakkam machan! 🙏 I'm your Chennai local guide. Ask me about:\n• Evening snacks and food 🍴\n• Traffic routes and timings 🚗\n• Chennai slang meanings 💬",
      isUser: false,
      timestamp: new Date()
    }
  ])
  const [inputValue, setInputValue] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const messagesEndRef = useRef(null)
  const inputRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const sendMessage = async (messageText = inputValue.trim()) => {
    if (!messageText || isLoading) return

    const userMessage = {
      id: Date.now(),
      content: messageText,
      isUser: true,
      timestamp: new Date()
    }

    setMessages(prev => [...prev, userMessage])
    setInputValue('')
    setIsLoading(true)

    try {
      const response = await axios.post('/chat', {
        message: messageText
      })

      const guideMessage = {
        id: Date.now() + 1,
        content: response.data.response,
        isUser: false,
        timestamp: new Date()
      }

      setMessages(prev => [...prev, guideMessage])
    } catch (error) {
      const errorMessage = {
        id: Date.now() + 1,
        content: 'Sorry da, connection problem! Try again 😅',
        isUser: false,
        timestamp: new Date()
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
      inputRef.current?.focus()
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  const handleExampleClick = (example) => {
    setInputValue(example)
    inputRef.current?.focus()
  }

  const handleQuickAction = (query) => {
    sendMessage(query)
  }

  return (
    <div className="container">
      <div className="header">
        <div className="header-content">
          <h1>🌟 NammaGuide</h1>
          <p>Chennai Local Guide AI - Food, Traffic & Slang Expert</p>
        </div>
      </div>
      
      <div className="chat-container">
        <div className="messages">
          {messages.map((message) => (
            <div key={message.id} className={`message ${message.isUser ? 'user' : 'guide'}`}>
              <div className="message-avatar">
                {message.isUser ? '👤' : '🤖'}
              </div>
              <div className="message-content">
                {message.content.split('\n').map((line, index) => (
                  <React.Fragment key={index}>
                    {line}
                    {index < message.content.split('\n').length - 1 && <br />}
                  </React.Fragment>
                ))}
              </div>
            </div>
          ))}
          
          {isLoading && (
            <div className="message guide">
              <div className="message-avatar">🤖</div>
              <div className="message-content">
                <div className="loading">
                  NammaGuide is thinking
                  <div className="loading-dots">
                    <div className="loading-dot"></div>
                    <div className="loading-dot"></div>
                    <div className="loading-dot"></div>
                  </div>
                </div>
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>
        
        <div className="input-section">
          <div className="examples">
            <h4>Try asking:</h4>
            <div className="examples-grid">
              {EXAMPLE_QUERIES.map((example, index) => (
                <div 
                  key={index} 
                  className="example-item"
                  onClick={() => handleExampleClick(example)}
                >
                  {example}
                </div>
              ))}
            </div>
          </div>
          
          <div className="input-container">
            <div className="input-wrapper">
              <div className="quick-actions">
                {QUICK_ACTIONS.map((action, index) => (
                  <button
                    key={index}
                    className="quick-action"
                    onClick={() => handleQuickAction(action.query)}
                    disabled={isLoading}
                  >
                    {action.label}
                  </button>
                ))}
              </div>
              <textarea
                ref={inputRef}
                className="input-field"
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Type your message in Tamil or English..."
                maxLength={200}
                disabled={isLoading}
                rows={1}
                style={{
                  height: 'auto',
                  minHeight: '50px'
                }}
                onInput={(e) => {
                  e.target.style.height = 'auto'
                  e.target.style.height = Math.min(e.target.scrollHeight, 120) + 'px'
                }}
              />
            </div>
            <button 
              className="send-button"
              onClick={() => sendMessage()}
              disabled={!inputValue.trim() || isLoading}
            >
              {isLoading ? '...' : 'Send'}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App