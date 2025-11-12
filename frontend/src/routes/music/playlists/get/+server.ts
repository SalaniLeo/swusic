import { env } from '$env/dynamic/private';

export async function GET({ cookies }) {
    let backendUrl = env.BACKEND;

    let response = await fetch(`${backendUrl}/api/playlists/get`, {
        headers: {
            'Authorization': `Bearer ${cookies.get('session')}`
        },
    });

    return new Response(await response.text(), { status: response.status });
}
