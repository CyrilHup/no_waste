# No Waste

A web application for finding and managing recycling points on an interactive map. Users can browse recycling points clustered on a Leaflet map, search for locations, add new recycling points, and update existing ones.

## ✨ Features

- **Interactive Map**: OpenStreetMap-based map with marker clustering for browsing recycling points
- **Viewport-Based Loading**: Recycling points are fetched based on the current visible map area
- **Location Search**: Search for addresses and places (powered by Nominatim)
- **Add Recycling Points**: Add new points by entering an address (geocoded automatically)
- **Update Recycling Points**: Edit details of existing points

## 🚀 Tech Stack

- **Frontend**: [Next.js](https://nextjs.org/) 14 (pages router) + React 18 + TypeScript
- **Styling**: Tailwind CSS
- **Maps**: Leaflet + react-leaflet with leaflet.markercluster
- **Backend**: Express.js API server (`server/server.mjs`)
- **Database**: Supabase (PostgreSQL) via `@supabase/supabase-js`
- **Geocoding**: Nominatim (free OpenStreetMap service)

## 🎯 Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn
- A Supabase project with a `recycling_points` table

### Environment Variables

Create a `.env` file at the project root with:

```bash
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
FRONTEND_URL=http://localhost:3000   # allowed CORS origin (optional)
PORT=3001                            # API server port (optional)
```

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd no_waste
```

2. Install dependencies:
```bash
npm install
```

3. Start the development servers:
```bash
npm run dev
```

This runs both the Next.js frontend and the Express API server concurrently. Open [http://localhost:3000](http://localhost:3000) in your browser, then navigate to `/map`.

## 📡 API Endpoints

The Express server exposes the following REST endpoints:

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/recycling-points?ne_lat=&ne_lng=&sw_lat=&sw_lng=` | List recycling points within a bounding box |
| `POST` | `/api/recycling-points` | Create a new recycling point |
| `PUT` | `/api/recycling-points/:id` | Update an existing recycling point |
| `GET` | `/api/test` | Health check |

## 📁 Project Structure

```
├── pages/                  # Next.js pages (pages router)
│   ├── index.tsx           # Home page
│   └── map.tsx             # Map page
├── components/             # React components
│   ├── testmap.js          # Main map with clustering & data loading
│   ├── SearchBar.js        # Address search (Nominatim)
│   ├── AddPointButton.js   # Button to open the add-point form
│   ├── AddPointForm.js     # Form to add a recycling point
│   └── FilterComponent.js  # Map filters
├── lib/
│   └── supabaseClient.js   # Supabase client
├── server/
│   └── server.mjs          # Express API server (Supabase-backed)
└── backup/                 # Older component versions (kept for reference)
```

## 🛠️ Available Scripts

- `npm run dev` - Run Next.js dev server and Express API together
- `npm run dev:next` - Run only the Next.js dev server
- `npm run dev:server` - Run only the Express API server
- `npm run build` - Build the Next.js app for production
- `npm run start` - Start the production server
- `npm run lint` - Run ESLint

## 🚀 Deployment

The easiest way to deploy the Next.js app is with the [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme).

The Express API server can be deployed separately (e.g. on Render, Railway, or a VPS). Make sure to set the environment variables listed above and configure `FRONTEND_URL` so CORS allows your deployed frontend origin.

## 📝 License

[ISC](https://opensource.org/licenses/ISC)
