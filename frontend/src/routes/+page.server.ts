import { env } from '$env/dynamic/private';
import { getMusic } from '$lib/songs.js';

export const load = async ({ cookies, fetch, url }) => {
    const backendUrl = env.BACKEND || '';
    const songs = await getMusic(fetch)

    return( { songs } );
};