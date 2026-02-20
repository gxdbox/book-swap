import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../components/ui/card';
import { bookService } from '../services/bookService';
import { ArrowLeft } from 'lucide-react';

export default function BookUpload() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    title: '',
    author: '',
    isbn: '',
    publisher: '',
    publish_year: '',
    category: '',
    original_price: '',
    condition: 'good',
    condition_description: '',
    description: '',
    has_notes: false,
    has_damage: false,
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const data = {
        ...formData,
        publish_year: formData.publish_year ? parseInt(formData.publish_year) : undefined,
        original_price: formData.original_price ? parseFloat(formData.original_price) : undefined,
      };
      
      await bookService.createBook(data);
      navigate('/');
    } catch (err: any) {
      setError(err.response?.data?.detail || '上传失败，请稍后重试');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-2xl mx-auto px-4">
        <Button
          variant="ghost"
          onClick={() => navigate('/')}
          className="mb-4"
        >
          <ArrowLeft className="w-4 h-4 mr-2" />
          返回首页
        </Button>

        <Card>
          <CardHeader>
            <CardTitle>上传书籍</CardTitle>
            <CardDescription>填写书籍信息，开始交换之旅</CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-4">
              {error && (
                <div className="p-3 text-sm text-red-500 bg-red-50 border border-red-200 rounded-md">
                  {error}
                </div>
              )}

              <div className="space-y-2">
                <label className="text-sm font-medium">书名 *</label>
                <Input
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  placeholder="请输入书名"
                  required
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <label className="text-sm font-medium">作者</label>
                  <Input
                    value={formData.author}
                    onChange={(e) => setFormData({ ...formData, author: e.target.value })}
                    placeholder="作者姓名"
                  />
                </div>
                <div className="space-y-2">
                  <label className="text-sm font-medium">ISBN</label>
                  <Input
                    value={formData.isbn}
                    onChange={(e) => setFormData({ ...formData, isbn: e.target.value })}
                    placeholder="ISBN编号"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <label className="text-sm font-medium">出版社</label>
                  <Input
                    value={formData.publisher}
                    onChange={(e) => setFormData({ ...formData, publisher: e.target.value })}
                    placeholder="出版社名称"
                  />
                </div>
                <div className="space-y-2">
                  <label className="text-sm font-medium">出版年份</label>
                  <Input
                    type="number"
                    value={formData.publish_year}
                    onChange={(e) => setFormData({ ...formData, publish_year: e.target.value })}
                    placeholder="2024"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <label className="text-sm font-medium">分类</label>
                  <Input
                    value={formData.category}
                    onChange={(e) => setFormData({ ...formData, category: e.target.value })}
                    placeholder="如：技术、文学"
                  />
                </div>
                <div className="space-y-2">
                  <label className="text-sm font-medium">原价（元）</label>
                  <Input
                    type="number"
                    step="0.01"
                    value={formData.original_price}
                    onChange={(e) => setFormData({ ...formData, original_price: e.target.value })}
                    placeholder="59.00"
                  />
                </div>
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium">品相 *</label>
                <select
                  value={formData.condition}
                  onChange={(e) => setFormData({ ...formData, condition: e.target.value })}
                  className="w-full h-10 px-3 py-2 border border-input bg-background rounded-md"
                  required
                >
                  <option value="new">全新</option>
                  <option value="like_new">9成新</option>
                  <option value="very_good">8成新</option>
                  <option value="good">7成新</option>
                  <option value="acceptable">可接受</option>
                </select>
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium">品相说明</label>
                <textarea
                  value={formData.condition_description}
                  onChange={(e) => setFormData({ ...formData, condition_description: e.target.value })}
                  placeholder="描述书籍的具体状况"
                  className="w-full min-h-20 px-3 py-2 border border-input bg-background rounded-md"
                  rows={3}
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium">书籍简介</label>
                <textarea
                  value={formData.description}
                  onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                  placeholder="简要介绍这本书"
                  className="w-full min-h-20 px-3 py-2 border border-input bg-background rounded-md"
                  rows={3}
                />
              </div>

              <div className="space-y-2">
                <label className="flex items-center space-x-2">
                  <input
                    type="checkbox"
                    checked={formData.has_notes}
                    onChange={(e) => setFormData({ ...formData, has_notes: e.target.checked })}
                    className="w-4 h-4"
                  />
                  <span className="text-sm">书中有笔记或标注</span>
                </label>
                <label className="flex items-center space-x-2">
                  <input
                    type="checkbox"
                    checked={formData.has_damage}
                    onChange={(e) => setFormData({ ...formData, has_damage: e.target.checked })}
                    className="w-4 h-4"
                  />
                  <span className="text-sm">书籍有破损</span>
                </label>
              </div>

              <div className="flex gap-4 pt-4">
                <Button
                  type="button"
                  variant="outline"
                  onClick={() => navigate('/')}
                  className="flex-1"
                >
                  取消
                </Button>
                <Button type="submit" disabled={loading} className="flex-1">
                  {loading ? '上传中...' : '上传书籍'}
                </Button>
              </div>
            </form>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
