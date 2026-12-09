import type { MetadataRoute } from 'next'

export const dynamic = 'force-static'

// let every search engine crawl the whole site, and point it to the page list
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [{ userAgent: '*', allow: '/', disallow: ['/onlineshop/admin', '/onlineshop/cart', '/onlineshop/checkout/', '/onlineshop/order/', '/onlineshop/done/', '/onlineshop/login', '/onlineshop/account', '/_sync.php'] }],
    // 2026-12-09: 自社オンラインショップのページ一覧も知らせる。かご・注文・管理画面は検索に出さない
    sitemap: ['https://dorayama.com/sitemap.xml', 'https://dorayama.com/onlineshop/sitemap.xml'],
    host: 'https://dorayama.com',
  }
}
