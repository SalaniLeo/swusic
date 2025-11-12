import { env } from '$env/dynamic/private';

export async function GET({fetch}) {
    let backendUrl = env.BACKEND;

    let response = await fetch(`${backendUrl}/api/music`, {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json'
        }
    })

    return new Response(JSON.stringify(await response.json()), { status: response.status });
}

