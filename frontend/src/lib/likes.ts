import type { FetchFunction } from "vite";

async function getLikes(fetch: FetchFunction) {
    let response = await fetch(`/api/likes`);
    
}