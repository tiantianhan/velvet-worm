import { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const navigate = useNavigate();

  async function handleLogin() {
    const response = await axios.post("http://127.0.0.1:8000/users/login", {
      username: username,
      password: password,
    });

    const login_response = response.data;

    if (!login_response.success) {
      alert(login_response.message);
      return;
    }

    // TODO: Track sessions
    // localStorage.setItem("user", login_response.user_id);
    alert("Login success");
    navigate("/notes");
  }

  return (
    <div>
      <h1>Login</h1>

      <div>
        <label>Username: </label>
        <input
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />
      </div>

      <div>
        <label>Password: </label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
      </div>

      <button onClick={handleLogin}>Login</button>
    </div>
  );
}

export default Login;