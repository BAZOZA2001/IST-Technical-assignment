import axios from "axios";

const API_URL = "http://localhost:8000/api"; // Django backend URL

export const loginUser = async (username, password) => {
  try {
    const response = await axios.post(`${API_URL}/token/`, {
      username,
      password
    });
    return response.data;
  } catch (error) {
    throw error.response ? error.response.data : error;
  }
};
