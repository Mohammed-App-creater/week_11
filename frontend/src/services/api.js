import axios from 'axios';

const api = axios.create({
  baseURL: '/api'
});

export const getPrices = async (startDate, endDate) => {
  try {
    const params = {};
    if (startDate) params.start_date = startDate;
    if (endDate) params.end_date = endDate;
    const response = await api.get('/prices', { params });
    return response.data;
  } catch (error) {
    console.error("Error fetching prices:", error);
    return [];
  }
};

export const getEvents = async () => {
  try {
    const response = await api.get('/events');
    return response.data;
  } catch (error) {
    console.error("Error fetching events:", error);
    return [];
  }
};

export const getChangePoints = async () => {
  try {
    const response = await api.get('/change-points');
    return response.data;
  } catch (error) {
    console.error("Error fetching change points:", error);
    return [];
  }
};

export const getSummary = async () => {
  try {
    const response = await api.get('/summary');
    return response.data;
  } catch (error) {
    console.error("Error fetching summary:", error);
    return null;
  }
};
