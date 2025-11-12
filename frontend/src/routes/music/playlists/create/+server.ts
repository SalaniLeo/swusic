import { env } from '$env/dynamic/private';

export async function POST({ cookies, request }) {
    let backendUrl = env.BACKEND;
    const formData = await request.formData();

    let response = await fetch(`${backendUrl}/api/playlists/create`, {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${cookies.get('session')}`
        },
        body: formData
    });

    return new Response(await response.text(), { status: response.status });
}
