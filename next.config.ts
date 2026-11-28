import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  allowedDevOrigins: ["127.0.0.1"],
  // Home still server-renders the pool catalog; these keep that payload cacheable
  // while the dealt round itself is fetched per start.
  cacheComponents: true,
  partialPrefetching: true,
  serverExternalPackages: ["@electric-sql/pglite"],
  images: {
    remotePatterns: [
      new URL("https://commons.wikimedia.org/**"),
      new URL("https://upload.wikimedia.org/**"),
      new URL("https://flagcdn.com/**"),
    ],
  },
  async headers() {
    return [
      {
        source: "/",
        headers: [
          { key: "Cache-Control", value: "no-store, must-revalidate" },
        ],
      },
    ];
  },
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
