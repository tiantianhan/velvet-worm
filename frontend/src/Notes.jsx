import { useEffect, useState } from 'react'


function App() {
  const [notes, setNotes] = useState([]);

  // Load notes when the page first opens
  // TODO: Error handling 
  useEffect(() => {
    fetch("http://localhost:8000/notes")
      .then((response) => {

        if (!response.ok) {
          throw new Error("Failed to load notes");
        }

        return response.json();
      })
      .then((data) => setNotes(data))
  }, [])

  async function handleAddNote(){
    try {
      const response = await fetch("http://localhost:8000/notes", {
        method: "POST",
      })
      
      if (!response.ok) {
        throw new Error("Failed to add note");
      }

      const newNote = await response.json();

      // Update React's state with the note returned by the backend
      setNotes((previousNotes) => [...previousNotes, newNote]);

    } catch (err) {
      // TODO: Error handling
      console.log(err.message)
    }
  }

  return (
    <div>
      <h1>Notes</h1>

      <button onClick={handleAddNote}>
        Add note
      </button>

      <ul>
        {notes.map((note) => (
          <li key={note.id} class="note">
            {note.id}<br></br>
            Created: {note.created_at}<br></br>
            {note.content}
          </li>
        ))}
      </ul>
    </div>
  )
}

export default App
