export default {
  async fetch(request, env) {
    // 1. 优先返回用户请求对应的静态文件（比如 index.html、video.html、图片、CSS 等）
    try {
      const asset = await env.ASSETS.fetch(request);
      if (asset.status === 200) {
        return asset;
      }
    } catch (e) {}

    // 2. 找不到对应文件时，统一返回根目录的 index.html（彻底解决所有 404）
    const url = new URL(request.url);
    return env.ASSETS.fetch(new Request(`${url.origin}/index.html`, request));
  }
};