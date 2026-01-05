import { useState } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const uploadFile = async () => {
    const formData = new FormData();
    formData.append("file", file);

    await axios.post("http://localhost:8000/upload", formData);
    alert("Document uploaded!");
  };

  const askQuestion = async () => {
    const res = await axios.post("http://localhost:8000/ask", {
      question: question
    });
    setAnswer(res.data.answer);
  };

  return (
    <div style={{ padding: 40 }}>
      <h2>AI Document Q&A</h2>

      <input type="file" onChange={e => setFile(e.target.files[0])} />
      <button onClick={uploadFile}>Upload</button>

      <hr />

      <input
        type="text"
        placeholder="Ask a question"
        value={question}
        onChange={e => setQuestion(e.target.value)}
      />
      <button onClick={askQuestion}>Ask</button>

      <h3>Answer:</h3>
      <p>{answer}</p>
    </div>
  );
}

export default App;
