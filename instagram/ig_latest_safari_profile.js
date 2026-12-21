// Safari版の予備（スクロールが効かない時用）。プロフィール情報APIから最新12件を同じ形に直して window.__igres に置く。
window.__igstat = 'running'; window.__igres = null;
(async () => {
  try {
    const r = await fetch('/api/v1/users/web_profile_info/?username=dorayama_jp', { headers: { 'x-ig-app-id': '936619743392459' }, credentials: 'include' });
    const j = await r.json();
    const edges = j.data.user.edge_owner_to_timeline_media.edges;
    const typ = { GraphImage: 1, GraphVideo: 2, GraphSidecar: 8 };
    const items = edges.map((e) => {
      const n = e.node;
      const cap = (n.edge_media_to_caption.edges[0] || { node: { text: '' } }).node.text;
      const imgs = n.edge_sidecar_to_children ? n.edge_sidecar_to_children.edges.map((c) => c.node.display_url) : [n.display_url];
      return { code: n.shortcode, taken_at: n.taken_at_timestamp, type: typ[n.__typename] || 1, product: n.product_type || (n.__typename === 'GraphSidecar' ? 'carousel_container' : 'feed'), caption: cap, images: imgs.filter(Boolean), likes: n.edge_liked_by ? n.edge_liked_by.count : null };
    });
    window.__igres = JSON.stringify(items);
    window.__igstat = 'OK ' + items.length + '件 最新 ' + (items[0] ? items[0].code : '');
  } catch (e) { window.__igstat = 'NG: ' + e; }
})();
'started';
