import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from '../components/ui/card';
import { bookService } from '../services/bookService';
import type { Book } from '../services/bookService';
import { useAuthStore } from '../store/authStore';
import { BookOpen, Plus, Search, TrendingUp } from 'lucide-react';

export default function Home() {
  const user = useAuthStore((state) => state.user);
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadBooks();
  }, []);

  const loadBooks = async () => {
    try {
      const response = await bookService.getBooks({ page: 1, page_size: 12 });
      setBooks(response.data.items);
    } catch (error) {
      console.error('Failed to load books:', error);
    } finally {
      setLoading(false);
    }
  };

  const getConditionText = (condition: string) => {
    const map: Record<string, string> = {
      new: '全新',
      like_new: '9成新',
      very_good: '8成新',
      good: '7成新',
      acceptable: '可接受',
    };
    return map[condition] || condition;
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2">
              <BookOpen className="w-8 h-8 text-primary" />
              <h1 className="text-2xl font-bold text-gray-900">BookSwap</h1>
            </div>
            <div className="flex items-center space-x-4">
              {user && (
                <>
                  <div className="text-sm text-gray-600">
                    积分: <span className="font-semibold text-primary">{user.available_points}</span>
                  </div>
                  <Link to="/books/new">
                    <Button>
                      <Plus className="w-4 h-4 mr-2" />
                      上传书籍
                    </Button>
                  </Link>
                </>
              )}
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8">
          <h2 className="text-3xl font-bold text-gray-900 mb-2">发现好书</h2>
          <p className="text-gray-600">浏览可交换的书籍，找到您感兴趣的内容</p>
        </div>

        <div className="flex items-center space-x-4 mb-6">
          <div className="flex-1 relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
            <input
              type="text"
              placeholder="搜索书名、作者..."
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
            />
          </div>
          <Button variant="outline">
            <TrendingUp className="w-4 h-4 mr-2" />
            筛选
          </Button>
        </div>

        {loading ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-primary"></div>
            <p className="mt-2 text-gray-600">加载中...</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {books.map((book) => (
              <Card key={book.id} className="hover:shadow-lg transition-shadow">
                <CardHeader className="p-0">
                  <div className="h-48 bg-gray-200 rounded-t-lg flex items-center justify-center">
                    {book.cover_image_url ? (
                      <img
                        src={book.cover_image_url}
                        alt={book.title}
                        className="h-full w-full object-cover rounded-t-lg"
                      />
                    ) : (
                      <BookOpen className="w-16 h-16 text-gray-400" />
                    )}
                  </div>
                </CardHeader>
                <CardContent className="p-4">
                  <CardTitle className="text-lg mb-1 line-clamp-2">{book.title}</CardTitle>
                  <CardDescription className="mb-2">{book.author || '未知作者'}</CardDescription>
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-600">{getConditionText(book.condition)}</span>
                    <span className="font-semibold text-primary">{book.points} 积分</span>
                  </div>
                  {book.location_city && (
                    <div className="mt-2 text-xs text-gray-500">{book.location_city}</div>
                  )}
                </CardContent>
                <CardFooter className="p-4 pt-0">
                  <Link to={`/books/${book.id}`} className="w-full">
                    <Button variant="outline" className="w-full">
                      查看详情
                    </Button>
                  </Link>
                </CardFooter>
              </Card>
            ))}
          </div>
        )}

        {!loading && books.length === 0 && (
          <div className="text-center py-12">
            <BookOpen className="w-16 h-16 text-gray-400 mx-auto mb-4" />
            <p className="text-gray-600">暂无可交换的书籍</p>
          </div>
        )}
      </main>
    </div>
  );
}
