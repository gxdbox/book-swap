import api from '../lib/api';

export interface Book {
  id: string;
  title: string;
  author?: string;
  isbn?: string;
  category?: string;
  condition: string;
  points: number;
  cover_image_url?: string;
  description?: string;
  status: string;
  location_city?: string;
  created_at: string;
}

export interface BookCreate {
  title: string;
  author?: string;
  isbn?: string;
  publisher?: string;
  publish_year?: number;
  category?: string;
  original_price?: number;
  condition: string;
  condition_description?: string;
  has_notes?: boolean;
  has_damage?: boolean;
  description?: string;
}

export const bookService = {
  getBooks: async (params?: any) => {
    const response = await api.get('/books', { params });
    return response.data;
  },

  getBook: async (id: string) => {
    const response = await api.get(`/books/${id}`);
    return response.data;
  },

  createBook: async (data: BookCreate) => {
    const response = await api.post('/books', data);
    return response.data;
  },

  updateBook: async (id: string, data: Partial<BookCreate>) => {
    const response = await api.put(`/books/${id}`, data);
    return response.data;
  },

  deleteBook: async (id: string) => {
    const response = await api.delete(`/books/${id}`);
    return response.data;
  },
};
