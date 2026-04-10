import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:5000",
});

export const submitRequest = (data) => API.post("/submit_request", data);

export const getRequest = (id) => API.get(`/review_request/${id}`);

export const makeDecision = (id, decision) =>
  API.post(`/decision/${id}`, { decision });

export const getAllRequests = () => API.get("/all_requests");