import { env } from '$env/dynamic/private';

export async function POST({ request, cookies }) {
    let backendUrl = env.BACKEND;

    try {
        const { playlist_id, user_id } = await request.json();

        const response = await fetch(backendUrl + '/api/playlists/delete', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${cookies.get('session')}`,
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                playlist_id,
                user_id
            })
        });

        if (!response.ok) {
            return new Response(JSON.stringify(await response.json()), { status: response.status });
        }

        const data = await response.json();
        return new Response(JSON.stringify(data));
    } catch (error) {
        return new Response(JSON.stringify({ error: 'Internal server error' }), {
            status: 500
        });
    }
}