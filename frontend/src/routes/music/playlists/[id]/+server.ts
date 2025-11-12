import { env } from '$env/dynamic/private';

export async function GET({ cookies, params }) {
    let backendUrl = env.BACKEND;

    let response = await fetch(`${backendUrl}/api/playlists/get/${params.id}`, {
        headers: {
            'Authorization': `Bearer ${cookies.get('session')}`
        },
    });

    return new Response(await response.text(), { status: response.status });
}
