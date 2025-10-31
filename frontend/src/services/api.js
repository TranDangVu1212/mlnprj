const API_BASE_URL = 'http://localhost:5000/api';

export const fetchGalleries = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/galleries`);
    if (!response.ok) {
      throw new Error('Failed to fetch galleries');
    }
    return await response.json();
  } catch (error) {
    console.error('Error fetching galleries:', error);
    throw error;
  }
};

export const fetchGallery = async (id) => {
  try {
    const response = await fetch(`${API_BASE_URL}/galleries/${id}`);
    if (!response.ok) {
      throw new Error(`Failed to fetch gallery: ${id}`);
    }
    return await response.json();
  } catch (error) {
    console.error(`Error fetching gallery ${id}:`, error);
    throw error;
  }
};
