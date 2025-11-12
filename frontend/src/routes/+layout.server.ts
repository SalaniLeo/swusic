import { env } from '$env/dynamic/private';
import { validateSession, doCreateUser } from '$lib/auth.js';
import { getPlaylists } from '$lib/playlists';

export const load = async ({ cookies, fetch, url }) => {
    const backendUrl = env.BACKEND || '';
    const backend_addr = env.BACKEND_URL || undefined;
    const user = await validateSession(backendUrl, cookies);
    const doCreate = await doCreateUser(fetch);
    const playlists = await getPlaylists(fetch)

    if(user.verified) {
        return( { user, doCreate, playlists: playlists.playlists, backend_addr } );

    } else {
        return( { user, doCreate, backend_addr } );
    }
};