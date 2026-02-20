import api from '../lib/api';

export interface ExchangeCreate {
  my_book_ids: string[];
  target_book_ids: string[];
  message?: string;
}

export const exchangeService = {
  createExchange: async (data: ExchangeCreate) => {
    const response = await api.post('/exchanges', data);
    return response.data;
  },

  getExchanges: async (params?: any) => {
    const response = await api.get('/exchanges', { params });
    return response.data;
  },

  getRecommendations: async (bookId: string, limit = 10) => {
    const response = await api.get('/matching/recommendations', {
      params: { book_id: bookId, limit },
    });
    return response.data;
  },
};
