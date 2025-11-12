import { env } from '$env/dynamic/private';

export const load = async ({ cookies, fetch, url }) => {
    const backendUrl = env.BACKEND || '';
    // const liked = await getLikes(fetch)

    // return( { liked } );
};